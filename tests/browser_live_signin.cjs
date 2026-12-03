"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),{chromium}=require("playwright");
(async()=>{const browser=await chromium.launch();try{
 const page=await browser.newPage({viewport:{width:390,height:850}});
 // No credentials, no login submission, no cookies from a real administrator.
 page.on("response",r=>{const u=new URL(r.url());if(u.hostname==="drawmeone.com"&&["/api/admin/status.php","/api/admin/me.php","/studio-admin/panel.js"].includes(u.pathname))console.log("LIVE_HTTP "+u.pathname+" "+r.status());});
 page.on("requestfailed",r=>{const u=new URL(r.url());if(["drawmeone.com","challenges.cloudflare.com"].includes(u.hostname))console.log("LIVE_REQUEST_FAILED "+u.hostname+" "+r.failure()?.errorText);});
 page.on("pageerror",()=>console.log("LIVE_PAGE_ERROR"));
 fs.mkdirSync("test-results",{recursive:true});
 try{
  await page.goto("https://drawmeone.com/studio-admin/index.php",{waitUntil:"domcontentloaded",timeout:30000});
  await page.locator("#login-form").waitFor({state:"visible",timeout:20000});
  assert.equal(await page.locator("#workspace").isHidden(),true);
  // No credentials or submission: the real password form must be usable.
  await page.waitForFunction(()=>!document.querySelector("#login-submit").disabled,{},{timeout:20000});
  assert.equal(await page.locator("#captcha").isHidden(),true);
  assert.equal(await page.locator("#login-retry").isHidden(),true);
  console.log("V2_LIVE_PASSWORD_FORM_READY");
  // Actual deployed public scripts and styles under Hostinger CSP, no submissions.
  for(const width of [390,1440]){
   const pub=await browser.newPage({viewport:{width,height:850}});const errors=[];
   pub.on("pageerror",e=>errors.push(e.name));pub.on("console",m=>{if(m.type()==="error"&&/content security policy|refused to (load|execute|connect|apply)/i.test(m.text()))errors.push("CSP");});
   try{
    await pub.goto("https://drawmeone.com/",{waitUntil:"domcontentloaded",timeout:30000});
    await pub.waitForFunction(()=>!document.querySelector("#gallery").hasAttribute("aria-busy"),{},{timeout:20000});
    await pub.waitForFunction(()=>!document.querySelector("#availability").textContent.includes("Check commission availability"),{},{timeout:20000});
    assert.equal(await pub.locator("#theme").isVisible(),true);assert.equal(await pub.locator("#all-art").isVisible(),true);
    assert.equal(await pub.evaluate(()=>document.documentElement.scrollWidth<=document.documentElement.clientWidth+2),true);
    const initial=await pub.locator("html").getAttribute("data-public-mode");await pub.locator("#theme").click();assert.notEqual(await pub.locator("html").getAttribute("data-public-mode"),initial);
    await pub.screenshot({path:"test-results/live-home-"+width+".png",fullPage:true});
    await pub.locator("#all-art").click();await pub.waitForURL("**/portfolio.php");await pub.locator("[data-public-theme]").waitFor({state:"visible"});assert.equal(await pub.evaluate(()=>document.documentElement.scrollWidth<=document.documentElement.clientWidth+2),true);
    await pub.getByRole("link",{name:"Commission terms",exact:true}).click();await pub.getByRole("heading",{name:"Commission terms",exact:true}).waitFor();await pub.getByRole("link",{name:"Privacy",exact:true}).click();await pub.getByRole("heading",{name:"Privacy",exact:true}).waitFor();
    assert.deepEqual(errors,[],"Live public JS or CSP errors");console.log("V2_LIVE_PUBLIC_BROWSER_PASS width="+width);
   }finally{await pub.close();}
  }
 }finally{await page.screenshot({path:"test-results/live-signin.png",fullPage:true}).catch(()=>{});}
}finally{await browser.close();}})().catch(e=>{console.error(e.message);process.exitCode=1;});
