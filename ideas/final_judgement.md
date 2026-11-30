# Final judgement: Campus to Cloud, Round 1 (deadline 30 Nov 2026, 23:59 IST)

Date of this pass: 29 Nov 2026. Weights: Bharat Impact /30, Working AWS Build /25, Innovation /25, Demo and Storytelling /20.

Evidence tags: [VERIFIED] = I opened the primary text myself in this pass (RBI pages, UGC Gazette PDF, RBI FAQ PDF, AWS docs). [PRESS] = news or vendor page seen via search. [UNVERIFIED] = could not confirm. Hunter claims I did not re-check keep the hunter's tag.

Scope note: I read the brief, `judgement_ideas.md` and all four `*_v2.md` files in full. I relied on the first judge's verdict for the round-1 hunter files rather than re-reading them line by line. My web tool cannot search Play Store, App Store or GitHub directly, so "no app found" below means "none surfaced in web search", not "none exists". Section 2 gives a 10-minute manual check to run before anyone says "first".

---

## 0. Verdict in five lines

1. **Decision: B, a single generic "rights clock" engine with exactly three playbooks, all from one regulator (RBI), sharing one escalation ladder. Hero = Virasat Saathi. Playbook 2 = Wapsi Ghadi. Playbook 3 = Paisa Atka.**
2. Product name: **Haq Ghadi (हक़ घड़ी), "the rights clock"**, shipped as three named playbooks.
3. Honest score: B about 80/100 if executed; A (Virasat alone) about 75; B's downside if the team spreads thin is about 70. B wins on expected value because playbooks 2 and 3 are data files plus Hindi strings, not new code, and because they raise Bharat Impact and the "AWS build used well" score.
4. Reject Challan Ghadi (its rules are not confirmed anywhere I could open and state timelines conflict) and demote Fee Wapsi to "do not build" (different regulator and ladder, refund schedule not primary-sourced).
5. Biggest risk: a wrong legal statement or a wrong "clock start" in front of AWS judges. Mitigation is section 6.

The "rights clock" observation is correct and the team should say it out loud, not hide it. It is also a weakness: the AWS Builder Center already has a Sept 2026 post, "Indian MSMEs are owed Rs 81 lakh crore, I built the interest calculator nobody had", a deterministic-engine, "no model touches any number" calculator for MSMED Act interest on Lambda and DynamoDB (https://builder.aws.com/content/3JZCTJgkJyTBTGx0Y4rxHcyZZIo/indian-msmes-are-owed-indian-rupee81-lakh-crore-i-built-the-interest-calculator-nobody-had). Judges and other entrants will have seen "deterministic rules plus calculator". So the pattern alone earns about 12 to 14 of 25 Innovation points. The remaining points must come from (a) the full enforcement ladder, not just a calculator, (b) one coherent regulator-backed engine, (c) Hindi voice and assisted-use design, (d) visible verification discipline. Section 3 makes the case.

---

## 1. Scores (my own, strict)

| Candidate | Impact /30 | Build /25 | Innov /25 | Demo /20 | Total | Gate / note |
|---|---|---|---|---|---|---|
| **B. Haq Ghadi engine, 3 RBI playbooks, Virasat hero** | 24 | 22 | 19 | 15-16 | **80** | PASS if cut rules (section 5) are obeyed |
| A. Virasat Saathi alone | 22 | 20 | 17 | 16 | **75** | PASS |
| Wapsi Ghadi alone | 20 | 21 | 15 | 15 | 71 | PASS; thinner prevalence evidence than Virasat |
| Fee Wapsi (UGC) | 19 | 20 | 14 | 14 | 67 | Cond: refund tiers not primary-sourced, different ladder |
| Naam Milan / Scholarship Doctor (no OCR) | 21 | 16 | 15 | 13 | 65 | Cond: no official rejection-reason list |
| Paisa Atka alone | 16 | 22 | 11 | 13 | 62 | PASS technically; Innovation capped (NPCI UPI Help, in-app disputes) |
| Challan Ghadi | 19 | 16 | 15 | 15 | 62 | **FAIL gate**: rules not verified, conflict across sources |
| Sarkari Ghadi (Maharashtra RTS) | 17 | 14 | 14 | 12 | 57 | Cond: Aaple Sarkar already portal-tracks and appeals |

Differences from the hunters and the first judge: I score Wapsi Ghadi 71 (hunter: 74) because no prevalence number exists and the court cases are press-only. I score Challan Ghadi 62 (hunter: 75) because the hunter's own kill criterion (Gazette unreadable) was never cleared and my search also found only draft Gazette notices and conflicting 15-day versus 30-day payment windows. I score Fee Wapsi 67 (hunter: 71).

---

## 2. Entrepreneur lens: incumbents, reach, metric, why now, copyability

Common incumbents for every RBI playbook (these exist, and the pitch must acknowledge them honestly):
- RBI Complaint Management System (CMS) portal and 14448 contact centre. They accept a complaint; they do not compute entitlement, count days, or draft the first letter. [VERIFIED in the RB-IOS 2026 FAQ] https://www.rbi.org.in/commonman/Upload/English/FAQs/PDFs/RBIOS01072026.pdf
- Bank-side grievance pages, blogs and explainers: IDFC First, Paisabazaar, IIFL, trak.in etc. All static text. [PRESS]
- I found no open-source repo, app or Product Hunt listing that generates bank or RBI Ombudsman complaint drafts. [PRESS, search only; absence of evidence] An RBI Hub page describes a proposed AI grievance-handling system for RBI itself, not a consumer app: https://rbihub.in/?p=17770

### 2.1 Virasat Saathi (deceased customer's bank claim, hero)
- **Incumbents (new finding, the earlier files missed this):** several banks already run bank-side online death-claim portals with upload and tracking: IOB launched one on 18 Feb 2026 with 15-day promise for claims up to Rs 15 lakh (https://www.angelone.in/news/personal-finance/indian-overseas-bank-launches-online-death-claim-portal-promises-settlement-within-15-days-for-claims-up-to-15-lakh); PNB (https://www.pnb.bank.in/Deceased-Claim-cases.html), Canara (https://csis.canarabank.bank.in/dcs/Home/Docs), SBI CRCF FAQ (https://crcf.sbi.co.in/ccf/Forms/FREQUENTLY%20ASKED%20QUESTIONS.pdf), Union Bank policy 2026-27. [PRESS / bank pages]. RBI's own UDGAM portal finds unclaimed deposits. Legal-heir-certificate guides are on BankBazaar, ClearTax, Housing.com and state e-District portals. [PRESS]
- **Honest gap:** each bank portal is bank-specific, files the claim, and does not tell the family what the bank may NOT demand (succession certificate for a nominee case), does not run a customer-side clock against the bank, and does not draft the delay and interest letter or the next escalation. No neutral cross-bank navigator found. So the Innovation claim must be worded "customer-side, neutral, clock-and-escalation", never "first claim tool". The bank portals also strengthen Why Now: the rules are forcing banks to build intake; families still need the knowledge layer.
- **Reach (real, not imagined):** direct users are often older, so the realistic channels are a grandchild or relative with a phone, a CSC operator, a bank-friend, an NGO or gram panchayat volunteer, and WhatsApp share of a link. Design for assisted use: one question per screen, Hindi voice, large type, under 300 KB.
- **Measurable before/after (collect these before recording; do not invent numbers):**
  1. Myth quiz: ask 10 people by WhatsApp "does the family need a succession certificate to claim a nominee's Rs 2 lakh savings account?" Report how many say yes before the tool (RBI para 9 says the bank shall not insist). Show the same 10 the tool, ask again.
  2. Stopwatch: 3 to 5 volunteers produce a correct, paragraph-cited document list and cover letter from the RBI PDF alone versus from the tool.
  3. Accuracy: 30 scripted test cases (nominee/no nominee, co-op/other bank, amount below/above threshold, locker, will) with expected outputs hand-computed from the RBI text; report N/N passing.
- **Why now (all primary or well-reported):** Directions issued 26 Sep 2025, bank compliance outer date 31 Mar 2026 [VERIFIED]; Odisha Keonjhar case Apr 2026, RDC preliminary probe blamed branch staff for not guiding the man, branch manager suspended, nationwide advisory to all 28 RRBs [PRESS: https://odishabytes.com/viral-skeleton-to-bank-case-bank-at-fault-reveals-odisha-rdc-preliminary-probe/ , https://www.thestatesman.com/india/odisha-skeleton-incident-prompts-centre-to-issue-nationwide-advisory-for-regional-rural-banks-1503608909.html , https://www.orissapost.com/odisha-skeleton-incident-prompts-suspension-of-bank-manager-fresh-directive-issued/]; bank officers' associations dispute the RDC findings, so keep the hero line neutral. IOB portal Feb 2026.
- **Copyable in a week?** Yes, by a larger team, for one playbook. Moat in hackathon terms: verified paragraph-level citations, engine generality, Hindi voice, honest scope limits. Say so in Q&A.

### 2.2 Wapsi Ghadi (gold or property papers not returned after loan closure)
- Incumbents: lender blogs (IIFL https://www.iifl.com/blogs/gold-loan/5000-per-day-penalty-late-gold-return-borrower-rights , trak.in, Zerodha Varsity), righttoinformation.wiki letter templates, RBI CMS, consumer commissions. No calculator or clock tool surfaced. [PRESS, search only]
- Reach: gold-loan borrowers (farmers, small traders, women), via NBFC/bank branch conversation, family phone, CSC. Honest limit: borrowers must think to look.
- Metric: rupees shown per day late (Rs 5,000/day), days late computed, time to a cited letter versus manual. No national delay statistic exists; hunter and I both found none. Say "we found no national count".
- Why now: gold directions compliance date 1 Apr 2026 [VERIFIED]; gold-loan boom; 2026 court rulings on retained title deeds [PRESS: scconline, livelaw, verdictum, hunter-only].
- Copyable: low barrier. Same moat statement.

### 2.3 Paisa Atka (failed UPI/ATM/IMPS/card, Rs 100/day)
- Incumbents: NPCI "UPI Help" AI assistant (pilot Oct 2025, powered by NPCI's FiMI model per Feb 2026 announcement; checks status, logs and tracks complaints; accessed via banks and DigiSaathi, UPI-app integration "coming"; none of the coverage mentions compensation owed) [PRESS: https://paytm.com/blog/news/npci-upi-help-ai-assistant-pilot , https://www.newkerala.com/news/a/npci-launches-fimi-ai-model-power-upi-support-339.htm]; every UPI app's in-app dispute flow; NPCI dispute redressal page; Tech2 explainer of the Rs 100/day rule (https://www.tech2.com/tech2/upi-transaction-failed-heres-how-to-seek-compensation-as-per-rbis-rule-text-ws-l-10225991.html). No compensation calculator found. [PRESS]
- Why it is only playbook 3: universal and relatable but small stakes, thin Innovation, and NPCI could add "compensation owed" any week.
- Reach and metric: shopkeepers, gig workers; "days late" and "Rs owed" per case; time to complaint.

### 2.4 Fee Wapsi (UGC), 2.5 Challan Ghadi, 2.6 Naam Milan (brief)
- Fee Wapsi: incumbents UGC e-Samadhaan (complaint box), righttoinformation.wiki template, Careers360 explainers. [hunter-OPENED] Legal hooks verified by me from the Gazette PDF (section 4). Not chosen: different regulator and ladder (SGRC, Ombudsperson, e-Samadhaan) breaks the "one shared ladder" design; refund percentage tiers and cut-off dates differ across sources (Sep 30 vs Oct 31 for the full-refund window; Rs 1,000 vs Rs 5,000 or 5% processing caps), and I could not open the UGC letter itself.
- Challan Ghadi: incumbents Parivahan/mParivahan, Paytm, Acko, Cars24 (check and pay). Gap real, but rules unstable: I found only draft Gazette entries (egazette 2026/273980, 2026/269155 appeared in search; not confirmed final), conflicting payment windows (30 vs 15 days), states implementing differently (Gujarat, Delhi, Chandigarh reports). Do not ship a clock the team cannot source.
- Naam Milan: incumbents NSP VANI assistant, Buddy4Study. No official rejection-reason list; false reassurance risk. Skip.

---

## 3. Why B beats A and C, by the four criteria

**Bharat Impact (30).** A covers one life event. B covers three universal touchpoints: a death in the family (every household eventually), a secured loan closed (gold and property), and a failed payment (every UPI user). All three sit under RBI protections that most citizens do not know. Evidence is honestly uneven (Virasat harm anecdotal but vivid; Wapsi harm court-case-based; Paisa Atka harm small) and the brief must say so. 24 versus 22.

**Working AWS Build (25).** The strongest build story is not "a calculator" but a reusable serverless engine: one Lambda that evaluates a playbook JSON, DynamoDB case store with TTL, EventBridge-driven clock, SES reminders, Polly Hindi, static hosting. Adding a playbook without code changes is the evidence that the services are "used well". All on Free Plan services (section 7). 22 versus 20.

**Innovation (25).** Same-shape calculators exist (the MSME post). What is fresh: (1) a clock that runs against an institution with a drafted escalation at each stage, tied to the RB-IOS 2026 precondition (below); (2) coherent RBI rights suite; (3) engine-as-data. 19 versus 17.

**Demo (20).** B risks dilution. Mitigation: 1 minute 50 seconds on Virasat end to end, 30 seconds on "same engine, new rulebook", the rest on proof. If the team cannot keep playbooks 2 and 3 to 30 seconds total, they must be cut from the video. 15 to 16 versus 16.

**Why not C (something else).** I found nothing in either round that beats a verified-rules, Free-Plan-safe, emotionally clear story. The only genuinely different candidates (Driver Dhan Meter, 1930 in 60 Seconds, Scholarship Doctor) each carry a fragile dependency (screenshot parsing, aging fraud-refund content, OCR on a Paid-Plan service). Do not start something new tonight.

**The ladder that makes the engine honestly generic (verified, and it corrects the hunters).** From the RBI Integrated Ombudsman Scheme 2026 FAQ [VERIFIED]: you must first complain to the regulated entity with proof; you may go to the RBI Ombudsman if there is no reply within 30 days, or within the time specified by RBI/NPCI/card networks, whichever is higher, or if you are dissatisfied with the reply; the complaint must reach the Ombudsman within 90 days of that timeline expiring or the last communication, whichever is later; complaints made without first approaching the entity with proof are inadmissible. Filing: https://cms.rbi.org.in , crpc@rbi.org.in , or post to CRPC Chandigarh; 14448 IVRS with Hindi and ten regional languages. Consequences for the design:
- A day-16 delay does NOT open the Ombudsman. The stage after the 15-day breach is a written complaint to the bank (grievance officer / nodal officer) with acknowledgement; the Ombudsman door opens 30 days after the bank receives that complaint. The first judge's and hunters' "day 16 then RBI" phrasing is wrong; use "day 16 complaint to bank, then wait 30 days, then CMS".
- The drafted dated letter is therefore a legal precondition for the next step, not decoration. This is the answer to "a PDF does not compel a bank".
- The scheme replaced the 2021 scheme from 1 Jul 2026 and shortened the filing window from one year to 90 days (confirmed by the RBI FAQ text above and corroborated in press). The earlier hunter files that said "one year" are out of date.

---

## 4. Legal and rule claims: verified, partly verified, unverified

All paragraph numbers below were read by me from the RBI page text this pass unless marked otherwise.

### Claim 1. Virasat Saathi: RBI "Settlement of Claims in respect of Deceased Customers of Banks Directions, 2025" (26 Sep 2025, RBI/2025-26/82) https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12901&Mode=0
- [VERIFIED] Para 5: implement not later than 31 Mar 2026. Para 6(a): applies to "all commercial banks and co-operative banks"; para 6(b) excludes government savings schemes (PPF, SCSS etc.).
- [VERIFIED] Para 9: nominee/survivor claim needs claim form (Annex I-A), death certificate, OVD of the claimant; bank "shall not insist on production of legal documents such as Succession Certificate".
- [VERIFIED] Para 7(h) threshold for the no-nominee simplified route: Rs 5 lakh for co-operative banks, Rs 15 lakh for any other bank, or a higher limit the bank fixes. Para 10 applies the simplified procedure below the threshold.
- [VERIFIED] Para 27: banks use standardised forms; forms are Annex I-A to **I-H** (I-A nominee/survivor, I-B legal heirs, I-C indemnity bond, I-D disclaimer, I-E legal-heir declaration, I-F locker inventory, I-G safe-custody inventory, I-H indemnity with valuation). The earlier files said I-A to I-E; do not list only five. Para 28: forms at all branches and on the website.
- [VERIFIED] Para 29: claimant may lodge at any branch against acknowledgment; bank lists missing documents; confirms receipt when complete. Para 30: online lodgement is optional for banks.
- [VERIFIED] Para 31: deposit claims settled within 15 calendar days of receipt of **all required documents**. Para 32: same for lockers and safe custody. Para 33: delay attributable to the bank carries interest at not less than Bank Rate + 4% p.a., and reasons must be given. Para 34: locker/safe custody compensation Rs 5,000 per day of delay.
- [VERIFIED, important] The Directions set **no escalation route**; the ladder is bank grievance officer, then RB-IOS 2026 (above).
- [VERIFIED, important for the clock] The 15 days start only when the bank has all required documents, evidenced by the para 29 acknowledgement. The tool must say "ask the branch for a written acknowledgement that your documents are complete" and the clock starts from that date, not from the first visit.
- [PARTLY VERIFIED] Coverage of Regional Rural Banks and small finance banks: para 6(a) does not name them and "commercial bank" is not defined in para 7. The companion Nomination Directions define "bank" to include Regional Rural Banks, and the Centre issued an advisory to all RRBs after Odisha (PRESS). Treat as "applies, per RBI's usage and the Centre's advisory; confirm with your bank" and show a small notice for RRB/SFB users. Do not state it as certain.
- [UNVERIFIED] The current numerical Bank Rate. Do not hard-code. Make it an editable field defaulting to a clearly labelled "illustrative" value, with the formula shown, and link rbi.org.in. One secondary source said "effective 1 Jan 2026"; RBI's own text says "not later than 31 Mar 2026" so use that.
- [UNVERIFIED] Succession of property under wills, joint accounts with survivorship, minors, and state-specific legal-heir certificate procedures: out of scope; the gate screen sends these users to a lawyer, DLSA or the bank.

### Claim 2. Wapsi Ghadi: RBI gold and silver collateral Directions 2025 https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12859 and property-documents circular RBI/2023-24/60 (13 Sep 2023) https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12535&Mode=0
- [VERIFIED] Gold para 35: release "on the same day but in any case, not exceeding a maximum period of seven working days" after full repayment or settlement. Para 46: if reasons for delay are attributable to the lender, Rs 5,000 for each day beyond para 35's timeline; if not the lender's fault the lender must say why. Para 4: compliance no later than 1 Apr 2026. Para 5: covers commercial banks including RRBs, urban and rural co-operative banks, and all NBFCs including HFCs; loans for consumption or income generation including farm credit.
- [VERIFIED] Property papers para 2: release originals and remove registered charges within 30 days of full repayment/settlement. Para 6: Rs 5,000 per day of delay where the lender is at fault. Para 7: for lost or damaged documents, duplicates at the lender's cost and 30 extra days, so penalty counts after 60 days. Para 9: applies where release falls due on or after 1 Dec 2023. Scope header explicitly includes small finance and regional rural banks (not payments banks), co-operative banks, NBFCs, HFCs. This circular is from 2023, not 2025; the earlier loose recollection was wrong.
- [UNVERIFIED] The definition of "working day" in the gold Directions (not defined in the text I read). Compute Mon to Fri conservatively and show "ask the branch for its holiday count".
- [UNVERIFIED] Court-case evidence (Chennai DCDRC, Palakkad, Bombay HC In Vogue Creations) is search-summary only. Cite as "reported", never as a rule.
- Condition to print on every output: "may be owed if the delay is attributable to the lender" and clock starts after full repayment and completion of closure formalities (press-reported exceptions: borrower has not completed closure formalities or identity verification).

### Claim 3. Paisa Atka: RBI TAT circular RBI/2019-20/67, 20 Sep 2019 https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=11693&Mode=0
- [VERIFIED] ATM (cash not dispensed) T+5; card-to-card T+1; card-present PoS T+5; IMPS T+1; UPI transfer not credited T+1; UPI merchant payment T+5; AEPS merchant T+5; APBS T+1; NACH T+1; PPI on-us T+1; Rs 100 per day of delay beyond TAT; "T is the day of transaction and refers to the calendar date"; compensation "suo moto, without waiting for a complaint". Card-not-present and AEPS-not-credited rows are blank in the page text. The page shows no supersession note.
- [UNVERIFIED] Whether RBI re-issued or consolidated this inside a later Master Direction (RBI consolidated many circulars into entity-wise Directions from Nov 2025; my search found no amendment). RBI separately issued final amendments on customer liability for electronic banking transactions on 24 Jun 2026, effective 1 Jan 2027 (press release prid=63011, listed in search results; I did not open it); that covers unauthorised and fraudulent transactions, not failed ones. Add a visible "verified on" date and a link; day-one 20-minute check of rbi.org.in notifications.

### Claim 4 (the ladder). RB-IOS 2026 FAQ [VERIFIED] as in section 3.

### Claim 5. UGC grievance regulations (relevant only to rejecting Fee Wapsi)
- [VERIFIED by me from the Gazette PDF text] Reg 3(1)(f)(vi) withholding certificates to compel fees; (ix) delay in scholarships; (xiii) delay in or denial of refund on withdrawal within the prospectus time, subject to UGC guidelines; SGRC report "preferably within a period of 15 working days"; appeal to the Ombudsperson within 15 days of the decision; Ombudsperson to make all efforts to resolve within 30 days. 
- [UNVERIFIED] Refund percentage tiers and processing-fee caps; sources differ. This is why it is not in the build.

### Claim 6. Challan 45-day rule [UNVERIFIED, FAIL]
Press consistently reports a 45-day contest window with deemed acceptance, but payment windows conflict (30 vs 15 days), states implement differently, and the only Gazette items I could find were drafts dated June 2026. Not safe to ship.

### Claim 7. AWS facts [VERIFIED today from https://docs.aws.amazon.com/accounts/latest/reference/supported-services-sign-up-new.md]
- Free Tier list of the new sign-up includes API Gateway, Bedrock, CloudFront, CloudWatch and Logs, Cognito, DynamoDB, EventBridge, Lambda, Polly, SES (deliverability dashboard not supported), SNS, SQS, S3, Step Functions, Amplify, Budgets, CloudFormation, X-Ray.
- Paid Plan only: **Textract, Transcribe, Translate, AWS End User Messaging SMS**. Multi-Region and cross-Region features are not supported for any service.
- Region is chosen by the account type; the first judge confirmed new India accounts can land in ap-southeast-2 (Sydney) [first judge VERIFIED, not re-opened by me]. Bedrock access for a Free-Plan account is uncertain (first judge cited forum reports of "not allowed for this account"). Polly Hindi voices (Kajal neural, Aditi standard, Arjun and Kiara generative) [first judge VERIFIED, not re-opened]; test the chosen voice in the account's region.
- [General AWS knowledge, not re-verified here] SES starts in sandbox (send only to verified addresses and verified sender). SNS SMS to India requires DLT registration. The AWS page lists "Amazon EventBridge" without naming Scheduler; test it in the console.

---

## 5. A, B or C: decision and the exact B design

**Decision: B, with these hard limits so the build does not balloon.**

1. **Three playbooks only**, in this order of priority: Virasat Saathi (hero, full depth), Wapsi Ghadi (gold + property papers, one screen family), Paisa Atka (six scenario rows from the RBI table, plus escalation). Same regulator, same ladder, same letters-to-bank to Ombudsman stages.
2. **Playbooks 2 and 3 are data, not code.** If either needs a new engine feature beyond the list below, cut it.
3. **Hard gates:** G1 (end of 29 Nov, about 23:00): engine plus Virasat working end to end on the live URL. If not met, kill playbooks 2 and 3 and ship A. G2 (30 Nov, about 15:00): playbooks 2 and 3 live and tested, else show them as static "coming" cards and do not claim them. Video recording starts at 17:00 on 30 Nov regardless.
4. No Fee Wapsi, no Challan Ghadi, no OCR, no voice-in, no SMS, no Bedrock on the critical path.

**The generic engine (exactly these primitives):**
- **Playbook JSON** per rulebook: `id`, titles (en, hi), `sources[]` (label, URL, paragraph list), `verified_on`, `intake[]` (typed fields: date, choice, yes/no, money), `gates[]` (when the tool must say "this case is outside scope, see a lawyer/DLSA/bank", with citation), `entitlements[]` (conditions, "bank may ask" and "bank may not insist" texts en/hi with para cites), `clocks[]` (start field, offset in N calendar or working days, label, cite), `accruals[]` (per-day amount or formula after a clock, with the "only if attributable to the lender" note), `letters[]` (template id and trigger: now, or clock breached), `ladder: "rbios2026"`.
- **Shared ladder file** (`rbios2026.json`): stage 1 complaint to the entity with proof and acknowledgement request; wait 30 days or the RBI-specified time, whichever is higher; stage 2 CMS/email/post/14448; 90-day filing limit.
- **Evaluator** `compute(playbook, answers, asOf)` returning gates triggered, entitlements, each clock's due date and days left or late, accrued rupees, next stage with the date it opens, and which letter to show. Pure function, unit-tested.
- **Calendar helpers:** calendar days, Mon to Fri working days (with the holiday disclaimer), per-day accrual, simple per-annum interest (Bank Rate + 4%) as an editable-field formula.
- **Letter generator:** template with placeholders (user-entered name, bank, dates, paragraph cites) rendered as HTML for print-to-PDF; optional server PDF later.
- **Time-travel:** `asOf` request parameter and a visible "Demo time-travel" bar. Label it plainly so judges are not misled.
- **UI renderer:** wizard and result screens generated from the JSON; EN/HI toggle from the JSON strings; Polly audio keyed by string hash.

**Hero: Virasat Saathi.** Reasons: strongest primary document and a news-anchored story; a physical artefact (claim kit); a clock that visibly flips to "late". Wapsi Ghadi supplies the biggest rupee counter (Rs 5,000/day) in a 20-second beat so the demo ends with a visual jolt and proof of generality.

---

## 6. Final recommendation

### Product
**Haq Ghadi (हक़ घड़ी): the rights clock.** One-line pitch: *"RBI already gave you deadlines. Haq Ghadi starts the clock, tells you what the bank may and may not ask for, writes the dated letter, and tells you the day you can escalate, in Hindi and in a minute."* Playbooks: **Virasat Saathi** (family claim on a deceased customer's bank account), **Wapsi Ghadi** (gold or property papers not returned after loan closure), **Paisa Atka** (money debited, payment failed).

### The 3-minute demo, beat by beat
- **0:00 to 0:20, hook.** Keonjhar, April 2026: a man carries his sister's remains into a rural bank branch. Neutral line, no blame: "Nobody had told him which papers the bank needed. Seven months earlier, RBI had written them down, with a 15-day deadline for the bank." Show the RBI Directions heading.
- **0:20 to 0:50, user.** Sunita (synthetic), father died, nominee savings account, Rs 1.8 lakh, a rural/co-operative bank. Hindi wizard, six taps (relationship, account type, bank type, nominee yes/no, amount bucket, will/dispute). Polly reads the card in Hindi: "You need: claim form, death certificate, your ID. The bank cannot insist on a succession certificate (para 9)."
- **0:50 to 1:30, kit and clock.** Download the claim kit (cover letter citing paragraphs, document checklist, acknowledgement-of-complete-documents request). User enters "documents accepted as complete on 1 Dec". Clock: "15 calendar days (para 31): due 16 Dec."
- **1:30 to 2:05, the flip.** Press "Demo time-travel: day 16". Screen goes red: "1 day late. Interest at Bank Rate + 4% p.a. may be owed (para 33)." The delay letter to the bank's grievance officer appears; a real reminder email arrives (SES, verified recipient). Ladder card: "complaint to the bank today; if no reply in 30 days, CMS portal or 14448 (opens 15 Jan)".
- **2:05 to 2:35, same engine.** Switch playbook: Wapsi Ghadi, Meena repaid her gold loan, clock "7 working days", counter ticks "up to Rs 5,000 per day if the delay is the lender's" (para 35 and 46); Paisa Atka tile: "UPI, T+1, Rs 100 a day". Show the 60-line JSON: "a new rulebook is a data file".
- **2:35 to 3:00, proof and close.** Real numbers collected before recording: myth quiz (X of 10 believed a succession certificate was required), stopwatch (A min versus B min), accuracy (N/N tests), architecture strip: Lambda, DynamoDB, EventBridge, SES, Polly, Amplify, "no AI decides your rights". Close: "Your rights already have deadlines. We start the clock."

### MVP scope, two days
**In:**
1. Haq Ghadi shell with three playbook cards, EN/HI toggle with hand-written Hindi (no machine translation).
2. Generic engine, shared RB-IOS ladder, unit tests (30 cases for Virasat, 10 each for the others).
3. Virasat full wizard: relationship, account type, bank type, nominee yes/no, amount bucket (up to Rs 15 lakh, Rs 5 lakh for co-op), will/dispute yes/no, locker yes/no. Outputs: may ask / may not insist, route, 15-day clock, delay interest formula, locker Rs 5,000 a day, "cannot help" gates, forms list Annex I-A to I-H as pointers (link to bank's form; do not recreate forms).
4. Wapsi Ghadi: gold (para 35/46) and property papers (30 days, 60 for lost/damaged), working-day approximation.
5. Paisa Atka: scenario picker (the rows I verified), date maths, Rs 100/day.
6. Letters as HTML with print to PDF, three letter types (claim cover letter, delay complaint, Ombudsperson-stage summary for CMS filing).
7. Dated clocks and reminders: email via SES to a verified address, plus ".ics" calendar download as a no-dependency fallback.
8. Polly Hindi readout (pre-generated MP3s for fixed strings at deploy time, cached in S3, so the demo cannot fail at runtime).
9. Privacy: no Aadhaar, no account number, no names of the deceased stored; DynamoDB TTL 30 days; consent line; "rules verified on" banner with RBI links.
10. Live URL, public repo, README with architecture, 3-minute video, idea brief, build summary.

**Out:** OCR, Textract, Transcribe, Translate, SMS, WhatsApp bot, login, filing on anyone's behalf, scraping, insurance/EPF/MF/shares (link-outs to UDGAM, Bima Bharosa, EPFO, MF Central, IEPF), Fee Wapsi, Challan, Bedrock on the critical path, any claim of legal advice, any Aadhaar handling, any state-specific legal-heir-certificate workflow.

### Minimal AWS architecture (Free-Plan-safe, no Paid-Plan service touched)
- **Hosting:** AWS Amplify Hosting (or S3 plus CloudFront), static front end, HTTPS.
- **API:** API Gateway HTTP API to a small set of Python Lambdas: `compute` (engine), `case` (save, load, TTL), `remind` (scheduled), `letter` (template render).
- **State:** DynamoDB Cases table (random case id, answers without identifiers, clock dates, TTL 30 days). Playbook JSON ships in the deployment package (version-controlled, cited), not in the database.
- **Clock:** EventBridge. First try EventBridge Scheduler one-time schedules; if the Free-Plan console blocks it, use one EventBridge rule on a daily cron invoking `remind`, which scans due cases. Either way SES sends the email. Step Functions Wait is a second fallback (it is on the Free list).
- **Voice:** Polly (hi-IN), generated at deploy time, MP3s in S3 behind CloudFront. Test the voice in the account's region on day one; fallback is text only (and say so).
- **Ops:** CloudWatch Logs, AWS Budgets alert at a few dollars. SES sandbox: verify the sender and every demo recipient in advance.
- **Explicitly not used:** Textract, Transcribe, Translate, SNS SMS, End User Messaging SMS (Paid Plan or DLT-blocked). Bedrock only as an optional "explain simply" flag after G2; if the first test call errors, drop it and do not mention it.
- Build Summary line per service: why Lambda (stateless pure function), DynamoDB TTL (privacy by design), EventBridge (the clock is the product), SES (paper trail), Polly (low-literacy access), Amplify (cheap, global).

### Biggest risk and mitigation
**Risk:** a wrong legal statement or a wrong clock start shown to judges (for example promising interest when the delay is not the bank's, or starting the 15-day clock at the first visit). It would damage Impact and Innovation together.
**Mitigation:**
1. Every output line carries a paragraph cite and the RBI link; engine outputs "may be owed" language with the attributable-to-lender condition; never promise outcomes.
2. One owner reads RBI paras 5 to 10, 27 to 34 and Annexes of the deceased-customer Directions, gold paras 35, 46, 47, property paras 2, 6, 7, and the RB-IOS FAQ, end to end, and signs off the JSON. A law student, CA or bank-employee friend does a 20 to 30 minute review.
3. Clock start for Virasat is the bank's written acknowledgement of complete documents (para 29), stated on screen.
4. Scripted accuracy tests (N of N) shown in the video and repo.
5. Secondary risks: SES sandbox and Polly region (day-one checks); scope creep (G1 and G2 gates); judge Q "does a letter compel the bank?" Answer: RB-IOS requires proof that you first complained; the dated letter is the precondition and the evidence trail.

### Data and legal disclaimers needed
- "Information only, not legal advice. Not affiliated with RBI, any bank or NBFC. Rules summarised from RBI texts, last verified on 30 Nov 2026; check the linked source."
- "We do not file anything for you. Drafts are for you to review and send."
- "Compensation or interest may be payable only when the delay is attributable to the lender/bank, and under the conditions in the cited paragraph."
- RRB and small finance bank notice for Virasat (see Claim 1).
- Privacy: no Aadhaar, account or card numbers, no names of the deceased collected; optional email only for reminders; data auto-deleted after 30 days (DPDP Act 2023 style notice and consent line); demo data is synthetic.
- Hindi strings are hand-written and reviewed by a fluent speaker; Polly voice is machine-generated (say so).
- Odisha case cited neutrally; reported facts differ by source (amount Rs 19,300 to 20,000; bank officers dispute RDC findings).
- "Time-travel" is a labelled demo control, not a real-time feature.

### Idea brief outline (target 2 pages)
1. Problem: Indian rights that already exist in RBI rules but have no clock in the citizen's hands. Three facts: Directions on deceased-customer claims (15 days), gold and property papers (7 working days / 30 days, Rs 5,000 per day), failed payments (T+1 / T+5, Rs 100 per day). The Odisha case as the human anchor.
2. Who it is for: families after a death, gold-loan and home-loan borrowers (farmers, small traders), UPI and ATM users; assisted users (CSC, NGO, grandchildren).
3. What exists and the honest gap: bank death-claim portals, CMS, UPI Help, explainer blogs; none gives a neutral, customer-side clock plus letter plus escalation date.
4. How it works: intake, engine, clock, letters, ladder, Hindi voice; "no AI decides your rights".
5. Architecture and AWS services and why (one paragraph plus diagram).
6. Impact: before/after table (myth quiz, stopwatch, accuracy); what we cannot claim (no outcome data in two days).
7. Verification and safety: sources, verified dates, disclaimers, limits.
8. Why this can scale: new playbook is a JSON file; next playbooks (credit-report dispute Rs 100/day, property-document legal-heir clause, UGC fee refund after the schedule is sourced); distribution via CSCs and bank-friend networks.
9. Team, repo, demo URL.

---

## 7. Build checklist (about 13 tasks, 4 people, hours)

People: **P1 Backend/AWS**, **P2 Frontend/Letters**, **P3 Rules and legal content owner**, **P4 Demo, evidence, deliverables**. About 70 hours total, roughly 17 each, over two days. Keep P3 the single owner of every legal string.

| # | Task | Owner | Hours | Gate |
|---|---|---|---|---|
| 1 | AWS day-one checks: region, Polly hi-IN voice, SES verify sender and demo recipients, Budgets alert, EventBridge Scheduler test, one Bedrock test (drop if it fails) | P1 | 1.5 | Before anything else |
| 2 | Read RBI texts end to end, sign off Virasat JSON (paras 5-10, 27-34), assemble citations; arrange 30-minute outside review | P3 | 5 | G1 |
| 3 | Generic engine and schema: gates, entitlements, clocks, accruals, ladder, `asOf`, unit tests (30 Virasat cases) | P1 | 6 | G1 |
| 4 | API Gateway plus Lambda handlers, DynamoDB with TTL, deploy script (SAM or CloudFormation) | P1 | 3 | G1 |
| 5 | Front end: wizard renderer from JSON, result card, clock timeline, time-travel bar, EN/HI toggle, under 300 KB | P2 | 8 | G1 |
| 6 | Letter templates and print-to-PDF (claim cover letter, delay complaint, Ombudsperson summary); Devanagari font check | P2 | 4 | G1 |
| 7 | Virasat Hindi strings and the pre-generated Polly MP3 pipeline into S3/CloudFront | P4 (strings reviewed by P3) | 3 | G1 |
| 8 | Reminder Lambda plus EventBridge (Scheduler or daily rule) plus SES, with .ics fallback | P1 | 3 | G1 |
| 9 | Wapsi Ghadi JSON (gold 35/46/47, property 2/6/7) plus Hindi plus 10 tests | P3 | 3 | G2 |
| 10 | Paisa Atka JSON (verified scenario rows) plus Hindi plus 10 tests; 20-minute rbi.org.in currency check | P3 | 2.5 | G2 |
| 11 | Field evidence: 1 to 2 real conversations (recent bereaved family, CSC operator or bank staff), 10-person myth quiz before/after, stopwatch with 3 volunteers; record numbers | P4 | 4 | G2 |
| 12 | Idea brief, build summary, architecture diagram, README, repo clean-up (no secrets), AWS Builder alias in submission | P4 and P2 | 5 | 30 Nov 18:00 |
| 13 | 3-minute video: script to beats above, rehearse on the live URL, record, edit with captions (Hindi and English), under 3:00 | P4 (P2 screen-records) | 5 | Record 17:00, final by 20:00 |
| 14 | Final deploy freeze, smoke tests on a phone and on slow network, Drive folder with all deliverables, leader submits (only the team leader's submission counts) by 21:00 | P1 and the leader | 2 | 3-hour buffer before 23:59 |

Cut rule reminder: if G1 slips, ship A (tasks 9 and 10 vanish; the brief says "extensible by design" and shows the JSON only). If any claim cannot be sourced, delete it. Never publish a rule line that lacks a paragraph cite.

---

## 8. Sources opened or searched by me this pass
RBI (opened): https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12901&Mode=0 ; https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12859 ; https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12535&Mode=0 ; https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=11693&Mode=0 ; https://www.rbi.org.in/commonman/Upload/English/FAQs/PDFs/RBIOS01072026.pdf
UGC Gazette (opened): https://thc.nic.in/Central%20Governmental%20Regulations/University%20Grant%20Commission%20(Redressal%20of%20Grievances%20of%20Students)%20Regulations,%202023.pdf
AWS (opened): https://docs.aws.amazon.com/accounts/latest/reference/supported-services-sign-up-new.md ; https://builder.aws.com/content/3JZCTJgkJyTBTGx0Y4rxHcyZZIo/indian-msmes-are-owed-indian-rupee81-lakh-crore-i-built-the-interest-calculator-nobody-had
Press and search (not primary): IOB portal https://www.angelone.in/news/personal-finance/indian-overseas-bank-launches-online-death-claim-portal-promises-settlement-within-15-days-for-claims-up-to-15-lakh ; PNB https://www.pnb.bank.in/Deceased-Claim-cases.html ; Canara https://csis.canarabank.bank.in/dcs/Home/Docs ; SBI FAQ https://crcf.sbi.co.in/ccf/Forms/FREQUENTLY%20ASKED%20QUESTIONS.pdf ; Odisha probe https://odishabytes.com/viral-skeleton-to-bank-case-bank-at-fault-reveals-odisha-rdc-preliminary-probe/ , https://www.thestatesman.com/india/odisha-skeleton-incident-prompts-centre-to-issue-nationwide-advisory-for-regional-rural-banks-1503608909.html ; UPI Help https://paytm.com/blog/news/npci-upi-help-ai-assistant-pilot , https://www.newkerala.com/news/a/npci-launches-fimi-ai-model-power-upi-support-339.htm ; gold-return explainer https://www.iifl.com/blogs/gold-loan/5000-per-day-penalty-late-gold-return-borrower-rights ; failed-UPI explainer https://www.tech2.com/tech2/upi-transaction-failed-heres-how-to-seek-compensation-as-per-rbis-rule-text-ws-l-10225991.html ; UGC refund tiers (secondary) https://news.careers360.com/ugc-asks-colleges-universities-refund-students-fee-comply-policy-2024-25-admissions ; challan reports https://www.newkerala.com/news/a/gujarat-e-challan-system-strengthened-fixed-timelines-dispute-319.htm , https://www.onmanorama.com/news/india/2026/01/25/stricter-vehicle-challan-rules.html ; RBI customer-liability amendment press release https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=63011 (listed in search, not opened).
Manual check before saying "first" (10 minutes, anyone): search Play Store and App Store for "deceased bank claim", "RBI complaint letter", "UPI refund compensation"; GitHub for "RBI ombudsman complaint generator"; Product Hunt for "rights clock".
