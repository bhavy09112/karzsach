# Hunter 3 (round 2): Government services, welfare and everyday paperwork

Date: 29 Nov 2026. Deadline 30 Nov 2026 23:59 IST.
Tags: OPENED(url) = I fetched the page and read the extract. SEARCH-ONLY = seen in search results, not opened. UNVERIFIED = could not trace.
I was cut off by a usage limit mid-research, so several checks below are SEARCH-ONLY. I say where.

## Honest headline

Two ideas pass my bar. A third (a BNSS "FIR rights clock") was dropped because I could not verify the statute text (section 7). **Neither of my ideas clearly beats Virasat Saathi (judge: 78).** My best is Paisa Atka (self-score 68). If the team has already started Virasat Saathi, I would not switch. If it hasn't, Paisa Atka is a more universal story, but Virasat's legal source is stronger and its Innovation is higher.

What I took from the judge's critique and applied:
- Core must run on Free-Plan-safe services only (no Textract/Transcribe/Translate/Bedrock on the critical path).
- One primary legal source, rules small, versioned and cited in the UI.
- Hindi strings hand-written, voiced by Polly. Not machine-translated legal text.
- "A PDF does not compel a bank" is the standing objection. Both ideas answer it with a dated clock and a named next escalation step.

AWS facts used, from the judge's file (not re-opened by me): Free Plan lists Lambda, API Gateway, DynamoDB, S3, CloudFront, Amplify, EventBridge, SES, SNS, Cognito, Polly, Bedrock. Textract/Transcribe/Translate are Paid-Plan-only (judge OPENED https://docs.aws.amazon.com/accounts/latest/reference/supported-services-sign-up-new.md). New India accounts may sit in ap-southeast-2 (judge OPENED https://docs.aws.amazon.com/accounts/latest/reference/project-regions.md). Polly Hindi voices exist: Kajal, Aditi, Arjun, Kiara (judge OPENED https://docs.aws.amazon.com/polly/latest/dg/available-voices.html). SES sandbox needs verified recipients (my knowledge, UNVERIFIED here). SMS to India needs DLT, so use email and in-app only.

---

## IDEA 1: Paisa Atka ("Rs 100 a day is owed to you") - failed-payment refund and compensation clock

### (1) Pitch
Your UPI/ATM/card payment failed and the money left your account. Enter 4 facts. The app tells you the exact RBI deadline for the bank to reverse it, how many days late it is today, the compensation owed (Rs 100 per day), a ready complaint to the bank's nodal officer citing the RBI circular, and a 30-day clock to the RBI Ombudsman.

### (2) Problem and verified evidence
- RBI circular RBI/2019-20/67 (DPSS.CO.PD No.629/02.01.014/2019-20), issued 20 Sep 2019, effective 15 Oct 2019. OPENED(https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=11693&Mode=0). Annex scenarios, all "Rs 100 per day of delay beyond" the TAT:
  - ATM debited but no cash: T+5.
  - UPI transfer, beneficiary not credited: T+1. UPI merchant payment, no confirmation: T+5.
  - IMPS not credited: T+1. Card-to-card: T+1. Card-present PoS: T+5. AEPS merchant confirmation: T+5. APBS, NACH: T+1. PPI on-us: T+1.
  - Compensation "shall be effected to the customer's account suo moto, without waiting for a complaint or claim". TAT is "the outer limit". Escalation: the Reserve Bank - Integrated Ombudsman Scheme, 2021.
  - The page I read does not say it was superseded. I did not check later amendments or a newer Master Direction. **UNVERIFIED: currency after 2019.** The judge noted a 2026 RBI change for unauthorised-transaction liability from 1 Jan 2027 (judge UNVERIFIED). That covers unauthorised transactions, not failed ones, but check.
- Complaint route: the RBI Ombudsman complaint is maintainable only after the bank has been complained to and has not replied within 30 days (or replied unsatisfactorily). Filed within 1 year + 30 days of the bank representation, on https://cms.rbi.org.in/. SEARCH-ONLY (RBI FAQ pages surfaced, not opened: https://www.rbi.org.in/scripts/FAQView.aspx?Id=153).
- What the explainers disagree on: some say compensation is automatic, some say you must claim it. The circular text says suo moto. In practice the gap between rule and behaviour is exactly the product. I have **no sourced figure** for how often banks miss TAT or how often people are owed compensation. UNVERIFIED. Do not invent one.
- Day counting: secondary sources say "T" is the transaction date and days are calendar days (SEARCH-ONLY, tech/finance blogs). Confirm against the circular's definition before coding.

### (3) Who is affected
Every UPI/ATM/card user who has had "debited, not credited". I have no sourced count of stuck failed transactions. The honest framing is "universal exposure, small per-case amount". The measurable harm is days waiting and an unknown entitlement.

### (4) Incumbents searched and the remaining gap
Searched: Google (UPI failed compensation calculator / complaint letter generator), NPCI UPI Help, RBI/NPCI dispute pages.
- NPCI **UPI Help**: AI assistant inside UPI apps, launched at Global Fintech Fest Oct 2025 as a pilot. Lets you check status, raise a dispute and track it via the UDIR framework. SEARCH-ONLY (https://www.angelone.in/news/personal-finance/npci-launches-ai-powered-upi-help-to-assist-users-with-digital-payments, https://paytm.com/blog/news/npci-upi-help-ai-assistant-pilot). Also NPCI's UPI dispute redressal page SEARCH-ONLY (https://www.npci.org.in/what-we-do/upi/dispute-redressal-mechanism).
- Every UPI app and bank has its own dispute flow, plus many explainer blogs (Paytm, PhonePe business blog, Sahi, lawbhoomi). SEARCH-ONLY.
- I found no standalone calculator or complaint-letter tool for the Rs 100/day compensation. SEARCH-ONLY (absence of evidence; I did not search app stores, GitHub or Product Hunt thoroughly).
- **Gap that remains:** the existing flows raise a dispute, they do not tell the user the legal reversal deadline, the compensation now owed, or when to escalate to the Ombudsman, and they do not work across payment types (ATM, card, IMPS, AEPS) in one place. This gap is thin. NPCI UPI Help could add "compensation owed" in a release. That caps Innovation.

### (5) MVP scope and demo
In (2 days):
1. Form: payment type (6 to 8 scenarios from the Annex), debit date, amount, reversed? (yes on date / no).
2. Rules engine (Lambda, rules in versioned JSON, each row citing the circular's Annex scenario): deadline = T+1 or T+5, days late today, compensation = days x Rs 100, who pays whom, UI shows "rules verified on <date>".
3. Complaint letter (HTML/PDF via reportlab or browser print) to the bank's nodal/principal nodal officer, citing the circular number and scenario, stating the debit date, deadline and compensation claimed. Bank and ID fields left for the user to fill. No account number stored.
4. Clock: "I complained on <date>" starts a 30-day timer. EventBridge Scheduler one-time schedule at day 30, SES email reminder to a verified address, with the Ombudsman letter and the CMS portal link.
5. Hindi toggle with hand-written strings, Polly Hindi readout of the result.
6. Hidden "advance clock" demo switch.

Out: reading bank SMS or screenshots (OCR), automatic payment-status lookup, filing anything, SMS, user login, UPI unauthorised-fraud cases (different rules, see 1930 idea), consumer-court route.

3-minute demo: (0:00-0:25) Raju, a kirana owner, Rs 2,400 paid at a mandi, debited, not received, 6 days ago, bank says "wait". (0:25-1:10) Enter 4 facts. Screen: "RBI deadline was 5 days. You are 1 day late. Bank owes you Rs 100 and rising." (1:10-1:50) Complaint generated in one tap, Hindi voice reads the card. (1:50-2:30) Press "advance 30 days": Ombudsman letter plus CMS link appears, email arrives. (2:30-3:00) Impact line: "A right that was already law, made usable in one minute."

### (6) AWS architecture (Free-Plan-safe core)
- Amplify Hosting or S3+CloudFront: static front end.
- API Gateway (HTTP API) + one Lambda (Python): rules engine and letter rendering. JSON rules kept in the repo.
- DynamoDB: case id, payment type, dates, complaint date, TTL 30 days (privacy). No account numbers, no Aadhaar.
- EventBridge Scheduler (one-time) + SES: day-30 reminder. Fallback: in-app clock and a downloadable .ics file if SES/sandbox misbehaves.
- Polly (hi-IN): readout. Fallback: text only, say so.
- Optional, behind a flag: Bedrock to rephrase explanation. Core never calls it.
- CloudWatch Logs, AWS Budgets alert.

### (7) Riskiest assumption, fallback, kill-criteria
- Riskiest: that the 2019 circular is still the live rule and day-counting is as assumed. Fallback: show the rules table read-only with a link to the circular and drop any scenario you cannot confirm.
- Second: that judges see Rs 100/day as too small to matter. Fallback: lead with the broader story (a right nobody knows, a clock the bank must beat), not the rupees.
- Kill if: RBI has replaced or amended the circular (day-1 check on rbi.org.in), or the team cannot confirm T/calendar-day definition in an hour, or NPCI UPI Help is shown by a 10-minute check to already display compensation owed.

### (8) Why innovative and Indian-specific
It is a user-side enforcement tool for a regulator's rule that applies across UPI, ATM, IMPS, AEPS, a rights engine with a clock and the next escalation step. Indian-specific: UPI, AEPS, NACH, RBI-IOS 2021. Not very fresh in category (rights letter generators exist for other topics), so Innovation is mid.

### (9) Self-score
| Criterion | Score | Why |
|---|---|---|
| Bharat Impact /30 | 18 | Universal exposure and a real legal entitlement, but small per-case sum, no sourced scale, most failures auto-reverse so the stuck minority is unquantified |
| Working AWS Build /25 | 21 | Cleanest possible: rules JSON, Lambda, DynamoDB, EventBridge, SES, Polly. No OCR |
| Innovation /25 | 14 | NPCI UPI Help can absorb the gap; no found calculator but the category is not new |
| Demo & Story /20 | 14 | Clear, relatable, ticking clock, but low emotional weight |
| **Total** | **67** | Below Virasat Saathi (78) |

### (10) Venture view (narrowed to the hackathon criteria)
- **Existing landscape:** see section 4. UPI Help (pilot), app and bank dispute screens, explainer blogs. Our specific gap: deadline, owed amount, escalation timing, and cross-instrument coverage.
- **Reach and use:** B2C web app opened from a WhatsApp link or a CSC/bank-friend's phone; Hindi plus English; works as a lightweight static page on 2G (no images, under ~200 KB). Shopkeepers and gig workers who get stuck payments are the realistic users. Distribution is word of mouth and shared links, not an app install.
- **Impact measurement (demo number):** (a) "days late" and "Rs owed" shown per case; (b) time to produce a correct complaint, target under 60 seconds against a baseline you time yourself by doing it manually; (c) share of test users, among 10 friends/shopkeepers asked beforehand, who already knew about the Rs 100/day rule (a before/after awareness figure, collect it).
- **Why now:** NPCI UPI Help pilot (Oct 2025, SEARCH-ONLY) shows the dispute channel is being reworked; UPI volume makes failures common; RBI Ombudsman online CMS portal is live (SEARCH-ONLY).
- **Copy-resistance:** weak. A bigger team (NPCI, PhonePe) could add this in a release. Our edge is only being cross-instrument, neutral and in Hindi. Say this honestly in Q&A.

---

## IDEA 2: Sarkari Ghadi ("every certificate has a legal deadline nobody tells you")

### (1) Pitch
Pick your state service (income certificate, caste certificate, senior citizen certificate...). The app shows the legal deadline under your state's Right to Services law, starts a clock from your application date, flags when the officer is overdue, and drafts the first-appeal letter to the right authority.

### (2) Problem and verified evidence
- Maharashtra Right to Public Services Act, 2015: notified services carry fixed time limits. From the district page: Income Certificate 15 days, Caste Certificate 21, Non-Creamy Layer 21, Senior Citizen Certificate 7, Temporary Residence Certificate 7, Attestation of Affidavit 1. OPENED(https://ahmednagar.nic.in/en/right-to-service-act). First and second appeal for delay or unjustified rejection, third appeal to the State Commission within 60 days of the second-appeal decision (s.18(1), per that page). "The erring officer is liable for a penalty up to Rs 5000/- per case" (same page). That is a penalty on the officer, **not compensation to the citizen**.
- The state portal Aaple Sarkar (Marathi default, English) offers application tracking by Application ID, online first/second/third appeals, an Android and an iOS app, and links a Dashboard and a 2023-24 Annual Report. OPENED(https://aaplesarkar.mahaonline.gov.in). I did not read the dashboard or report.
- Enforcement weakness: ThePrint reports the Act provides for notifying services but no complaint mechanism against non-complying officers, and quotes notified counts of 770 and later 1,027 services. SEARCH-ONLY(https://theprint.in/india/governance/how-maharashtra-trying-to-popularise-right-to-services-act-brainchild-of-cm-fadnavis/2626859). The two counts conflict and neither is official.
- CAG Report No. 1 of 2023 on delivery of public services in Maharashtra (2015-16 to 2020-21): a search snippet says 57 percent of services were notified after the prescribed time limit. SEARCH-ONLY, I could not open the report (cag.gov.in link in search results). The audit period is old.
- Other states, for the "state variation" claim: UP, Bihar, Odisha reportedly Rs 250/day capped at Rs 5,000; Delhi Rs 10/day capped at Rs 200; first-appeal windows usually 30 days. SEARCH-ONLY, secondary and older (accountabilityindia.in policy brief, ipleaders). Do not ship these numbers.
- I have **no sourced figure** for how many applications miss their deadline or how many citizens know the deadlines. UNVERIFIED.

### (3) Who is affected
Anyone applying for a state certificate or service: students needing caste/NCL/income certificates for scholarships and admissions (which links to the scholarship story), senior citizens, farmers. Numbers of applications per year: UNVERIFIED; the Aaple Sarkar annual report likely has them but I did not read it.

### (4) Incumbents and gap
- State portals (Aaple Sarkar OPENED; others not checked): status tracking, online appeals. This is a strong incumbent **in Maharashtra**, which weakens my claimed gap.
- Central/state grievance portals (CPGRAMS, state CM helplines): general complaints, not deadline-aware. SEARCH-ONLY/knowledge.
- Remaining gap, unverified: I could not confirm whether Aaple Sarkar shows the statutory due date, flags overdue applications, or drafts an appeal text. A 20-minute check of the live portal on day 1 decides this. If it does, kill the idea.
- Cross-state view of "my right to time" does not exist as far as I found (SEARCH-ONLY, Google only).

### (5) MVP scope and demo
In: Maharashtra only, 6 to 10 services transcribed by hand from the official notified list with the source link and a "verified on" date; application-date input; clock; overdue flag; first-appeal draft (Marathi/Hindi/English hand-written templates) naming the designated officer and first appellate authority as per the notified list; Polly Hindi readout (Marathi voice not available, say so); a second-state stub only if one extra state's list can be verified in an hour.
Out: any scraping of Aaple Sarkar, status lookup by application ID, filing appeals, other states beyond a verified stub, penalties promised to the citizen.

Demo: Sneha needs an NCL certificate for a scholarship, applied 25 days ago. App: "Legal limit 21 days. Overdue by 4. First appeal goes to the appellate authority; officer is liable to a penalty of up to Rs 5,000." One tap: appeal letter in Marathi. Advance-clock switch shows the second-appeal and third-appeal windows. Close with the scholarship link: "No certificate, no scholarship."

### (6) AWS architecture
Same shape as Idea 1: Amplify/S3+CloudFront, API Gateway + Lambda, DynamoDB (TTL), EventBridge Scheduler + SES, Polly Hindi. Service list stored as versioned JSON in S3/repo with source URLs. No Bedrock/Textract needed.

### (7) Riskiest assumption, fallback, kill-criteria
- Riskiest: the notified timelines and designated authorities differ by service, taluka and notification date, and the lists are revised often (Food department revised in 2024 and 2025, SEARCH-ONLY). A wrong deadline is a credibility hit. Fallback: ship 5 services you have personally cross-checked with the Aaple Sarkar service page.
- Kill if: (a) Aaple Sarkar already shows due dates and overdue flags; (b) you cannot verify 5 services' time limit and first appellate authority from official pages in 2 hours; (c) the penalty-on-officer-only point makes users feel nothing is gained and you cannot show any other value.

### (8) Innovative and Indian-specific
Right to Services laws exist in many states but are rarely used. The "deadline clock plus ready appeal" frame is fresh for citizens. Indian-specific by construction (state RTS acts, tahsildar/SDO hierarchy).

### (9) Self-score
| Criterion | Score | Why |
|---|---|---|
| Bharat Impact /30 | 19 | Real everyday friction (certificates gate scholarships), but no sourced scale and no compensation to the citizen |
| Working AWS Build /25 | 15 | Easy infra, but the real work is verifying state data, and the portal may already do half of it |
| Innovation /25 | 15 | Fresh framing, but the incumbent portal reduces it |
| Demo & Story /20 | 13 | Clock is nice, penalty is on an officer so the "win" is abstract |
| **Total** | **62** | Conditional on the 20-minute incumbent check |

### (10) Venture view (narrowed)
- **Existing landscape:** state RTS portals (Aaple Sarkar OPENED: tracking, online appeals, apps), grievance portals, CSCs and agents. Our gap: statutory clock and overdue flag across services, drafted appeal.
- **Reach and use:** student or parent with a phone; also a CSC operator or college admin office who handles many certificate applications (a college "scholarship cell" is a realistic user). Marathi/Hindi/English; light static page.
- **Impact measurement:** "days overdue" per case, appeals drafted, time to draft an appeal (under 1 minute vs your own manual time). Before the demo, ask 10 students if they knew the legal limit for an NCL certificate; show that before/after.
- **Why now:** Maharashtra has been adding notified services (Labour department 93 or 94 services, Sept 2025, SEARCH-ONLY https://www.freepressjournal.in/mumbai/maharashtra-notifies-94-labour-department-services-under-right-to-public-services-act-2015); the Commission and portal now support online appeals (OPENED).
- **Copy-resistance:** weak to moderate. The state IT department could add it; our edge is cross-service, cross-state, citizen-first drafting. Weak against Maharashtra's own portal, so choose a story around the scholarship-certificate link.

---

## Considered and dropped: BNSS "FIR rights clock"
Idea: clock for registration, free copy, preliminary enquiry limit, escalation to the Superintendent of Police. I saw (SEARCH-ONLY, indiankanoon and a BPRD handbook in the results, not opened) that s.173(2) gives a free copy of the FIR "forthwith" to the informant, and e-FIRs need informant signature within 3 days; a Madras HC ruling is cited for a 14-day cap on a preliminary enquiry. I could **not** confirm the "send to SP" provision from the statute text, and the 14-day source is a court reading, not the Act. The legal-accuracy risk is the same as the judge's reason for killing Hadsa Saathi. Dropped as not verifiable in the time left.

---

## Recommendation
1. **Honest answer: do not replace Virasat Saathi (78) with either of these.** Virasat has a single primary source I can say the judge verified paragraph by paragraph, no thin incumbent, and a stronger emotional story.
2. **Best of mine: Paisa Atka (67).** It is the best fit if the team wants a universally relatable story, or wants a second playbook inside the Virasat rights-engine (same clock, letter and escalation pattern; roughly a JSON file and a screen). If shown for 20 seconds after Virasat, it proves the engine is generic.
3. **Sarkari Ghadi (62)** only if the day-1 incumbent check shows Aaple Sarkar has no due-date or overdue logic, and only as a scholarship-linked story.

First 2 hours for Paisa Atka: (a) check rbi.org.in for any newer Master Direction on failed transactions; (b) confirm the T and calendar-day definition; (c) test Polly hi-IN in your account's region; (d) 10-minute look at UPI Help inside a real UPI app to see if it already shows compensation owed.
