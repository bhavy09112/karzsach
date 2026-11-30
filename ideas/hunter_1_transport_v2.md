# Hunter 1 (Transport and mobility), round 2

Date: 29 Nov 2026 (deadline 30 Nov 23:59 IST, so this is a one-day build). Tags: OPENED(url) = I read the page. SEARCH-ONLY = search snippet/summary only. UNVERIFIED = could not trace. AWS-JUDGE = fact taken from the judge's file (judge opened the AWS docs; I did not re-open them).

I read the brief, all hunter files and the judgement. I killed or demoted these before writing:
- Hadsa Saathi and Challan Kavach (scam checker): the judge already rejected them.
- Air-passenger rights (DGCA CAR Section 3 Series M Part IV): search shows sources disagree on amounts, thresholds and revision number, and I found no primary DGCA text I could open. It fails the "small, versioned, cited rules" rule. SEARCH-ONLY.
- Annual FASTag pass calculator: a calculator, low innovation, not researched further.

Only 2 ideas pass my bar. Idea 1 is competitive with the judge's top picks but does NOT clearly beat Virasat Saathi (see score). Idea 2 is a weaker backup.

Process note: I tried to read the primary gazette text for the 2026 challan rules (egazette.gov.in/WriteReadData/2026/271968.pdf). WebFetch failed with a certificate error, and I did not work around it. So every challan-rule detail below comes from press and is SEARCH-ONLY or press-OPENED; the team must read the gazette text in hour 1.

---

## IDEA 1: Challan Ghadi (the 45-day e-challan clock + "I sold it / not my vehicle" shield)

### (1) Pitch
A vehicle owner's e-challan now has a legal clock: contest within 45 days or it is treated as accepted, then pay or get the vehicle blocked on Parivahan. Challan Ghadi turns one challan SMS (typed or pasted) into a dated plan: what to do, by when, a ready grievance or seller-intimation letter, and reminders before each deadline. Hero case: the person who sold a bike years ago and still gets its challans.

### (2) Problem and evidence
- New rules in 2026 attach hard consequences to unpaid challans. Onmanorama (25 Jan 2026) reports: challan to be paid within 45 days; pending challans blacklist the vehicle and block Parivahan services (transfer of ownership, address change, fitness, permits, hypothecation termination); five or more challans in a year means automatic licence disqualification; the registered owner is the target and must prove someone else was driving; owners who want to contest must now go to court themselves. OPENED(https://www.onmanorama.com/news/india/2026/01/25/stricter-vehicle-challan-rules.html). That article does not mention deemed acceptance or how notice is served.
- A Gujarat report (16 Jun 2026) gives finer timelines: 45 days to object, no objection means deemed accepted, 30 days to pay after that; if the grievance is rejected, pay in 30 days or deposit 50% to appeal in court; after rejection with no action, 15 days; then the vehicle is marked "Not to be transacted" on VAHAN (tax services unaffected). OPENED(https://www.newkerala.com/news/a/gujarat-e-challan-system-strengthened-fixed-timelines-dispute-319.htm). CONFLICT: this may be Gujarat's implementation, not the central text, and the article itself does not explain why 30 and 15 days differ. Press elsewhere calls the central amendment the "Central Motor Vehicles (Third Amendment) Rules 2026" (SEARCH-ONLY). Authoritative source = the Gazette notification (not read). A July 2026 draft CMV (Amendment) Rules 2026 also exists and I could not tell if it changes these timelines. SEARCH-ONLY.
- Supreme Court, S. Rajaseekaran v Union of India, order of 28 Sep 2026: random checks, impound vehicles whose e-challans are not honoured, freeze online services, bar RC renewal, address updates and fitness/PUC, blacklist on Parivahan and block ownership transfer; about Rs 49,194 crore recoverable and about Rs 26,175 crore recovered (so about Rs 23,019 crore outstanding by subtraction). The excerpt sets no deadlines. OPENED(https://www.livelaw.in/top-stories/impound-vehicles-with-unpaid-e-challans-freeze-online-services-supreme-court-orders-notes-over-23000-crore-traffic-fines-pending-552686). Business Today (29 Sep 2026) rounds it to Rs 45,000 crore imposed, about Rs 25,000 crore recovered, and says the electricity-bill idea was an oral suggestion only. OPENED(https://www.businesstoday.in/india/story/rs20000-crore-unpaid-e-challan-supreme-court-says-add-it-to-electricity-bill-to-recover-558576-2026-09-29). The totals differ by source and period; quote the order's own numbers with the attribution, not as a settled figure.
- The "sold vehicle" failure mode: Hyderabad man sold a motorcycle about 10 years ago via a middleman; challans reached his home 3 to 4 years later; Joint Transport Commissioner: "Transferring ownership after selling a vehicle is the responsibility of the old owner" and "Until the new owner's name is officially entered into the RC, the old owner is held accountable for traffic violations, road accidents, insurance claims and criminal misuse". OPENED(https://newsmeter.in/regional/telangana/explainer-how-incomplete-transfer-of-vehicle-ownership-can-land-previous-owners-in-legal-trouble-758973) (30 Nov 2025; one case plus official quotes, no count of affected people).
- Section 50 MV Act: transferor reports transfer within 14 days (Madras HC quoting the section, same State). SEARCH-ONLY. The 30-day buyer duty, "45 days inter-state" and Form 29/30 details come from a wiki/blog (righttoinformation.wiki, which itself says 14 days for both in one line and 30 days in another) and are UNVERIFIED. OPENED(https://righttoinformation.wiki/vehicle-rc-transfer-pending-rto-complaint-india) but not authoritative; the authoritative source is the MV Act 1988 s.50 and CMV Rules 1989 rule 55 on indiacode.gov.in (not opened).
- Why people miss challans: an official quoted in a trade report says if mobile numbers are not updated, violators do not receive challan details, so challans stay pending (SEARCH-ONLY). No national count of challans lost this way found. UNVERIFIED as a statistic.

### (3) Who is affected and how many
Every registered vehicle owner (the registered owner is the legal target), most acutely 2-wheeler owners, people who sold a vehicle informally, and anyone whose RC mobile number is outdated. Scale of the underlying problem: e-challans worth about Rs 49,194 crore issued, about Rs 23,019 crore outstanding (OPENED, LiveLaw above). 8,18,91,326 e-challans issued in 2024 per a government-data summary (SEARCH-ONLY, Amar Ujala). Maharashtra: 92 lakh issued, about half unpaid (SEARCH-ONLY, Free Press Journal headline). I have no verified count of people who sold and still receive challans; do not claim one.

### (4) Incumbents searched and the remaining gap
Searched: web search for challan apps and portals; I did NOT directly search Play Store, GitHub, Product Hunt or Crunchbase (tool limits), so "no incumbent" is not claimed.
- Parivahan e-challan portal and mParivahan: check by challan number or vehicle number (with chassis), pay, and in some states raise disputes. SEARCH-ONLY (91mobiles, Paytm blog, Cars24 snippets).
- Paytm: challan payment for a limited set of authorities (AP, Avadi, Chennai, Tambaram, Telangana, Haryana per its blog). SEARCH-ONLY.
- Acko, Digit, Cars24, Spinny, Bajaj Finserv, CreditMantri, Autocar India, ClearTax: check-and-pay pages; Acko's listing mentions "real-time challan alerts", thin on details. SEARCH-ONLY, promotional.
- Seller-side: insurer and used-car blogs (SBI General, Cars24) and Q&A sites explain Form 29/30; Parivahan has an online "Intimation of sale" service per the wiki above (UNVERIFIED path).
- Gap: all of them are "look up and pay". I found none that (a) tracks the 45-day contest window and later deadlines, (b) explains the blacklisting consequence in plain language, or (c) produces a dated seller-protection or grievance packet. Absence of evidence only.

### (5) MVP scope (one day) and 3-minute demo
In:
1. Intake wizard, English + hand-written Hindi: "I got a challan" / "I sold my vehicle" / "not my vehicle or wrong plate". Fields: challan issue date (from the SMS), amount, whether I was the driver, whether I sold the vehicle and when, how many challans this year.
2. Rules engine (Lambda, plain code, versioned JSON, each line citing source + "last verified" date + a banner "rules as reported; read Gazette; state may vary"): contest deadline (issue date + 45 days), payment window after deemed acceptance (+30), consequence list (blacklist, services blocked), 5-challans warning, and a state selector placeholder noting Gujarat timelines differ where reported.
3. Output kit as PDF generated client-side (jsPDF, avoids a Lambda layer): dated action plan, draft contest/grievance letter text, and for sellers a draft "intimation of sale" letter plus a checklist (keep delivery note, sale proof, Form 29/30 copies, notify insurer).
4. Reminders: EventBridge Scheduler one-time schedules at day 30, 40, 44 -> SES email (verify demo recipients first; SES sandbox).
5. Polly Hindi voice readout of the plan (cached MP3 in S3).
6. "Advance clock" demo switch.
Out: any lookup of a vehicle's challans from Parivahan/vahan (no scraping, no private APIs); payment; OCR; SMS (DLT); login; filing anything; legal advice beyond cited rules; Aadhaar or RC number storage (vehicle number optional, TTL 7 days).

Demo (3 min): 0:00 Ravi sold his Splendor in 2022 to a stranger, never filed anything; an SMS arrives: over-speeding Rs 1,000, issued 12 days ago. 0:25 He opens Challan Ghadi, picks "I sold it", types the date. 0:50 Screen: "33 days left to contest. After that it is treated as accepted. Unpaid, the vehicle is blocked on Parivahan, including ownership transfer, which is your exit." Hindi voice reads it. 1:20 Downloads the packet: seller-intimation letter + contest letter + proof checklist. 1:50 Clock switch to day 30, 40, 44: email reminders arrive. 2:20 Cite SC order of 28 Sep 2026 and the Rs 23,019 crore outstanding. 2:40 Architecture slide, live URL, "rules are JSON with sources, not an LLM guess".

### (6) AWS architecture (Free-Plan-safe core)
- Amplify Hosting or S3+CloudFront: static mobile-first site.
- API Gateway (HTTP API) + Lambda (Python or Node): rules engine; pure code.
- DynamoDB with TTL: case id, dates, email, schedule ids (on-demand).
- EventBridge Scheduler: one-time schedules per case (the visible cloud feature).
- SES: reminder emails (sandbox; verified recipients).
- Polly (hi-IN Kajal, per AWS-JUDGE confirmed voices): spoken plan; fallback = text-only if the Hindi voice does not work in the account region (AWS-JUDGE: new Free-Plan accounts may sit in ap-southeast-2).
- S3: cached MP3 with lifecycle delete. CloudWatch + AWS Budgets alert.
- Optional only: Bedrock to rephrase; Textract (Paid-Plan-only per AWS-JUDGE) NOT used. Core makes zero Textract/Transcribe/Translate/Bedrock calls. I did not re-verify AWS pages myself; re-check in console in hour 1.

### (7) Riskiest assumption, fallback, kill-criteria
- Riskiest: the rule details (45/30/15 days, deemed acceptance, blacklist trigger) are only press-verified and may differ by state. A wrong deadline shown to judges is the worst outcome.
- Mitigation: put only the clock-start-plus-45 rule as headline; label the +30 and +15 rules "as reported (Gujarat)"; show source and date on every line; make the deadlines config, not code.
- Fallback: ship seller-protection only (s.50 14-day clock + Form 29/30 checklist + letters), which needs only the Act and Rules.
- Kill: if in hour 1 the Gazette text cannot be read, or a primary source contradicts the 45-day rule, drop the contest-clock headline and fall back to the seller kit; if that rule text cannot be confirmed either, abandon and take Idea 2 or the judge's #1.

### (8) Why innovative and Indian-specific
It converts a brand-new, nation-wide enforcement change (2026 CMV amendment + SC order) into a user-side clock and paper trail, a pattern none of the check-and-pay apps have. The "I sold it years ago" persona is distinctly Indian (informal two-wheeler sales, middlemen, RC left in old name). Same "rules JSON + clock + kit" engine as Virasat Saathi, but with a transport story and a more urgent, current trigger.

### (9) Self-score
Bharat Impact 22/30: huge population and real harm; but I have no verified count of affected owners, rules are press-sourced, and typical users reach it only after a challan SMS. Working AWS Build 20/25: core entirely Free-Plan services, EventBridge clock is a real cloud feature; one-day build is tight and SES sandbox needs setup. Innovation 17/25: no clock/seller-kit incumbent found but I did not search app stores directly, and a check-and-pay app could add a reminder in a week. Demo 16/20: relatable, a ticking clock, and a printable packet. Total 75/100. Honestly about equal to Virasat Saathi (78): more current trigger, weaker source reliability (Virasat has one RBI primary document).

### (10) Venture view (narrowed)
- Existing solutions: see (4). Our specific gap: the deadline clock, the consequence explanation, and the seller packet; not checking or paying.
- Reach: B2C via a shareable link and a WhatsApp-forwardable page; mobile-first, one-page forms, under 300 KB, Hindi + English; helpers: CSC operators, used-bike dealers and RTO agents as assisted users. Low bandwidth works because the engine is a single API call.
- Impact measure: (i) steps and time: "challan SMS to ready dated packet in under 2 minutes vs unknown multi-site search" (measure by stopwatch in demo/video with 3 volunteers); (ii) a concrete number the user sees: "days left to contest" and "services blocked if missed"; (iii) report count of reminders scheduled in a test run. Do not claim money saved without real users.
- Why now: CMV rules 2026, the 28 Sep 2026 SC order, and the "Not to be transacted" marking (all reported above).
- Copy resistance: modest. A large app (Acko, Paytm) could add reminders quickly; our edge is the seller packet, Hindi voice, and sourced rules transparency. State plainly in Q&A that moat is weak; it is a rights-and-clock tool, not a data product.

---

## IDEA 2 (backup): Rail Rahat (patient and escort rail-concession kit)

### (1) Pitch
Cancer, dialysis, thalassemia, TB, heart and haemophilia patients (and one escort) can travel on Indian Railways at a concession, but families often do not know the eligibility, which hospital certificate is prescribed, or where to book. Rail Rahat answers "am I eligible, what paper, who signs, where do I book" and prints the pre-filled request.

### (2) Evidence
- Railway Board 2025 general rules annexure lists patient categories including TB, cancer, kidney, non-infectious leprosy, thalassemia major, heart and haemophilia (search summary of the annexure; I could not open the PDF: 404 on the URL I tried). SEARCH-ONLY.
- A December 2025 PIB release says one escort travelling with patients with certain illnesses is also eligible for the same element of concession. SEARCH-ONLY (PIB page returned 403 to me).
- Uptake signal: one Tata Memorial Hospital Varanasi report says about 36,526 patients approached the Medical Social Work department and about 11,985 received railway concession. SEARCH-ONLY, single centre, not national.
- Lok Sabha answer: cancer patients get concession on the prescribed certificate from the concerned hospital. SEARCH-ONLY.
- CONFLICT: class-wise percentages differ across sources (for cancer: 50% in 1A/2A and 75% elsewhere vs 100% in sleeper/AC3 and 75% in second/chair car vs 50% in 2A/1A). Authoritative source is the current Coaching Tariff No. 26 (not opened). Booking channel (counter only vs online) is also contested. A Railway Board order dated 30.04.2026 about Tata Memorial treatment exists; terms not seen.

### (3) Who and how many
Patients and escorts travelling for treatment, often rural, often low income. No verified national count of eligible or of non-users; the Varanasi figure is one hospital.

### (4) Incumbents
Hospital Medical Social Work departments (Tata Memorial, AIIMS) issue concession forms (SEARCH-ONLY); NGOs/crowdfunding sites (Milaap guide) and blogs (ixigo, erail, staffnews) list rules, some with percentages that conflict. I found no tool that takes a patient's situation and outputs a checklist plus pre-filled form. Did not search app stores directly.

### (5) MVP
Wizard (illness, travel class, patient age) -> eligibility from a small versioned JSON -> document checklist, which authority signs, pre-filled request (PDF) -> Hindi Polly readout -> optional EventBridge/SES reminder before the planned travel date. Out: percentages stated as fact (show them as "per source X, confirm at counter"), OCR, booking.

### (6) AWS
Same Free-Plan-safe stack as Idea 1 (S3/CloudFront, API Gateway, Lambda, DynamoDB TTL, EventBridge, SES, Polly). No Textract/Bedrock required.

### (7) Risk and kill-criteria
Riskiest: rule and percentage accuracy, plus the new online-booking status. Kill if the current Railway Board circular or tariff cannot be read in hour 1, or if online and counter rules cannot be stated confidently. Fallback: eligibility and documents checklist with no percentages.

### (8) Innovation
Medical-travel rights in plain language, with the hospital paperwork step made explicit; narrow but emotionally clear. Low-medium innovation: a better-organised FAQ.

### (9) Self-score
Bharat Impact 18/30 (strong human story, unverified scale). Build 17/25. Innovation 13/25 (checklist/rules pattern, content is the product). Demo 13/20. Total 61/100. Does not beat the judge's top three.

### (10) Venture view (narrowed)
- Existing solutions: hospital MSW desks, railway counters, blogs and NGO guides (see (4)); gap = a patient-specific, hospital-ready pre-filled request.
- Reach: via hospital social workers and NGO volunteers on a shared link; Hindi voice for low literacy; works on basic Android.
- Impact measure: documents-missing count at first counter visit before/after (needs a small pilot; otherwise only "steps shown" can be demoed).
- Why now: PIB Dec 2025 release on extending concessional online booking and escort concession (SEARCH-ONLY, unopened).
- Copy resistance: low.

---

## Recommendation
Build Idea 1 (Challan Ghadi) only if the team can read the Gazette rule text in the first hour; it is the most timely transport problem I found (SC order 28 Sep 2026, 2026 CMV amendment) and the core fits Free-Plan AWS services. Honest comparison: it roughly matches but does not clearly beat the judge's Virasat Saathi (78 vs my 75), because its legal sources are press-reported rather than a single primary document. If the Gazette check fails, use Virasat Saathi instead; Rail Rahat is not competitive.
