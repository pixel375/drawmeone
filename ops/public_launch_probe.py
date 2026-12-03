"""Bounded, read-only production smoke. GET only; no cookies, credentials,
customer submissions or third-party link fetching. Print counts/metrics, not
settings, private data, or response bodies. Run only against the fixed site.
"""
from html.parser import HTMLParser
import json
import time
from urllib.error import HTTPError
from urllib.parse import urljoin, urlsplit
from urllib.request import Request, build_opener, HTTPRedirectHandler
import xml.etree.ElementTree as ET

BASE = "https://drawmeone.com"
class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None
opener = build_opener(NoRedirect())
def get(path, expected=(200,)):
    assert path.startswith("/") and not path.startswith("//")
    start = time.monotonic()
    try:
        response = opener.open(Request(BASE + path, headers={"User-Agent":"DrawMeOne-ReadOnly-QA/2","Accept-Encoding":"identity"}), timeout=15)
    except HTTPError as e:
        response = e
    with response:
        status, headers = response.code, response.headers
        assert status in expected, f"{path}: unexpected HTTP {status}"
        # Never read denied/internal response content.
        body = response.read(2_000_001) if status == 200 else b""
    assert len(body) <= 2_000_000, f"{path}: response too large"
    print(f"PUBLIC_PROBE path={path} status={status} bytes={len(body)} elapsed_ms={round((time.monotonic()-start)*1000)}")
    return body, headers
class Page(HTMLParser):
    def __init__(self, body):
        super().__init__()
        self.links, self.ids, self.assets, self.canonical = [], set(), [], []
        self.title = False
        self.feed(body.decode("utf-8"))
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"): self.ids.add(a["id"])
        if tag == "title": self.title = True
        if tag == "a" and a.get("href"): self.links.append(a["href"])
        if tag == "script" and a.get("src"): self.assets.append(a["src"])
        if tag == "link" and a.get("href"):
            if a.get("rel") in ("stylesheet","icon"): self.assets.append(a["href"])
            if a.get("rel") == "canonical": self.canonical.append(a["href"])
pages = {}
for path in ("/","/portfolio.php","/privacy.php","/commission-terms.php","/studio-admin/index.php"):
    body, headers = get(path)
    page = pages[path] = Page(body)
    assert page.title and "main" in page.ids
    assert "text/html" in headers.get("Content-Type","").lower()
    assert headers.get("X-Content-Type-Options","").lower() == "nosniff"
    assert headers.get("X-Frame-Options","").upper() == "DENY"
    csp = headers.get("Content-Security-Policy","")
    assert "frame-ancestors 'none'" in csp and "script-src 'self'" in csp
    if path in ("/privacy.php","/commission-terms.php","/studio-admin/index.php"):
        assert "noindex" in headers.get("X-Robots-Tag","").lower()
assert pages["/"].canonical == [BASE+"/"]
assert pages["/portfolio.php"].canonical == [BASE+"/portfolio.php"]
assets = set()
for path,page in pages.items():
    for link in page.links:
        u = urlsplit(urljoin(BASE+path,link))
        if u.scheme == "mailto": continue
        assert u.scheme == "https" and u.netloc == "drawmeone.com", "Unexpected static external link"
        if u.path in pages and not u.query:
            if u.fragment: assert u.fragment in pages[u.path].ids, "Broken section anchor"
        elif u.path == "/artwork.php":
            # Public data-driven artwork links are covered in disposable DB tests.
            assert u.query.startswith("id=")
        elif u.path == "/portfolio.php":
            assert u.query, "Unexpected directory link"
        else: raise AssertionError("Unreviewed static link: "+u.path)
    for asset in page.assets:
        u=urlsplit(urljoin(BASE+path,asset))
        assert u.scheme == "https" and u.netloc == "drawmeone.com"
        assets.add(u.path+("?" + u.query if u.query else ""))
for path in sorted(assets): get(path)
robots,_=get("/robots.txt")
assert b"Sitemap: https://drawmeone.com/sitemap.xml" in robots
sitemap,headers=get("/sitemap.xml")
root=ET.fromstring(sitemap)
ns={"s":"http://www.sitemaps.org/schemas/sitemap/0.9"}
locations=[x.text for x in root.findall("s:url/s:loc",ns)]
assert BASE+"/" in locations
assert all(x in (BASE+"/",BASE+"/portfolio.php") or x.startswith(BASE+"/artwork.php?id=") for x in locations)
get("/artwork.php?id=0",(404,))
get("/api/artwork.php?id=0&v=thumb",(422,))
get("/api/artwork.php?id=999999999999999999&v=thumb",(404,))
for path in ("/.git/config","/.github/workflows/source-quality.yml","/README.md","/app/bootstrap.php","/docs/LAUNCH_TODO.md","/database/007_guest_requests.sql","/ops/deployment_expectations.py","/tests/http_artwork_contract.php","/api/auth/signup.php","/api/admin/finance.php","/assets/demo/art-01.svg"):
    get(path,(403,404))
for path in ("/api/admin/studio.php","/api/admin/artworks.php","/api/admin/guest-requests.php","/api/admin/artwork-preview.php?id=1&v=thumb","/api/admin/security.php"):
    get(path,(401,))
for path,target in (("/account.html","/#contact"),("/commission.html","/#contact"),("/policy.php","/privacy.php"),("/admin-preview.html","/studio-admin/index.php")):
    _,headers=get(path,(301,302,307,308))
    assert urljoin(BASE+path,headers.get("Location",""))==BASE+target
for path in ("/api/studio.php","/api/portfolio.php"):
    body,headers=get(path)
    assert json.loads(body).get("ok") is True
    assert "no-store" in headers.get("Cache-Control","").lower()
print("PUBLIC_LAUNCH_PROBE=PASS")
