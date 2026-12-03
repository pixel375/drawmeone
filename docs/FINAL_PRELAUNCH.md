# DrawMeOne V2 — Final pre-launch checklist (A/B)

Owner authorized Section A on December 3, 2026. This is the active final launch pass, not an expansion of V2. Preserve the completed 14 development milestones and historical evidence in [LAUNCH_TODO.md](LAUNCH_TODO.md). The four unresolved owner milestones map to Section B. Each check requires evidence or actual owner confirmation. Do not treat synthetic tests as actual customer or artist actions.

**Scope:** main only; current themes/layouts retained; no new features, redesign, specialized offsite backup setup, real payment, actual test email, production artwork mutation, or opening commissions without separate authorization. Existing local encrypted backups remain. No formal legal review claimed. Section A may test disposable fixtures only; Section B is deferred until independent work has been exhausted.

**Current status (December 3):** Section A complete: 18/18. Section B is now active for owner preparation and authorized real-world testing; commission intake remains closed until explicit approval.

## Section A — Independent tasks

- [x] **A01** Perform a final public website and navigation review.
- [x] **A02** Verify all public links and pages work correctly.
- [x] **A03** Review desktop and mobile layouts for visual issues.
- [x] **A04** Review all theme and layout combinations.
- [x] **A05** Review the Artist Desk for remaining usability issues.
- [x] **A06** Verify artwork upload, publishing, deletion and privacy controls in the test environment.
- [x] **A07** Verify commission request validation, spam protection and inbox functionality in the test environment.
- [x] **A08** Review commission terms and privacy notice for consistency with website functionality.
- [x] **A09** Review security, permissions and private data protection.
- [x] **A10** Review SEO, page titles, metadata, sitemap and robots.txt.
- [x] **A11** Review website loading performance and image optimization.
- [x] **A12** Verify existing automated backups and monitoring.
- [x] **A13** Review error messages and unavailable-service behavior.
- [x] **A14** Remove unnecessary visible text, redundant controls and obsolete references.
- [x] **A15** Fix any defects discovered during the final review.
- [x] **A16** Run final automated regression and accessibility tests.
- [x] **A17** Verify all final changes are deployed to production from main.
- [x] **A18** Update documentation and prepare the final owner handoff.

## Section B — Owner input or manual action

- [ ] **B01** Upload and publish actual artwork.
- [ ] **B02** Choose the preferred artwork order.
- [ ] **B03** Choose the final theme and layout.
- [ ] **B04** Finalize the homepage headline and introduction.
- [ ] **B05** Configure social media and Discord links, if desired.
- [ ] **B06** Confirm the public contact email address.
- [ ] **B07** Configure accepted payment methods.
- [ ] **B08** Finalize pricing and the budget description.
- [ ] **B09** Approve the commission terms and privacy notice.
- [ ] **B10** Review the website on your own computers and phones.
- [ ] **B11** Have your sister familiarize herself with Artist Desk.
- [ ] **B12** Decide whether to keep public CAPTCHA enabled.
- [ ] **B13** Authorize a controlled live commission request test.
- [ ] **B14** Confirm receipt of the actual email notification and test replying.
- [ ] **B15** Approve the final website for launch.
- [ ] **B16** Enable commissions.
- [ ] **B17** Begin sharing and promoting DrawMeOne.

B13: agree on a controlled pilot, including temporary exposure if needed, before making a live request. Close intake afterward unless launch is authorized. B14: actual inbox receipt is distinct from SMTP acceptance; email testing deferred until explicitly approved. B09: basic policies implemented, approval and legal/retention obligations remain with owner. B17 is promotion at/after launch, not a technical gate. Optional social links may be left disabled. Signed ownership transfer is part of each actual paid delivery, not a new system.

## Evidence log

- 2026-12-03: checklist recorded, Section A opened. Baseline c9cb8e2. Last substantive release fbd41ec: final Firefox/WebKit 46160299582 completed successfully (verified Dec 3). Latest read-only production diagnostics 47137454018 passed; zero published artwork at probe time, closed commissions, terms passed, password-only admin ready and guest schema ready. Backup 47084778425, alert 47084827534 and freshness 47155104448 all passed. Recheck during final pass. No owner setting changed.

- Section A first pass: source reviewed homepage, public/secondary navigation, theme/layout CSS, admin settings, guest request and studio handlers, privacy/terms and image pipeline. Fixed misleading unavailable settings status, no-JS gallery loading state, invalid admin save recovery, stale guest CAPTCHA callbacks and actionable invalid/rate-limit request messages. Added tests for all 24 design combinations at 320/390/1440 across browser engines (Chromium accessibility at 390), unavailable public settings and invalid admin save correction. No owner settings changed. A03/04/05/13/15/16/17 awaiting current CI and live verification; performance and broader production link/security review remain.

- A08: source review confirms quote/payment/delivery remain private, public terms links and privacy statements match active guest fields, optional CAPTCHA, no on-site checkout/reference uploads, archive behavior and backup rotation. Production terms probe passed; actual owner policy approval/legal review remains B09. A12: backup 47084778425, alert 47084827534, freshness 47155104448 and current local-backup readiness probe 47169912104 successful. Offsite requirement remains waived.
- e9d086b verification: DrawMeOne Disposable Database Integration 47169912222: in_progress; DrawMeOne Source Quality — PHP and JavaScript 47169912177: success; DrawMeOne Browser Compatibility — Firefox and WebKit 47169912422: in_progress; DrawMeOne Browser UI QA — Chromium 47169912173: in_progress; DrawMeOne Hostinger SSH — Read-only Diagnostics 47169912104: success. Hostinger job 144480083750 confirms exact deployed files, terms, local backup readiness, zero published art and closed commissions. Source lint passed. Final A17 remains open until all Section A fixes are complete; current batch is live. No changes to owner settings or live customer data. Next: reconcile current DB/browser results and fix failures; extend production link/legacy route and security checks, review gallery loading/performance and admin UI, complete final docs. 

- Pass 02: e9d086b DB 47169912222 completed successfully, including confirmed artwork deletion, CSRF/stale guards, CAPTCHA-free request persistence, honeypot, archive and closure recheck. A06/A07 verified in disposable environment. Firefox and live signed-out Chromium job passed; cumulative Chromium/WebKit matrix still being reconciled. Added public CSP and explicit private-path HTTP guards (defense in depth); expanded release manifest to include directory guards. New fixed-origin GET-only public audit measures raw response sizes and latency, checks static navigation/anchors, local assets, sitemap, noindex/security headers, invalid drawing IDs, anonymous admin denial and legacy redirect/deny. Added directory fallback link and consistent theme-color updates; no owner content changed. New release verification pending. Performance metrics are empty-gallery baseline, not proof of real artwork or customer experience.

- Pass 03 reconciliation: corrected diagnostic 47171490912 passed in full, including live static navigation and anchor validation, local assets, public CSP/nosniff/frame-deny, private paths 403, anonymous admin 401, legacy redirects 302, correct 422 malformed ID/404 missing image, canonical URLs, robots and sitemap. A01/A02/A09/A10 complete within bounded review scope (not a penetration-test certification). Empty-gallery raw homepage HTML+CSS+JS+favicon approx 31.7 KB before compression; live HTML response times 115–187 ms from runner; source/DB verify optimized 840px WebP thumbnail, 1900px display variant, lazy loading, deferred JS and conditional image GET with privacy revocation. A11 independent performance review complete; actual populated-gallery/network/device performance remains B10. a038a65 DB 47171344983, source 47171345226, Chromium 47171344910 and both Firefox/WebKit jobs 47171344917 passed. All 24 designs × 3 widths × 3 engines = 216 layout checks; 37 axe checks in Chromium. A04 verified. No manual screenshot inspection claimed; actual owner-device check remains B10. Added final small Artist Desk fixes for disabled bulk actions while refreshing, clear load failure vs empty read-only library, disable request action buttons while requests are loading, concise help text. Extended real public Chromium smoke to check actual deployed scripts under CSP, theme toggle, public navigation and no overflow, capture screenshots at 390/1440. Current release CI pending; A03/A05/A13/A14/A15/A16/A17/A18 remain open until verified. No owner settings changed.

- Final pass reconciliation, release 5242def: source 47172056473, DB 47172056390, production 47172056320 and Chromium 47172056694 all completed successfully. Production job 144487776232 confirms exact release, full public probe, local backup ready, closed commissions and zero published artwork. Live browser job 144487776267 confirms actual public pages at 390/1440, theme switching and navigation under CSP, signed-out login ready. Chromium job 144487775583 and WebKit 144487775408 each passed 72 design/viewport checks, settings outage/correction and artwork load recovery; Chromium passed 37 axe states. Firefox job 144487775431 still in progress on this release (previous a038a65 passed all 72). A03 is automated geometry/layout and source review, not a human visual inspection of all screenshots; actual owner-device and populated artwork review remains B10. A05/A13/A14 verified within the synthetic Artist Desk and failure scenarios; A15 no known unresolved application defects in reviewed scope. A17 exact production deployment passed. A18 final handoff below and owner guide updated. No real mail, live commission test, payment, artwork upload or settings change. No further feature work planned. Section A complete: 18/18. Section B is now active for owner preparation and authorized real-world testing; commission intake remains closed until explicit approval.

- Section A closeout, 2026-12-03: final Firefox job 144487775431 and WebKit job 144487775408 completed successfully in compatibility run 47172056508, completing all five suites for release 5242def. Firefox verified 72 design/viewport combinations and recovery scenarios. A16 complete; all 18 independent tasks resolved. Section B active; no B item confirmed without owner evidence. No new production code, settings changes, actual email, real enquiry or artwork mutation. Keep commissions closed pending controlled pilot and explicit approval. Real artwork/device review, actual email receipt and legal approval remain owner-side; no known outstanding independent defect.
