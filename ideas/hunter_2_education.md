# Hunter 2: Education, campus life and scholarships

Written 28 Nov 2026 (submission deadline 30 Nov, so "2 days" is real).
Evidence labels: **[OPENED]** = I fetched and read the page. **[SEARCH-ONLY]** = appeared in search results but I did not open it. **[UNVERIFIED]** = could not confirm.

## Ranking at a glance

| # | Idea | Bharat Impact | AWS build | Innovation | Demo | Overall risk |
|---|------|---|---|---|---|---|
| 1 | Scholarship Doctor: pre-submission document check and rejection decoder | High | High | Medium-High | High | Medium (OCR quality) |
| 2 | Bol-Hazri: voice-note-to-records for government school teachers | High | Medium-High | Medium | High | Medium (value is a hypothesis) |
| 3 | Offer Check: fake internship/placement offer shield with a campus scam registry | Medium | High | Medium | Very high | Low-Medium (cold start) |
| 4 | RTE Saathi: voice-first RTE 25% admission guide | High (equity) | Medium | Low-Medium | Medium | Medium (state rules, off-season) |

Rejected on the way: generic study chatbots, JoSAA/NEET counselling predictors (crowded), student mental-health chatbot (safety and liability too high for a 2-day build), children's oral-reading assessment (Google Read Along exists; kids' ASR risk), SMS-first rural learning (India SMS needs DLT registration, see AWS notes).

---

## AWS service facts I verified (affects every idea)

- **Transcribe** [OPENED https://docs.aws.amazon.com/transcribe/latest/dg/supported-languages.html]: hi-IN supports batch and streaming. bn-IN, gu-IN, kn-IN, ml-IN, mr-IN, pa-IN, ta-IN, te-IN, or-IN support batch and streaming (streaming not available only in a few regions such as Tokyo, Cape Town; Mumbai is not on the excluded list). en-IN supported. Accuracy on rural accents and noisy classrooms is not documented; test it early.
- **Textract** [OPENED https://docs.aws.amazon.com/textract/latest/dg/supported-languages.html]: Hindi is supported only for printed-text detection (DetectDocumentText, Tables, Layout). Queries, AnalyzeID and Expense are English-only; handwriting is not listed for Hindi. AnalyzeID is built for US IDs, so do not rely on it for Aadhaar. Plan: DetectDocumentText for Aadhaar/passbook/certificates, then regex plus a Bedrock multimodal model to structure the fields.
- **Bedrock** [SEARCH-ONLY]: AWS pages say it is not in the Always Free tier but can be paid from the new-account credits (up to $200). I could not confirm per-model pricing or ap-south-1 model availability; check model access on day 0. Every idea below has a no-Bedrock fallback.
- **SNS SMS to India** [SEARCH-ONLY, AWS docs]: TRAI DLT requires a registered Principal Entity ID, sender ID and template ID. A student team cannot finish that in 2 days. Use SES email, in-app notifications or shareable WhatsApp text instead of SMS.
- Polly Hindi voice and Translate coverage of the 10+ Indian languages: I believe both exist but did not verify in this session. [UNVERIFIED]. Check before promising them in the demo.

---

## IDEA 1 (top pick): Scholarship Doctor

### (1) Pitch
Photograph your Aadhaar, bank passbook and income/caste certificate; before you press Submit on the scholarship portal, Scholarship Doctor tells you in your own language which cross-document mismatches will get you rejected and exactly what to fix. If you were already rejected or are stuck, paste or upload the portal message and get a plain-language cause, a fix plan and a ready-to-print letter to your college nodal officer.

### (2) The problem and evidence
Millions of eligible students do not receive scholarships, and a large share of the failures are paperwork failures: name, DOB, bank seeding and certificate errors, found only after the window closes.
- Beneficiaries of nine SC/ST/OBC schemes fell by about 89 lakh between 2020-21 and 2024-25 (Post-Matric OBC: ~55 lakh to ~13 lakh). Cited causes: mandatory Aadhaar from 2019-20 (CAG), portal glitches, delays. Careers360, 25 Aug 2025, citing a Rajya Sabha reply. [OPENED https://news.careers360.com/89-lakh-drop-sc-st-obc-scholarship-students-aadhaar-card-link-pre-post-matric-pms-yasasvi-shreshta-nsp-ssp-portal-delays-nep] Caveat: the article does not say how much of the drop is due to rejected applications versus other causes.
- SC Post-Matric: 36.07 lakh beneficiaries in 2025-26 against a 76.55 lakh target (under 50%), parliamentary committee report, 11 Mar 2026. Application windows run June-Dec and state verification adds ~2 months, so money arrives Feb-Mar. [OPENED https://theprint.in/india/education/sc-scholarship-scheme-achieved-just-half-its-target-this-year-fellowship-cap-unchanged-since-2005/2875998]
- Prayagraj, 5 Nov 2026: 4,798 UP OBC scholarship forms rejected. Reasons listed: expired or wrong income/caste certificates (missing issue date, mismatched family names), Aadhaar not seeded for ABPS because bank/Aadhaar names do not match, fee receipt mismatch, stale OTR bank details. Corrections work best within 2-3 days. [OPENED https://www.careerindia.com/news/up-obc-scholarship-2026-fix-rejected-forms-prayagraj-011-68195.html] (Careers360/CareerIndia is a news site; underlying official notice not seen.)
- Delhi, 22 Oct 2026: payment rejections on PFMS with the error "Beneficiary Type does not exist in PFMS or does not belongs to the provided Scheme"; causes include Aadhaar seeding lapses and stale NPCI mapper bank mappings. No count given. [OPENED https://www.careerindia.com/news/nsp-payment-rejection-2026-fix-pfms-beneficiary-type-errors-delhi-students-011-67487.html]
- A third-party explainer lists the common NSP rejection reasons (income certificate missing/expired/mismatched, name/DOB/category mismatch vs Aadhaar and marksheets, NPCI seeding failure, unreadable scans, missing caste/domicile/bonafide certificate) and says there is no appeal button once marked Rejected/Fake; Defective applications can be fixed only while the verification window is open. [OPENED https://righttoinformation.wiki/_export/xhtml/nsp-scholarship-rejected-appeal-nodal-officer-india] Third-party, not an official source.
- Activist quote: "The verification of documents is also a daunting process for students" and applications "should not just be online". Beena Pallical, NCDH, Careers360, 17 Oct 2026. [OPENED https://news.careers360.com/thousands-higher-ed-scholarship-slots-vacant-sc-st-obc-pm-yasasvi-usp-ishan-uday-dst-inspire-aicte-ugc-pg-nsp-portal-govt-data] Same article: PG scholarship NSPGS had 54,111 verified applications and zero fresh disbursals in 2025-26 (a funding/disbursal problem, not a student-side error; do not oversell).
- Students asking exactly this on Careers360 Q&A: "father's name is Sanjeev Kumar in Aadhaar but Sanjeev Maheshwari in my documents, will my UP scholarship be rejected?" and "marksheet says Md Shahid, Aadhaar says Mohammad Shahid". [SEARCH-ONLY, snippets]
- I could not find a national count of rejected/defective applications, or Reddit/X threads, or Buddy4Study/NSP app-store reviews. [UNVERIFIED]

### (3) Who is affected
First-generation college and school students applying through NSP or state portals (UP, Bihar, Maharashtra etc.), and the college clerks and NGO/CSC operators who help them. Scale: crores of applications across central and state schemes per year (exact NSP total not found [UNVERIFIED]); the 89 lakh drop figure is the best documented proxy. Say "tens of lakhs of students per year hit a mismatch or a seeding problem" only if you can source it; safer to quote the cited numbers.

### (4) What exists and why it falls short
- Buddy4Study, Vidyasaarathi, NSP's own search: find scholarships and list required documents. They do not check *your* documents against each other.
- Official portals: do Aadhaar demographic authentication at submission (UP "Aadhaar demographic verification failed") and show a rejection reason inside the login after the fact. No pre-flight cross-document check that I could find. [UNVERIFIED: I did not test the portals]
- Blog guides (Buddy4Study, CollegeSimplified): static English checklists.
- ChatGPT: can read a photo but does not know scheme rules and the family-name/DOB/bank logic, and a poor student will not prompt it correctly.

### (5) Solution and 3-minute demo
Flow: choose language and scheme (3 supported) -> upload 3-4 photos -> app shows extracted fields (editable) -> traffic-light report: "Father's name differs between income certificate and Aadhaar (Kumar vs Maheshwari): get a corrected certificate from tehsil/e-District or an affidavit; do this before the correction window closes on <date>", "Bank IFSC valid, but ask your branch for NPCI Aadhaar seeding (ABPS)", "Income certificate issued 14 months ago: likely expired", -> read-aloud in Hindi/regional language -> downloadable letter to the Institute Nodal Officer.
Second mode, "Why is my scholarship stuck?": paste the portal status/error text (e.g. the PFMS "Beneficiary Type does not exist" message) and get the cause, who owns the fix (student/bank/institute/state) and the exact script to say at the bank or college.
Demo story: Riya in Prayagraj, OBC, rejected last year for a name mismatch; she scans her papers with Scholarship Doctor on a phone, finds the mismatch in 20 seconds, fixes it a week before the window closes. Use synthetic documents on stage.

### (6) AWS architecture, data, legal
- S3 (presigned upload, lifecycle delete after 1 hour, SSE) -> API Gateway + Lambda (Python).
- Textract DetectDocumentText for printed Hindi/English text; Bedrock (Claude Haiku or Nova, multimodal) to turn OCR text/image into structured JSON fields. LLM only extracts; a deterministic rules engine does the verdict (fuzzy name match with Md/Mohd/Mohammad and initial normalisation, DOB equality, IFSC regex, certificate age, required-document set). This avoids hallucinated verdicts and is explainable to judges.
- DynamoDB: scheme rules table (docs required, validity rules, windows) and anonymous aggregate counters ("name mismatch is the top issue this week").
- Translate (+ Polly if Hindi voice confirmed) for output. Amplify Hosting or S3+CloudFront for the frontend. CloudWatch for logs. Cognito optional (skip for the prototype).
- Data: scheme rules hand-curated from public scholarship guidelines on scholarships.gov.in and state portals (public pages, no scraping of student data, no portal automation). Test documents are synthetic.
- Legal/privacy: Aadhaar numbers are sensitive (Aadhaar Act restrictions on storage). Mask to last 4 digits immediately after extraction, never persist images or numbers, show a DPDP Act 2023-style consent notice, delete on session end. Do not claim any government endorsement; do not call UIDAI/NPCI APIs. Income-certificate validity differs by state; say "typically 1 year, confirm for your state". [UNVERIFIED per state]

### (7) Feasibility (4 students, ~2 days)
Person A: frontend + upload + i18n. B: Textract/Bedrock extraction Lambda. C: rules engine + DynamoDB + scheme data for 3 schemes. D: deploy, Translate/Polly, "stuck" mode, demo video.
- Riskiest: OCR/field extraction from real phone photos of heterogeneous state certificates.
- Fallback: restrict to Aadhaar + bank passbook + one income-certificate template; show extracted fields as editable inputs; if Bedrock is unavailable, regex over Textract text plus manual entry; "stuck" mode works on pasted text with a rules lookup table (no OCR needed) and is still a good demo.

### (8) Innovation
Shifts the category from "find scholarships" to "don't get rejected": pre-submission cross-document consistency check with a rejection-reason decoder and an action letter. Deterministic rules plus LLM extraction, multilingual, audio. Anonymous aggregate of failure reasons is a by-product that could inform institutes.

### (9) Honest weaknesses
- Many failures are institute/state delays and funding gaps that no app can fix (the PG scholarship zero-disbursal case); do not imply otherwise.
- State-by-state rule variations make accuracy claims hard; we cover only a few schemes.
- Poorest students may lack smartphones; realistic users are college clerks, CSC operators, NGOs, or students helped by peers.
- Rejection statistics are indirect; I could not source a clean national rejection rate.
- Seasonal: windows are June-Dec, so Nov-Dec timing is actually a plus for the demo story.

---

## IDEA 2: Bol-Hazri (voice-note-to-records for government school teachers)

### (1) Pitch
A teacher speaks a 30-second Hindi/Marathi voice note ("Class 4, 28 present, 3 absent, 25 ate mid-day meal, 6 kg rice used") and gets a validated daily record, error warnings and auto-built monthly reports, so she types once instead of re-keying the same numbers into registers and several portals.

### (2) Problem and evidence
- Careers360, 4 Dec 2025: teachers juggle UDISE+, SATS (attendance), mid-day-meal portals, DIKSHA/NISHTHA, state portals, infrastructure forms, Bihar's Shiksha Saathi/e-Kalyan/Aadhaar attendance. Quotes: "The entries are due the same day, and if anything's missing, we get messages from the department." and "We didn't sign up to be data clerks." One teacher stays an extra hour after the 4 pm bell; a wrong-date attendance upload led to a week of explanations. Several teachers asked for pseudonyms for fear of punitive action. [OPENED https://news.careers360.com/school-teacher-data-entry-burden-udiseplus-midday-meal-diksha-attendance-nishtha-ullas-portal-apps-login-monitoring-education] The article gives no aggregate hours.
- Other reporting (ThePrint, Federal, Education For All, a 2018 MicroSave note citing government data of ~11 days/year on non-teaching work, "likely an underestimate") appeared in search. [SEARCH-ONLY] I found no national survey measuring daily data-entry hours. [UNVERIFIED]

### (3) Who is affected
Government and aided school teachers and headmasters. UDISE+ 2023-24 headline numbers (about 98 lakh teachers, 14.7 lakh schools) are from my memory and were not verified this session. [UNVERIFIED] Say "lakhs of government school teachers" in the pitch unless verified.

### (4) What exists and why it falls short
The official apps (SATS, state MDM apps, DIKSHA) are the burden itself: each demands its own entry, mostly English UI. Generic tools (ChatGPT voice, Google Keep) do not know the formats, validations or norms and produce nothing reusable. Private teacher apps (e.g. TeacherApp, named in the article) focus on training/content, not record-keeping. [UNVERIFIED feature comparison]

### (5) Solution and demo
Teacher opens a mobile web page (works on low bandwidth), taps record, speaks in Hindi (or types/photographs the paper register). System shows a clean table, flags impossible values ("30 meals served but 28 present", rice usage far from the per-child norm), saves it, and auto-builds the weekly summary and monthly MDM/attendance report as a PDF/CSV in the common layout. Headmaster gets an SES email digest of anomalies. Demo: a teacher in a Marathi-medium school speaks; 10 seconds later the register row, the month-to-date report and a warning appear. Then show the "time spent" comparison from a teacher interview (we must actually do one or two interviews on Day 0; fabricating numbers would hurt us).

### (6) AWS architecture, data, legal
Browser MediaRecorder -> S3 -> Transcribe batch (hi-IN/mr-IN/ta-IN etc., verified above) or streaming for hi-IN -> Lambda -> Bedrock (structured extraction to JSON, with a fixed schema and numeric validation in code) -> DynamoDB (school, class, date, counts) -> report Lambda (PDF/CSV) -> SES digest; EventBridge schedule for daily reminders and month-end report; Cognito for teacher/headmaster login; Amplify/CloudFront frontend; Textract for photographed printed registers (handwritten Hindi not supported; do not promise it).
Data: only aggregate counts, no student names, which sidesteps child-data issues. Legal: we cannot and should not log into government portals on a teacher's behalf (credential sharing, TOS, scraping risk). Output is copy-ready; any auto-fill browser extension is out of scope for the prototype. MDM norms (100 g/150 g grain per child, primary/upper primary) are from memory [UNVERIFIED]; configure per state.

### (7) Feasibility
Pieces are standard. Riskiest: Hindi/Marathi ASR on numbers and classroom-noise audio; and that the value proposition (time saved) is unmeasured. Fallback: type-or-tap numeric form with voice as optional input; pre-recorded clean demo audio for the video while showing live typing fallback on stage. Hindi has number-transcription support in Transcribe; other Indian languages show "no" for number formatting in the table, so post-process spoken numbers in code. [OPENED]

### (8) Innovation
Treats the teacher's voice as the single source of truth for all the paperwork; validation against norms catches errors before they become "a week of explanations"; auto-generated periodic reports. Multilingual voice in regional languages is the fresh bit versus form-based school ERPs.

### (9) Weaknesses
- Without portal integration the teacher may still re-key into official portals, which limits real time savings. Honest pitch: we remove the paper registers/monthly aggregation and catch errors, not the portal entry itself.
- Evidence is anecdotal and partly from teachers fearful of speaking out; judges may ask for numbers.
- Needs school-level adoption and headmaster buy-in; hard to show "measurable" impact in 2 days beyond a pilot with 1-2 teachers.
- State formats differ; we support a generic one.

---

## IDEA 3: Offer Check (fake internship / placement offer shield)

### (1) Pitch
Forward a suspicious internship or job offer (PDF, screenshot, WhatsApp text); get a risk report in 10 seconds with the exact red flags, a Hindi/regional explanation, and a campus-wide registry that warns the next student when the same UPI ID, phone number or domain shows up again.

### (2) Problem and evidence
- Pattern is consistent across reports: "registration/screening/training" fees (Rs 250 to Rs 10,000) for offers that do not exist. Example: Hyderabad second-year student paid Rs 1,300 for a typing internship from an Instagram page that vanished; scam offers circulated in college WhatsApp groups; Hyderabad cybercrime police said no fake-internship cases had been registered recently (under-reporting is a plausible reading, but that is my inference). [OPENED https://deccanchronicle.com/southern-states/telangana/fake-internship-scam-loots-college-students-1830107, 14 Oct 2024]
- CyberPeace (28 Oct 2024) lists red flags: hired without interview, fees or deposits, spoofed domains differing by one character, ID/bank details requested. The page gives no prevalence statistics and its reference links look like placeholders, so treat its case studies as illustrative. [OPENED https://cyberpeace.org/resources/blogs/internship-scams-exposing-financial-frauds-targeting-students]
- A Business Today report (27 May 2026) of a Rs 1,594 "internship fee" offer letter, a Bengaluru report on Rs 250-500 fees through fake WhatsApp portals, a PIB Fact Check on a fake "2-month" internship (Jul 2026), and AICTE's rule that its portal charges no fees. [SEARCH-ONLY; I did not open these]
- No national victim count or loss figure found. [UNVERIFIED]

### (3) Who is affected
Final-year and pre-final-year students in tier-2/3 colleges where placement support is thin; also placement cells that have no tool to vet offers. Scale unknown; do not invent a figure.

### (4) What exists
Internshala/LinkedIn "report this job" buttons (after the fact, platform-specific), cybercrime.gov.in (reporting, not prevention), ScamAdviser-type domain checkers (domain only, English), awareness blogs. Nothing found that analyses the offer document + payment handle + a shared college-level registry. [UNVERIFIED breadth of search]

### (5) Solution and demo
Upload/paste the offer. Pipeline extracts company, sender email/domain, any payment ask, UPI ID/QR, links; runs checks; returns a score with evidence ("asks Rs 1,594 to confirm enrolment", "company email is a free Gmail address", "domain registered 9 days ago", "PDF created yesterday with a consumer design tool", "this UPI ID reported by 7 students in 3 colleges"). Buttons: "Report" (adds to registry), "Tell my placement cell" (SES email). Demo: show the Rs 1,594 style letter flagged in seconds, then a second student's upload auto-matching the same UPI ID from the registry. Very strong live demo because judges are students-adjacent and can test it with their own examples.

### (6) AWS architecture, data, legal
S3 + API Gateway + Lambda; Textract for text in PDFs/images; QR decode in Lambda (open-source lib); RDAP/WHOIS domain-age lookup (public protocol, free); Bedrock for language cues and the plain-language explanation; deterministic signals scored in code; DynamoDB registry of salted hashes of phone/UPI/domain with counts and college tags; SES email alerts to placement cells; Translate for regional languages; Amplify frontend. Seed the registry from public advisories (AICTE, PIB Fact Check, news) and manual entries.
Legal: do not publicly accuse named companies (defamation risk): show "reported N times" and "indicators", never "this company is a fraud". Store hashes, not personal chat content. Avoid scraping LinkedIn/Internshala (TOS). MCA/company-registry lookups are CAPTCHA-protected; do not scrape.

### (7) Feasibility
Easiest of the four. Riskiest: false positives/negatives and the cold-start registry. Fallback: rules-only scoring without Bedrock, and a pre-seeded registry for the demo (say clearly it is seeded).

### (8) Innovation
Moves from generic "scam awareness" to document-level forensic signals plus a crowdsourced, college-scoped registry, with placement-cell alerts. Fresh in combination, though individual pieces are known.

### (9) Weaknesses
- Scam checkers are a crowded category; differentiation depends on the registry and campus angle.
- Impact skews to students with smartphones and English literacy; less "Bharat" than ideas 1, 2 and 4.
- Without ground truth, accuracy claims are weak; we can honestly show only a small hand-labelled test set.
- Value depends on adoption by a college to build the registry.

---

## IDEA 4: RTE Saathi (voice-first RTE 25% admission guide for parents)

### (1) Pitch
A parent speaks in Hindi/Marathi about their child and income; RTE Saathi tells them if they qualify for a free private-school seat under the 25% quota, the exact documents to collect (and which mismatches cost seats), and countdowns for each deadline, including the confirmation step that many families miss.

### (2) Problem and evidence
- Mumbai RTI data via Citizen Matters: 2021-22, 6,481 reserved seats, 3,670 admitted (about 43% unfilled); in the latest cycle in the article 2,090 of 5,342 first-round selectees had not confirmed by the 10 May deadline. Reasons: missed SMS (wrong numbers, parents in villages), low awareness, glitchy all-online process, extra documents demanded by schools, single mothers needing divorce/death papers, documents required to be Maharashtra-issued, and a child rejected over an Aadhaar-vs-form address difference (2020). [OPENED https://citizenmatters.in/seats-reserved-under-right-to-education-rte-act-go-vacant/] The article's date is not clear to me; treat figures as Mumbai-specific and possibly older.
- News reports of 26,870 vacant Maharashtra RTE seats and 13,384 vacant seats in Gujarat after round one, and Chennai/Mysuru awareness gaps. [SEARCH-ONLY]
- No national fill-rate figure found. [UNVERIFIED]

### (3) Who is affected
Economically weaker and disadvantaged families seeking free private-school seats; households in slums and migrant families are most excluded. National denominator unverified.

### (4) What exists
State RTE portals (apply and see results; English/limited regional UI, no guidance), NGOs and activists' helplines, and YouTube/blog guides. No personalised, voice-first, multi-step guide with document-mismatch warnings that I found. [UNVERIFIED]

### (5) Solution and demo
Voice (Transcribe) or tap input -> eligibility rules for 2 states (e.g. Maharashtra, Karnataka; rules curated by us from government GRs) -> document checklist tailored to the case (single mother, migrant, disability) -> optional photo check of Aadhaar vs address proof for mismatches -> timeline with countdowns and a "confirm your admission" nudge by email/WhatsApp-shareable text for a family member or NGO volunteer. Demo: a mother speaks in Marathi; the app returns the checklist in Marathi with Polly audio.

### (6) AWS architecture, data, legal
Transcribe + Translate (+ Polly if verified) + Lambda + API Gateway + DynamoDB (rules by state, deadlines) + Textract (printed docs) + SES + EventBridge (deadline reminders) + Amplify. SMS is not feasible due to DLT (verified above); use SES/in-app/shareable text. Data: public government resolutions and portal notices; no school-seat availability feeds exist publicly as an API, so we cannot show live seats. [UNVERIFIED] Legal: eligibility is advisory only; disclaim. Rules change yearly; display "last verified" dates.

### (7) Feasibility
Straightforward but content-heavy. Riskiest: getting state rules right and current (income ceilings, distance rules, document lists differ and change). Fallback: ship Maharashtra only with a "last verified" banner and deterministic rules.

### (8) Innovation
Low-medium. Fresh element: voice-first in regional languages plus document-mismatch warnings plus deadline-confirmation nudges aimed at the specific failure points (missed confirmation, mismatched address).

### (9) Weaknesses
- Highly seasonal (applications roughly Feb-Apr; the date in this session is late Nov), so the live demo on Demo Day (17 Dec) will be off-season.
- State-specific rules are fragile and need expert review.
- Reaches families only via NGOs/schools/CSCs; direct adoption by the poorest parents is hard.
- Mostly rule-based, so Innovation score is likely the lowest of the four; strongest on equity and storytelling.

---

## Recommendation
Build Idea 1. It has the clearest, best-sourced Bharat story (rejections of the poorest students over paperwork), the most natural use of Textract/Bedrock/Translate/Polly/DynamoDB/S3/Lambda, a crisp demo, and a no-OCR fallback ("why is my scholarship stuck" decoder). Idea 3 is the safest backup if OCR quality on Indian certificates disappoints on Day 1; its components overlap heavily with Idea 1 (upload -> Textract -> rules -> report), so the team can switch in hours. Before building, spend an hour talking to one real scholarship applicant or college clerk and one government school teacher; that testimony is worth more in the demo than any statistic above.

## Sources I actually opened
- https://news.careers360.com/school-teacher-data-entry-burden-udiseplus-midday-meal-diksha-attendance-nishtha-ullas-portal-apps-login-monitoring-education
- https://www.careerindia.com/news/nsp-payment-rejection-2026-fix-pfms-beneficiary-type-errors-delhi-students-011-67487.html
- https://www.careerindia.com/news/up-obc-scholarship-2026-fix-rejected-forms-prayagraj-011-68195.html
- https://theprint.in/india/education/sc-scholarship-scheme-achieved-just-half-its-target-this-year-fellowship-cap-unchanged-since-2005/2875998
- https://citizenmatters.in/seats-reserved-under-right-to-education-rte-act-go-vacant/
- https://news.careers360.com/89-lakh-drop-sc-st-obc-scholarship-students-aadhaar-card-link-pre-post-matric-pms-yasasvi-shreshta-nsp-ssp-portal-delays-nep
- https://news.careers360.com/thousands-higher-ed-scholarship-slots-vacant-sc-st-obc-pm-yasasvi-usp-ishan-uday-dst-inspire-aicte-ugc-pg-nsp-portal-govt-data
- https://thesouthfirst.com/news/nos-rejects-60-percent-of-sc-st-applicants-in-2024-25-despite-216-percent-funding-boost-data (270 of ~440 applicants to one SC/ST scheme rejected outright in 2024-25; reasons not stated; not used as a main claim)
- https://righttoinformation.wiki/_export/xhtml/nsp-scholarship-rejected-appeal-nodal-officer-india (third-party)
- https://cyberpeace.org/resources/blogs/internship-scams-exposing-financial-frauds-targeting-students
- https://deccanchronicle.com/southern-states/telangana/fake-internship-scam-loots-college-students-1830107
- https://docs.aws.amazon.com/transcribe/latest/dg/supported-languages.html
- https://docs.aws.amazon.com/textract/latest/dg/supported-languages.html
