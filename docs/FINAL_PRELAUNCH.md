# DrawMeOne V2 — Final pre-launch checklist (A/B)

Owner authorized Section A on December 3, 2026. This is the active final launch pass, not an expansion of V2. Preserve the completed 14 development milestones and historical evidence in [LAUNCH_TODO.md](LAUNCH_TODO.md). The four unresolved owner milestones map to Section B. Each check requires evidence or actual owner confirmation. Do not treat synthetic tests as actual customer or artist actions.

**Scope:** main only; current themes/layouts retained; no new features, redesign, specialized offsite backup setup, real payment, actual test email, production artwork mutation, or opening commissions without separate authorization. Existing local encrypted backups remain. No formal legal review claimed. Section A may test disposable fixtures only; Section B is deferred until independent work has been exhausted.

## Section A — Independent tasks

- [ ] **A01** Perform a final public website and navigation review.
- [ ] **A02** Verify all public links and pages work correctly.
- [ ] **A03** Review desktop and mobile layouts for visual issues.
- [ ] **A04** Review all theme and layout combinations.
- [ ] **A05** Review the Artist Desk for remaining usability issues.
- [ ] **A06** Verify artwork upload, publishing, deletion and privacy controls in the test environment.
- [ ] **A07** Verify commission request validation, spam protection and inbox functionality in the test environment.
- [x] **A08** Review commission terms and privacy notice for consistency with website functionality.
- [ ] **A09** Review security, permissions and private data protection.
- [ ] **A10** Review SEO, page titles, metadata, sitemap and robots.txt.
- [ ] **A11** Review website loading performance and image optimization.
- [x] **A12** Verify existing automated backups and monitoring.
- [ ] **A13** Review error messages and unavailable-service behavior.
- [ ] **A14** Remove unnecessary visible text, redundant controls and obsolete references.
- [ ] **A15** Fix any defects discovered during the final review.
- [ ] **A16** Run final automated regression and accessibility tests.
- [ ] **A17** Verify all final changes are deployed to production from main.
- [ ] **A18** Update documentation and prepare the final owner handoff.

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
