# Hunter 4 v2: health, water, agriculture, civic, everyday money

Date: 2026-11-29. Deadline: 30 Nov 2026 23:59 IST.

Tags: OPENED(url) = I fetched the page this session. SEARCH-ONLY = seen only in search-result summaries. UNVERIFIED = not traced.

## Honest headline

Only **two** ideas pass my bar, and only **one** is a real contender. Both are the same "rights engine + clock" pattern that the judge liked in Virasat Saathi, moved to a new problem with new primary sources I opened. I do not claim either beats Virasat Saathi (judge: 78). Idea 1 is roughly level with it on Build and below it on evidence of harm. Its best use is as the *second playbook* of a Virasat-style engine, or as a standalone fallback.

I did not find a strong non-rights-engine idea in health, water or agriculture that clears the judge's bar. Usage limits cut my search short, so water and agriculture are lightly explored: I found no verifiable open data feed and no new rule with a primary source. Not researched (not claimed as killed on evidence): a CDSCO "not-of-standard-quality" batch checker. It is an interesting health angle, but a "not in the list" result gives false reassurance, so it carries medical-safety risk.

A third candidate, a **credit-report dispute clock** (RBI rule of Rs 100 per day after 30 days), failed my bar and is not a full idea. Reasons: CIBIL already runs a dispute portal and a published compensation framework page (SEARCH-ONLY: https://www.cibil.com/framework-for-compensation). I found no prevalence number. The product would be a letter generator with low Innovation. The rule itself is verified (see Idea 2's source table) and could be a third playbook of the same engine.

## AWS facts applied (Free-Plan-safe core)

- OPENED(https://docs.aws.amazon.com/accounts/latest/reference/supported-services-sign-up-new.md): the Free Tier of the new sign-up lists API Gateway, Bedrock, CloudFront, CloudWatch, Cognito, DynamoDB, EventBridge, Lambda, Polly, SES, SNS, S3, Amplify, Budgets, Location. It says "Multi-Region or cross-Region features are not supported for any services."
- Same page: **Textract, Transcribe, Translate and AWS End User Messaging SMS are Paid-Plan services.** So there is no OCR, no voice-in, no machine translation and no SMS in the core.
- Region (Sydney vs Mumbai) and Bedrock access: from the judge's findings (judge opened https://docs.aws.amazon.com/accounts/latest/reference/project-regions.md). I did not re-open that page. Check Polly hi-IN in the console on day 1.
- Design rule: all logic is deterministic Lambda code over small versioned JSON rules. Hindi strings are hand-written, not machine-translated. Bedrock is an optional "rephrase" flag with a template fallback.

---

## Idea 1: Wapsi Ghadi ("the return clock") — loan closed, gold or papers not returned

### 1. Pitch
You repaid the loan but the bank or NBFC has not returned your gold or your property papers. Enter the closure date and get a dated rights card with a **live rupee counter of what the lender may owe at Rs 5,000 per day**. You also get a letter citing the RBI paragraph, a Hindi voice readout, and the escalation path with the date it opens.

### 2. Problem and verified evidence

Rules (primary, OPENED):
- **Gold and silver collateral.** OPENED(https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12859), Lending Against Gold and Silver Collateral Directions, 2025.
  - Para 35: collateral is released "on the same day but in any case, not exceeding a maximum period of seven working days" after full repayment or settlement.
  - Para 36: the borrower checks it against the certificate and must be satisfied.
  - Para 46: if the delay is attributable to the lender, it pays Rs 5,000 per day of delay beyond the para 35 timeline. If the delay is not the lender's fault, it must tell the borrower the reasons. If the borrower has not collected, the lender sends periodic reminders.
  - Para 47: this does not limit other compensation under law.
  - Para 4: compliance "no later than April 1, 2026".
  - Para 5: covers consumption and income-generating loans including farm credit; commercial banks including SFBs, LABs and RRBs (not payments banks); co-operative banks; all NBFCs including HFCs.
  - Paras 48-49: collateral unclaimed for more than 2 years is "unclaimed" and lenders must run drives to find the borrower or legal heirs.
- **Property documents.** OPENED(https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12535&Mode=0), RBI/2023-24/60 dated 13 Sep 2023.
  - Para 2: release originals and remove charges within 30 days of full repayment or settlement.
  - Para 6: where the lender is at fault it pays Rs 5,000 for each day of delay. The page shows no cap.
  - Para 7: for lost or damaged documents the lender helps get duplicates at its cost and gets 30 extra days, so penalty counts after 60 days total.
  - Para 5: each lender needs a published procedure for returning documents to legal heirs of a deceased borrower.
  - Para 9: applies to releases falling due on or after 1 Dec 2023.
  - Scope: banks (including SFBs and RRBs, not payments banks), co-operative banks, NBFCs and HFCs.
  - Note: this rule is from 2023, not new. Earlier hunters and the judge loosely recalled a 2025 date; that is wrong for this circular.
- **Escalation.** SEARCH-ONLY (RBI pages in search results): the Reserve Bank - Integrated Ombudsman Scheme, 2026 FAQ (https://www.rbi.org.in/commonman/english/scripts/FAQs.aspx?Id=3407).
  - Complain to the lender first.
  - The Ombudsman route opens if there is no reply in 30 days or if you are dissatisfied.
  - File on cms.rbi.org.in, or by email to crpc@rbi.org.in, or by post to the Chandigarh centre. Helpline 14448.
  - The 2026 FAQ says the complaint must reach the Ombudsman within 90 days.
  - I did not open the 2026 scheme text. The 2021 text used one year. Verify the windows before shipping.

Evidence that delays happen (all SEARCH-ONLY, legal-news summaries; I did not open the judgments):
- DCDRC Chennai, Somasekhar Gangarapu v SBI (reported Jun 2026): bank said documents were misplaced; compensation awarded.
- Palakkad Consumer Commission v Federal Bank (reported Jul 2026): title deeds retained more than a year after closure.
- Bombay High Court, In Vogue Creations v SBI (reported Sep 2026): the borrower cannot be blamed merely for not asking for documents back immediately.
- Search URL: https://www.scconline.com/blog/post/2026/06/25/bank-liable-loss-title-documents-full-loan-repayment/

**I found no national statistic for how many borrowers face delayed return.** Do not claim a prevalence number.

### 3. Who is affected and how many
Every borrower closing a gold, home, vehicle or similar secured loan.
- Scale context only (SEARCH-ONLY, RBI sectoral-bulletin snippets): bank loans against gold jewellery about Rs 5.59 lakh crore in the latest table shown, excluding NBFC gold loans. The snippet's date was unclear, and one bank reclassified some agri loans into this head from May 2024. This is exposure, not a count of delayed returns.
- The real affected group is a small fraction (lost papers, branch inertia, merged branches, deceased borrowers). The size is UNVERIFIED.
- Gold-loan borrowers skew to farmers, small traders and women, which supports Bharat framing. I could not verify the rural split.

### 4. Incumbents searched and remaining gap
Searched: Google for "app/tool/letter generator for Rs 5,000 per day document release", plus explainer pages. No app or letter tool surfaced.
- What exists: news explainers and lender blogs (e.g. IIFL gold-loan blog, Moneylife, Business Standard), a citizen-guidance wiki (righttoinformation.wiki), RBI's CMS complaint portal, and consumer commissions. All SEARCH-ONLY.
- Not searched: Play Store, App Store, GitHub, Product Hunt. I could not do that search within the usage limit. Run it before claiming "first".
- Gap: nobody computes your dated entitlement from your facts and turns it into a letter and clock. The RBI portal accepts a complaint but does not prepare it or count the days.

### 5. MVP scope and demo

In (2 days):
1. A 5-question wizard in English and Hindi: loan type (gold / property papers / vehicle papers), lender type, repayment or settlement date, collateral returned yes/no, lost or damaged yes/no.
2. A rules engine in Lambda over a JSON file with RBI paragraph numbers, a "rules verified on" date and links.
   - Due date.
   - Days of delay.
   - "May be owed: up to Rs X" with the rule that "only if the delay is attributable to the lender". Never promise.
   - Next step.
3. Working-day handling. The gold Directions do not define "working day" (SEARCH-ONLY note). Compute a conservative date (Mon-Fri) and show "ask the branch for its holiday count".
4. A letter (PDF generated in the browser with jsPDF from cdnjs, or by Lambda): addressed to branch manager and grievance officer, citing the paragraph and dates, asking for written reasons, and sent with a dated acknowledgement request.
5. EventBridge one-time schedules at the due date and the Ombudsman-open date, with an SES email to a verified address (SES sandbox).
6. A Polly Hindi readout of the rights card.
7. Privacy: no Aadhaar or account numbers collected; DynamoDB TTL; a "not legal advice" banner.

Out: OCR of closure letters, voice-in, SMS, filing on the user's behalf, vehicle RC-specific rules (link out), insurance or EPF, auto-detecting lender holidays.

3-minute demo:
- 0:00-0:30. Meena in Nashik repaid her gold loan 12 days ago. The branch says "come next week". She does not know the RBI limit.
- 0:30-1:15. Five taps. The card says "Due: same day, at most 7 working days. Para 35. Today you are 4 working days late." The rupee counter ticks to "up to Rs 20,000 may be owed, if the delay is the lender's".
- 1:15-1:45. Hindi voice readout; the letter appears as a PDF.
- 1:45-2:30. A hidden "advance 31 days" switch shows the escalation card ("Ombudsman route opens", CMS link, 14448).
- 2:30-3:00. Close on the lines "knowing the rule is the product" and "a dated paper trail".

### 6. AWS architecture
- Amplify Hosting or S3 + CloudFront: static PWA, cheap and low-bandwidth.
- API Gateway HTTP API + one Lambda (Python): rules, date maths, case save.
- DynamoDB: case id (random), answers, dates, TTL 30 days. No login, so no Cognito (justified by privacy).
- EventBridge Scheduler: one-time schedule per case, target Lambda, then SES.
- Polly hi-IN: MP3 cached in S3.
- CloudWatch + Budgets alert.
- Optional: Bedrock to rephrase the letter, behind a flag; template fallback. Textract, Transcribe, Translate and SNS-SMS are not used.

### 7. Riskiest assumption, fallback, kill-criteria
- Riskiest: users will recognise this as their own problem, and judges will accept thin prevalence evidence.
- Fallback: frame around the verified rule and the 2026 court cases, and say plainly "we found no national delay statistic".
- Kill if:
  (a) no one in the team can find or speak to 2 real affected people in a few hours;
  (b) a primary-text check shows the compensation does not apply the way I read it (e.g. the lender-fault condition makes the output almost always "unclear");
  (c) Polly Hindi cannot run in the account's region (then ship text only; not fatal).

### 8. Why innovative and Indian-specific
- It turns two RBI paragraphs into a personal, ticking, rupee-denominated entitlement.
- It covers gold loans, which is a deeply Indian household instrument, including farm credit and RRBs.
- It uses a rules engine over cited text, not an LLM, which is easy to defend to judges.
- It links to Virasat Saathi: the property-documents circular has a legal-heir clause.

### 9. Self-score (against the four official criteria)
| Criterion | Score | Reasoning |
|---|---|---|
| Bharat Impact (30) | 21 | Real rights, new gold-loan boom, RRB/co-op coverage. No prevalence number; the affected share is small. |
| Working AWS Build (25) | 21 | Entire core on Free-Plan services, no OCR dependency. SES sandbox and the Polly region need a day-1 check. |
| Innovation (25) | 16 | Same pattern as the judge's Virasat; no tool found, but Play Store and GitHub were not searched; a bigger team could copy it. |
| Demo (20) | 16 | The ticking rupee counter and the time-jump are memorable, but the story is less emotional than a deceased-customer claim. |
| **Total** | **74** | Below Virasat Saathi (78). |

### 10. Venture view (narrowed)
- **(a) Landscape.** Lender blogs and news explain the rule; the RBI CMS portal accepts complaints; consumer commissions hear cases; nothing found computes entitlement from the user's facts or drafts the letter. UNVERIFIED: app stores, GitHub, Product Hunt not searched. State this limit in Q&A.
- **(b) Reach.** Mobile-web PWA with a few KB of JSON, Hindi and English, usable on a shared phone. Assisted use by a family member, a CSC operator or an NGO volunteer. A link can be shared by WhatsApp message with no integration needed. Honest limit: borrowers must know to look for it. A real channel is a printed QR at gold-loan counters, which we cannot arrange.
- **(c) Measurement.** Before/after for the demo:
  - Time for 3 volunteers to produce a correct dated complaint from the RBI text versus from our tool (time it before submission; do not invent a number).
  - Rupees: the computed "up to Rs X" for the scenario.
  - Steps: from "search and read circular, calculate days, write letter, find portal" to 5 taps.
- **(d) Why now.** Gold-loan directions came into full force 1 Apr 2026 (OPENED). The Ombudsman scheme was revised in 2026 (SEARCH-ONLY). 2026 court rulings on retained documents (SEARCH-ONLY).
- **(e) Copy-resistance.** Low. A fintech could copy it in a week. The only moat is verified, cited rule text and honest scoping, which matters for Innovation: do not oversell novelty.

---

## Idea 2: UPI Haq Meter — "money left my account, did the bank pay me for the delay?"

Conditional. This is a weaker idea that I am including because it is the most universal everyday problem in my lens, not because it is likely to win.

### 1. Pitch
You paid by UPI, IMPS, card or ATM and the money left your account but the payment failed. Enter the date and scenario to see the RBI deadline for reversal, how many days the bank is late, the Rs 100 per day it owes, a ready complaint, and the next escalation date.

### 2. Problem and verified evidence
OPENED(https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=11693&Mode=0), RBI TAT circular (RBI/2019-20/67, September 2019). Date and number come from search results; the fetched page gave the table:

| Channel and scenario | Reversal deadline | Compensation |
|---|---|---|
| ATM: debited, cash not dispensed | T+5 | Rs 100 per day after T+5 |
| Card to card: not credited | T+1 | Rs 100 per day after T+1 |
| Card PoS: no merchant confirmation | T+5 | Rs 100 per day after T+5 |
| IMPS: debited, beneficiary not credited | T+1 (beneficiary bank reverses) | Rs 100 per day after T+1 |
| UPI fund transfer: not credited | T+1 | Rs 100 per day after T+1 |
| UPI merchant payment: no confirmation | T+5 | Rs 100 per day after T+5 |

- Compensation is to be credited "suo moto" (no complaint needed). The complaint route if not redressed is the Integrated Ombudsman Scheme.
- Not shown in the extract: the card-not-present row. The search summary says days are calendar days (SEARCH-ONLY). Verify before use.
- Credit-report compensation is not in this idea. For reference, OPENED(https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12554&Mode=0): Rs 100 per calendar day after 30 days, a 21+9 day split, paid within 5 working days of resolution.

Evidence of prevalence: **none verified.** I did not find a survey count of unreversed failed UPI debits, and sources conflict on whether banks pay compensation automatically (SEARCH-ONLY). I will not quote a figure.

### 3. Who is affected
Any UPI, IMPS, card or ATM user whose payment fails after debit. A large group by use, but each person's loss is small (money usually returns). The unpaid compensation is Rs 100 per day, a small amount. The harm is mostly anxiety and time.

### 4. Incumbents searched and remaining gap
Searched Google only: PhonePe, Paytm and bank blogs explain the refund process (SEARCH-ONLY); the NPCI UPI Dispute Redressal portal and in-app "raise a dispute" exist; an NPCI circular (FY 2019-20) is online. No compensation calculator found. App stores, GitHub and Product Hunt were not searched. The gap is thin: the apps already have in-app dispute flows. Our added value is only the day-count, the compensation figure and the ombudsman clock.

### 5. MVP and demo
In: a scenario picker (the six table rows), a transaction date, a refund date or "not yet", the engine, a complaint letter, a counter, and a Hindi voice readout.

Out: SMS parsing, OCR of statements, NPCI integration, filing complaints.

Demo: Imran in Lucknow, Rs 2,400 stuck for 9 days on a UPI merchant payment. The counter shows "T+5 passed, 4 days late, Rs 400 owed". The letter is generated, and the time-jump switch opens the Ombudsman card. Honest weakness: the amounts are tiny, and this is less dramatic than idea 1.

### 6. AWS
The same architecture as Idea 1 (static front end, API Gateway, Lambda, DynamoDB with TTL, EventBridge Scheduler to SES, Polly). It can be built as a second playbook JSON for the same engine in under half a day.

### 7. Riskiest assumption, fallback, kill-criteria
- Riskiest: that this is not simply a re-skin of in-app dispute flows. Fallback: present it as a second playbook only.
- Kill if the Play Store check finds an existing compensation-calculator app, or if the RBI circular was superseded (UNVERIFIED: the framework may have been amended; check RBI Master Directions).

### 8. Innovation and Indian relevance
The Rs 100 per day rule is little known. UPI is uniquely Indian infrastructure. But the idea is thin on novelty.

### 9. Self-score
| Criterion | Score | Reasoning |
|---|---|---|
| Bharat Impact (30) | 18 | Universal use but small stakes, no prevalence number. |
| Working AWS Build (25) | 21 | Very easy, deterministic. |
| Innovation (25) | 11 | A calculator and letter generator; in-app flows exist. |
| Demo (20) | 13 | Relatable, low drama. |
| **Total** | **63** | |

### 10. Venture view (narrowed)
- **(a) Landscape.** UPI apps and bank in-app disputes, the NPCI portal, RBI CMS, explainer blogs. None found computes compensation. UNVERIFIED: app stores not searched.
- **(b) Reach.** Mobile-web PWA, Hindi and English. Everyone with UPI can use it. The user must remember to open it after a failure.
- **(c) Measurement.** Days late and rupees owed shown in the demo; time to a complaint letter (measure with 3 volunteers).
- **(d) Why now.** The rule has existed since 2019 (not new). UPI is ubiquitous; ask the judges, not the data (UNVERIFIED scale numbers).
- **(e) Copy-resistance.** None. Any payments app could add it quickly. That is why it ranks second.

---

## Final recommendation

If the team is building Virasat Saathi (the judge's #1), **add Wapsi Ghadi as its second playbook** and show it for 20 seconds. The judge asked for a shared engine plus one clear story. Both draw on a primary RBI document, both use only Free-Plan services, and both end in a dated paper trail.

If the team wants a standalone alternative to Virasat in my lens, Wapsi Ghadi is it (self-score 74 against Virasat's 78). Idea 2 is a playbook, not a submission.

Do first (hours): (1) Play Store and GitHub search for existing tools; (2) check Polly hi-IN and SES in the account's region; (3) read paras 35-36 and 46-47 of the gold Directions and paras 2 and 5-7 of the documents circular, and sign off the JSON; (4) find 2 real affected people or reports before recording the video.

## Source list
Opened:
- https://docs.aws.amazon.com/accounts/latest/reference/supported-services-sign-up-new.md
- https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12859
- https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12535&Mode=0
- https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=11693&Mode=0
- https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12554&Mode=0

Search-only (not opened):
- https://www.rbi.org.in/commonman/english/scripts/FAQs.aspx?Id=3407
- https://www.scconline.com/blog/post/2026/06/25/bank-liable-loss-title-documents-full-loan-repayment/
- https://www.livelaw.in/consumer-cases/federal-bank-liable-for-illegally-retaining-borrowers-original-title-deeds-after-loan-closure-palakkad-consumer-commission-541215
- https://www.verdictum.in/bombay-high-court/in-vogue-creations-v-state-bank-of-india-2026bhc-as36037-db-security-documents-bank-loan-1621392
- https://www.cibil.com/framework-for-compensation
- https://righttoinformation.wiki/_export/xhtml/loan-closure-property-documents-not-returned-rbi-5000-compensation
- RBI sectoral bulletins: https://www.rbi.org.in/Scripts/BS_ViewBulletin.aspx?Id=24535
