# Hunter 4: Health, civic infrastructure and everyday money

Lens: health, water, agriculture, civic infra, small-ticket money and fraud.
Date of research: 2026-11-28. Submission deadline is 2026-11-30, so "2 days" is real.

## How to read the evidence tags

- [OPENED] = I fetched and read the page in this session.
- [SEARCH-ONLY] = figure appeared in a search-result summary; I did not open the source. Treat as "needs a quick check before it goes in the brief".
- [UNVERIFIED] = from my own background knowledge or inference. Check before you quote it.

Pages I actually opened:
- Business Today, LocalCircles claims survey (2 Jan 2025): https://www.businesstoday.in/amp/personal-finance/insurance/story/insurance-claims-over-50-health-cover-claims-faced-rejection-or-partial-approval-says-survey-459394-2025-01-02
- Outlook Money, ombudsman complaints: https://www.outlookmoney.com/amp/story/personal-finance/why-95-per-cent-of-health-insurance-complaints-concern-claim-rejections
- IndiaSpend/iSignal, NPPA hospital markup analysis: https://www.isignal.in/hospitals-inflated-drug-prices-by-up-to-1737-govt-regulator-8-days-later-hes-transferred-92425
- Free Press Journal, 2025 cyber fraud numbers: https://www.freepressjournal.in/mumbai/over-24-lakh-cyber-complaints-22495-crore-fraud-reported-in-2025
- Telangana Today, golden hour: https://telanganatoday.com/golden-hour-rule-to-rescue-of-cyber-fraud-victims-in-hyderabad
- RBI limited-liability circular text: https://www.rbi.org.in/scripts/FS_Notification.aspx?Id=11040&Mode=0
- PMC paper on Jan Aushadhi vs brands: https://pmc.ncbi.nlm.nih.gov/articles/PMC5417146
- Medical Dialogues, Lok Sabha reply on Jan Aushadhi: https://medicaldialogues.in/news/industry/pharma/medicines-worth-rs-6975-crore-in-mrp-terms-sold-through-jaks-in-last-10-years-145749
- GoodReturns, PMFBY 72-hour rule (22 Mar 2026): https://www.goodreturns.in/news/pmfby-crop-loss-reporting-rules-hailstorm-alert-india-011-1497555.html
- Rural Voice, PMFBY rejections: https://eng.ruralvoice.in/fasal-bima-why-farmers-face-low-payouts-and-claim-rejections
- AWS docs: Transcribe languages, Polly voices, Textract overview.

Pages that failed: data.gov.in mandi resource (403), WTW IRDAI note (429), CEDA Agmarknet README (404), a PIB PDF (unreadable binary).

## Ranking summary

| Rank | Idea | One line |
|---|---|---|
| 1 | Bima Kavach | Photo of a health-insurance rejection or deduction letter in, plain-language reason plus rule check plus ready-to-send appeal out |
| 2 | 1930 in 60 Seconds | Fraud first-responder: payment screenshot plus a voice note in, golden-hour countdown, call script, bank letter and NCRP complaint text out |
| 3 | Dawa Dost | Photo of prescription or medicine strip in, Jan Aushadhi equivalent and honest price comparison out, with "ask your doctor" safety flags |
| 4 | Fasal 72 | PMFBY crop-loss first-responder: 72-hour clock, geotagged evidence bundle, voice report in local language, intimation text |

If the team wants the lowest-risk, most visual demo, swap #3 to #1. If the team wants the most defensible "this is not a toy" story, keep the order.

Cross-cutting AWS notes (apply to all four):
- Bedrock, Textract, Transcribe, Translate and Polly are pay-per-use. I did not verify which are in the always-free tier. Plan to spend the student credits (the brief says up to $200 or $30). Demo-scale cost should be a few dollars [UNVERIFIED estimate].
- Model and region availability for Bedrock (including Claude or Nova models in ap-south-1 Mumbai) is [UNVERIFIED]. Check in the console on day 0. Fall back to us-east-1 if needed (Textract Insights is only in us-east-1 and us-west-2 per the docs I opened; Textract Core is fine).
- Verified from AWS docs: Transcribe batch supports hi-IN, ta-IN, te-IN, mr-IN, bn-IN, gu-IN, kn-IN, ml-IN, pa-IN, or-IN and en-IN. Polly has only Hindi (hi-IN) and Indian English voices among Indian languages, so spoken replies in Tamil/Marathi etc. are not possible with Polly. Show text for those and use Polly only for Hindi/English.
- Textract docs I opened do not state Indic-script support. Treat Textract as English/Latin-script only [UNVERIFIED], and use a Bedrock vision model for handwriting and Indic text.
- Do NOT use SNS SMS for India in a 2-day build. Sender registration (DLT) is a known hurdle [UNVERIFIED but widely reported]. SES starts in sandbox (verified recipients only). Use download/share links and `tel:` / `mailto:` buttons instead.
- Privacy: all four ingest sensitive documents. Use S3 with a 24-hour lifecycle rule, no login, a random session ID, and say so on screen. DPDP Act 2023 applies in principle [UNVERIFIED details].

---

## Idea 1 (top pick): Bima Kavach — health-insurance claim rejection decoder and appeal drafter

### 1. One-line pitch
Upload the insurer's rejection or "partial settlement" letter; in under a minute get the reason in your own language, a check against a curated rule library (IRDAI master circular, ombudsman process), a ready-to-send grievance letter, and the right Insurance Ombudsman office and deadline.

### 2. The problem and evidence
- LocalCircles survey of 30,366 policyholders (reported by Business Today, 2 Jan 2025) [OPENED]: of those who claimed in the last three years, 25% got full approval, 6% got full approval only after back-and-forth, 33% were "partially approved with invalid reasons", 36% were "outright rejected with invalid reasons". The article itself says "over 50%... experienced either rejection or partial approval". Caveat: it is an online self-selected poll by an advocacy platform, and the respondents themselves judge reasons "invalid". The article gives no fieldwork dates.
- Discharge delays from the same survey [OPENED]: only 8% said discharge was instant; 21% waited 24–48 hours.
- Council for Insurance Ombudsmen 2023-24 [OPENED via Outlook Money]: "95 per cent of health insurance complaints dealt with claim rejections". Common reasons listed: undisclosed pre-existing conditions, the "reasonable and customary" clause, policy exclusions, missing documents. The article says disputes often stem from "misunderstood or overlooked policy terms". Total complaints 31,490 (up from 25,873) and Star Health ~10,196 repudiation complaints came from a search summary only [SEARCH-ONLY].
- IRDAI: 11% of health claims rejected in FY24, about Rs 26,000 crore [SEARCH-ONLY].
- Hospital-side overbilling feeds deductions: NPPA's 2018 analysis of four private hospitals found markups such as a three-way stop-cock bought at about Rs 5.77 and printed at Rs 106 MRP (up to 1,737%); drugs, devices and diagnostics were 56% of the bills [OPENED]. This is 2018 data on four unnamed hospitals, so use it as an illustration, not a prevalence claim.
- IRDAI master circular (29 May 2024): cashless decision within 1 hour, discharge authorisation within 3 hours [SEARCH-ONLY, multiple outlets agree]. Other rules I recall (waiting periods, moratorium, non-payable list, 15-day reimbursement) are [UNVERIFIED] until you read the circular itself.

### 3. Who is affected and how many
Anyone with retail or group health cover who has a claim denied or shaved, plus their families. The sample of the LocalCircles poll is in the tens of thousands (54,000+ responses across 323 districts in the latest wave per a search summary [SEARCH-ONLY]). I have not verified a national count of insured people; do not quote one without a source. Ombudsman filings (about 31k a year) are the tip of the iceberg and are a verified-ish lower bound for people who escalate.

### 4. What exists and why it falls short
- Insurer grievance cells, IRDAI's Bima Bharosa portal, and the Insurance Ombudsman exist [seen in multiple search results; one source pointed to bimabharosa.irdai.gov.in and another to a different URL, so verify].
- Content: many "what to do if your claim is rejected" blog guides (Policybazaar, Ditto, SBI General, etc.) appeared in search [SEARCH-ONLY, not opened]. They are generic checklists, English-first, and do not read your actual letter.
- Paid claim-recovery agents and lawyers exist [UNVERIFIED]; cost and trust are barriers.
- I did not find an AI tool that reads a user's rejection letter and cites rules. That is absence of evidence in a few searches, not proof.

### 5. Solution and 3-minute demo
Flow: photo or PDF of rejection letter (optionally the bill and discharge summary) -> extracted claim amount, amount paid, deductions, stated reason -> matched to a closed rule library -> verdict card (likely valid / worth contesting / unclear) with the exact clause or circular to cite -> editable appeal letter -> "who to send it to and by when" (insurer GRO, then ombudsman office for your state, with the deadline counted from the letter date).

Demo story: Savita, a teacher in Nashik, claims Rs 2.1 lakh for her father's surgery. Insurer pays Rs 1.25 lakh and writes "non-payable items and reasonable and customary charges". She photographs the letter. In 40 seconds: Marathi explanation ("Rs 61,000 was cut for consumables; Rs 24,000 for room rent proportion"), flags which deductions look contestable and why, a drafted letter citing policy clause numbers she pasted, and "Insurance Ombudsman, Mumbai office; file by <date>". Show a before/after: 3 hours of searching vs 1 minute. Use clearly labelled synthetic letters.

### 6. AWS architecture, data, legal risk
- S3 (uploads, 24h expiry) + CloudFront/Amplify hosting for the front end.
- API Gateway (HTTP API) + Lambda (Python) orchestration.
- Textract (AnalyzeDocument/DetectDocumentText) for printed English letters and bills; Bedrock vision model for messy photos and any Indic text.
- Bedrock (Claude or Nova) for structured extraction (JSON schema) and for drafting the letter, grounded only on a small rule library stored as JSON in S3/DynamoDB (about 20–30 rules, each with source URL). Do not let the model free-recall law.
- Amazon Translate for output in Hindi, Marathi, Tamil, etc. (language list for Translate not verified by me [UNVERIFIED], check console). Polly for Hindi audio readout.
- DynamoDB for session state and a deadline tracker; EventBridge Scheduler for "your ombudsman deadline is in 10 days" (shown in app, not SMS).
- Data: IRDAI circulars, Insurance Ombudsman Rules 2017 and CIO office list are public documents [UNVERIFIED that every item is freely reusable; they are government publications]. No scraping.
- Legal risk: this is information, not legal advice; add a clear disclaimer and a "verify with your insurer's grievance officer" line. Do not store documents. Do not promise outcomes.

### 7. Feasibility in about 2 days for 4 students
- Split: 1 person on the extraction + letter pipeline, 1 on the rule library (read the circular and ombudsman rules and write 20–30 sourced rules), 1 on front end, 1 on AWS wiring + sample data + demo video.
- Riskiest part: correctness of the rule library and hallucinated citations, followed by OCR variance across insurers' letter formats.
- Fallback: text-paste input instead of photo; rules library reduced to the 8 most common rejection reasons (pre-existing disease, waiting period, non-payable consumables, room-rent proportional deduction, reasonable and customary, missing documents, non-disclosure, policy exclusions) with only template appeals.

### 8. Why it is innovative
It turns the user's own letter into a grounded, cited action plan instead of a generic blog. The "closed rule library with citations, model only extracts and drafts" pattern is a credible, defensible use of Bedrock. Multi-language output makes it actually usable beyond English readers.

### 9. Honest weaknesses
- Real rejection letters are hard to obtain; the demo uses synthetic ones.
- We cannot measure that an appeal succeeds in 2 days. "Measurable" would be time saved and number of grounds identified, which are soft.
- Some rejections are legitimately valid; the tool must say so, which makes the demo less triumphant.
- The survey's "invalid reasons" is respondents' own judgement.
- Rule accuracy depends on students reading dense regulatory text correctly under time pressure.

---

## Idea 2: 1930 in 60 Seconds — golden-hour cyber-fraud first responder

### 1. One-line pitch
After a UPI or card fraud, the first hour decides whether money can be frozen: our web app turns a payment screenshot and a voice note in the victim's language into a countdown, a "read this to the 1930 operator" script, a bank dispute message citing RBI's rules, and a ready-to-paste NCRP complaint narrative.

### 2. The problem and evidence
- 2025: over 24 lakh complaints on the National Cyber Crime Reporting Portal, reported fraud amount Rs 22,495 crore; more than Rs 8,189 crore "saved" through the CFCFRMS system up to 31 Dec 2025; the article does not name the ministry and says nothing about UPI specifically [OPENED, Free Press Journal, 18 Feb 2026].
- "Golden hour": Hyderabad police describe about 1–3 hours; "Every minute matters in financial frauds" (DCP Cyber Crimes D Kavitha); if funds are still in the receiving account the bank puts a hold, if moved the case is escalated bank by bank [OPENED, Telangana Today]. The article gives no recovery numbers.
- A Times of India line that 1930 has a 70–80% success rate within two hours versus 15–20% later, and a Mumbai official saying instant payments make it "golden 15 minutes", came via search summaries only [SEARCH-ONLY]. The 70–80% figure is self-reported by operators.
- Rules a victim can invoke: RBI's 2017 circular on customer liability in unauthorised electronic banking transactions [OPENED]. Zero liability for third-party breach if reported "within three working days"; 4–7 working days: liability capped at Rs 5,000/10,000/25,000 depending on account type; after 7 days per bank policy; the bank must shadow-credit within 10 working days of notification. Important: a 2026 amendment replaces this framework for transactions on or after 1 Jan 2027 (per RBI index seen in a search summary [SEARCH-ONLY]); today's transactions are still under the 2017 text. Also note this applies to unauthorised transactions; many UPI scams are victim-authorised (the victim pays under deception), where this protection is weaker. The app must not promise a refund.

### 3. Who is affected and how many
Lakhs of people a year file complaints (24 lakh in 2025 per the above). Small-ticket victims (Rs 500–20,000: fake refund calls, OLX/marketplace QR scams, "collect request" tricks) are the long tail and the least likely to know the process. I do not have a verified split by ticket size.

### 4. What exists and why it falls short
- 1930 helpline and cybercrime.gov.in exist and are the correct channels [OPENED].
- Sanchar Saathi / Chakshu, bank apps' in-app warnings, Truecaller and various scam-checker apps exist [UNVERIFIED details, not opened].
- Gap: the existing channels start from a stressed victim who must recall UTR, time, beneficiary VPA and bank details, in English or Hindi, within minutes. I could not verify the portal's usability complaints; it is my inference that structured preparation helps.
- Many hackathon entries are "scam detectors". Ours is deliberately post-incident, which is less crowded, but pre-incident detection is included as a small bonus mode.

### 5. Solution and 3-minute demo
Flow: tap "I was cheated" -> upload payment screenshot or SMS (extract amount, UTR/transaction ID, date-time, beneficiary UPI ID/name, app) -> speak or type what happened in your language (Transcribe) -> app shows a ticking clock since the transaction time ("62 minutes since payment") and a giant "Call 1930" button -> a one-screen script with every field to read out -> bank-block checklist with the customer-care number of the victim's bank (hand-curated for top 10 banks) -> bank dispute message citing the RBI circular and today's date -> NCRP complaint narrative text -> evidence bundle PDF -> reminders for the 3 and 7 working-day marks.
Optional pre-incident mode: paste a suspicious message/collect request, get a verdict using simple rules plus an LLM.

Demo story: Imran in Lucknow pays Rs 4,800 to a "refund agent". He opens the site on his phone, shoots the screenshot, speaks in Hindi. In 45 seconds the countdown, the script, and the bank message are ready; show a side-by-side with a blank NCRP form. Use a fully simulated scenario and say so.

### 6. AWS architecture, data, legal risk
- S3 + CloudFront (static PWA), API Gateway + Lambda.
- Textract/Bedrock vision for screenshot field extraction (UPI app screenshots vary: PhonePe, Google Pay, Paytm, bank SMS). Validate with regexes (UTR is 12 digits for UPI [UNVERIFIED]).
- Transcribe batch for hi/mr/ta/te/bn/gu/kn/ml/pa (verified list above), Translate for outputs, Polly Hindi for audio.
- DynamoDB for case state; EventBridge Scheduler for in-app reminders; S3 for evidence with 24h-to-30-day lifecycle chosen by user.
- Bedrock only to fill templates; rule text and phone numbers come from a curated JSON file.
- Data/legal: no private APIs, no scraping, no filing on behalf of the victim. Clearly state "unofficial helper; not affiliated with police or RBI". Do not claim to freeze money. Never use real victim data in the demo.

### 7. Feasibility in about 2 days
- Mostly OCR, templates and a countdown: very buildable.
- Riskiest: robust screenshot extraction across apps, and curating accurate bank helpline numbers (verify each on the bank's site; they change).
- Fallback: manual form fields prefilled where OCR succeeds; support 3 languages only.

### 8. Why it is innovative
It compresses response time instead of detecting scams, which is where the money is actually lost. The live golden-hour clock is a strong, memorable UI idea. Using voice in regional languages for a stressed user is a real inclusion win.

### 9. Honest weaknesses
- We cannot show money recovered; "measurable" is time-to-ready-complaint, which is a proxy.
- Scam-related projects are common; judges may see it as a checklist unless the demo is crisp.
- Many scams are authorised payments, where RBI zero-liability text may not apply; over-promising would be dishonest.
- Rapidly changing regulations (the 2027 RBI change) mean content can age quickly.
- A real victim will probably call 1930 anyway; our value is speed and accuracy of the call, which is unproven.

---

## Idea 3: Dawa Dost — prescription/strip to Jan Aushadhi equivalent, with honest price check

### 1. One-line pitch
Photograph a prescription or medicine strip and see the Jan Aushadhi equivalent, price difference, and clear "do not switch without asking your doctor" flags, with the result read out in Hindi.

### 2. The problem and evidence
- Jan Aushadhi network: "over 15,000" Kendras; about 10–12 lakh visitors a day; prices roughly 50–80% lower than leading brands; citizen savings estimated at Rs 30,000 crore over 10 years (Lok Sabha reply, 30 March 2025, via Medical Dialogues) [OPENED]. Government source figures, so treat as official claims.
- Independent price evidence: a citizen-funded test found branded drugs averaged Rs 11.17 per tablet vs Rs 2.40 for Jan Aushadhi, cheapest option for 82% of tested medicines; ISPOR 2025 poster average per-prescription savings of 77–82% [SEARCH-ONLY, not opened].
- Awareness gap and a caveat: a peer-reviewed paper says patients "have little knowledge of the price variations among branded and generic medicines" and defer to physicians; it also finds exceptions, e.g. cefuroxime axetil where the cheapest brand is nearly three times cheaper than the Jan Aushadhi price; atorvastatin brands cost 2 to 25 times the JAS price. It is a small study (three drugs) [OPENED]. This is why an honest comparison matters: the tool must say "brand is cheaper" when it is.
- Hospital pharmacy markups (NPPA 2018; markups up to 1,737%; scheduled drugs only 4.1% of bills) [OPENED] give a second hook: patients are often not told where cheaper options exist. Same caveat as above: 2018, four hospitals.

### 3. Who is affected and how many
Every household with a chronic-disease patient (diabetes, BP, cholesterol, thyroid) buying monthly medicines out of pocket. The scale is implied by Jan Aushadhi's own footfall of 10–12 lakh a day, but I have not verified out-of-pocket medicine spending shares; do not quote one without a source.

### 4. What exists and why it falls short
- Janaushadhi Sugam app lets users compare Jan Aushadhi vs branded MRP [mentioned in a search summary, not opened or tested] [SEARCH-ONLY].
- Online pharmacies (1mg, PharmEasy, etc.) show "substitutes" [UNVERIFIED, not tested here].
- Likely gaps (my inference, test the apps yourselves before claiming): typed English search, no photo of a handwritten prescription, no local-language voice, no "when the brand is actually cheaper" honesty, no safety flags.

### 5. Solution and 3-minute demo
Flow: photo of prescription or strip -> vision model reads drug name, strength, form -> user confirms each line (we never silently accept handwriting reads) -> mapped to salt/composition -> matched to the PMBI product list -> shows Jan Aushadhi MRP vs the MRP printed on the user's strip (strip MRP read by OCR, so no need for a proprietary brand-price database) -> savings per month, and flags: narrow-therapeutic-index drugs (e.g. thyroid, anti-epileptics; flag list to be curated and reviewed by a pharmacist) say "ask doctor", plus "brand is cheaper" when true -> Hindi voice readout (Polly) and a printable "ask my doctor" card.

Demo story: Mrs. Iyer, 64, Chennai, monthly BP+sugar+statin basket costs Rs 1,180. Scan three strips; app shows Rs 310 on Jan Aushadhi, flags one item "ask doctor", one item "your brand is already cheaper". Savings shown as a number and a year-long figure.

### 6. AWS architecture, data, legal risk
- S3 + CloudFront; API Gateway + Lambda; Textract for printed strip text (MRP, name); Bedrock vision for handwriting and Indic text; DynamoDB holds the parsed PMBI product list (generic name, strength, pack, MRP, drug code); Bedrock only for salt normalisation and explanation; Translate + Polly (Hindi) for audio.
- Data: PMBI Jan Aushadhi product/price list. Old official PDFs were visible in search (e.g. pmbi.co.in/old-data/...); the current list is on janaushadhi.gov.in, which I did not open [UNVERIFIED]. The list is a public government document, but check its terms and use the latest version. Do not scrape pharmacy sites.
- Legal/safety risk: this is medicine-adjacent. Never recommend switching; show "equivalent on paper" and "confirm with doctor or pharmacist". Whether Indian pharmacists may substitute generics without a prescriber's consent is [UNVERIFIED]; avoid implying they can.

### 7. Feasibility in about 2 days
- Riskiest: parsing the product list PDF into clean structured data, and mapping brand to salt reliably.
- Fallback: hand-enter the top 150 chronic-disease generics (about a half-day of work) and only support strips (printed text), dropping handwritten prescriptions.

### 8. Why it is innovative
Moderate. The fresh angles are using the strip's own printed MRP to avoid proprietary data, the "honest when brand is cheaper" logic, safety flags, and voice in Hindi. The core idea (price comparison) is not new.

### 9. Honest weaknesses
- Idea overlaps with existing apps; judges may ask "how is this different from Sugam or 1mg?" and we must have a tested answer.
- Handwriting OCR is the part that will fail in front of judges; confirm-each-line mitigates but slows the demo.
- Stock-outs at Kendras are a known complaint area [UNVERIFIED], which our tool cannot solve. We have no verified open Kendra-location dataset.
- Medical safety liability; do not oversell.
- Best demo of the four, but least defensible on innovation.

---

## Idea 4: Fasal 72 — PMFBY 72-hour crop-loss first responder

### 1. One-line pitch
When hail, flood or unseasonal rain hits, start a 72-hour clock, capture geotagged, time-stamped evidence from a phone, take the farmer's voice report in their language, and produce the exact intimation details for the Crop Insurance app, 14447 or the bank.

### 2. The problem and evidence
- PMFBY rule: for localised calamities such as hailstorm, insured farmers must give "immediate intimation (within seventy-two hours)"; claims "stay valid only if losses are reported within seventy-two hours"; channels are the official Crop Insurance app (preferred), toll-free 14447 (ticket number by SMS), insurer call centre, bank branch, or local agriculture officials; time-stamped geotagged photos and videos taken before clearing fields are recommended [OPENED, GoodReturns, 22 Mar 2026].
- Rejection reasons listed by an industry source include "late enrolment or loss reporting"; a Generali Central executive is quoted: "Localized claims must be reported within 72 hours of the event. Late reporting results in automatic rejection." The same article says many farmers "never fully understand policy conditions or the reasons behind deductions" and that insurers reportedly retained a surplus above Rs 10,000 crore a year since 2019 [OPENED, Rural Voice]. These are expert opinions and a media claim, not measured shares.
- Rajya Sabha reply figures of rejected/denied farm-level claims: 92,869 (2017-18), 204,742 (2018-19), 928,870 (2019-20); no breakdown by reason [SEARCH-ONLY]. I did not find any source quantifying how many rejections were due to late intimation, or how many farmers know the 72-hour rule. That key link is unproven.

### 3. Who is affected and how many
Insured farmers facing localised calamities (hail, landslide, inundation, cyclone) and post-harvest losses. I have no verified count of insured farmers affected per year. Smaller, tenant and non-loanee farmers who go through CSCs are probably the most exposed [UNVERIFIED inference].

### 4. What exists and why it falls short
- Official Crop Insurance mobile app with geotagged-photo intimation, Krishi Rakshak portal and 14447 already exist [OPENED]. Honest read: the basic function we propose is already covered officially.
- Where the gap might be (inference, not verified): language and voice, a proactive trigger (a nudge when an IMD/NDMA alert hits the district), an evidence bundle for appeals, and a countdown that keeps the family organised. Farmer app adoption and smartphone access among small farmers are [UNVERIFIED].
- Optional hook: NDMA's SACHET issues Common Alerting Protocol alerts, and a Down to Earth piece argues warnings sometimes do not reach the right people [SEARCH-ONLY]. I did not verify that a public machine-readable SACHET feed exists or its licence.

### 5. Solution and 3-minute demo
Flow: farmer (or a son/daughter) opens the PWA, taps "my crop is damaged" -> countdown starts; photos captured in-app with GPS and timestamp stored; voice note in Marathi/Hindi/Telugu transcribed and translated; policy/application number entered; app produces the intimation text (name, survey number, crop, area, cause, date) in English, plus a one-tap call to 14447 and a place to log the SMS ticket number; evidence PDF assembled; reminder before 72 hours expire.

Demo story: Hailstorm in Nashik grapes; Sunita's family notices at dawn. In two minutes they have timestamped photos, a Marathi voice report turned into a formal English intimation, and a countdown, versus a mock "missed day 4" scenario that shows a rejected claim.

### 6. AWS architecture, data, legal risk
- S3 + CloudFront PWA; API Gateway + Lambda; DynamoDB for cases and deadlines; S3 for geotagged photos and evidence PDFs; Transcribe + Translate for voice/text (language support verified for Transcribe); Bedrock to turn the voice note into a structured intimation; EventBridge Scheduler for reminders (in-app/web push; no SMS).
- Optional: IMD/SACHET alert feed to trigger nudges [UNVERIFIED availability].
- Legal/risk: we do not submit anything to PMFBY (no public API verified), so the farmer must still use the official channel; be explicit about that. GPS/time in a browser can be spoofed, so do not claim "verified evidence".

### 7. Feasibility in about 2 days
- Riskiest: low-bandwidth/offline behaviour in a PWA and photo geotag capture across phones.
- Fallback: drop photos' GPS and use manual location plus voice; limit to 3 languages; hard-code the PMFBY 72-hour rule text.

### 8. Why it is innovative
It frames the problem as a time-critical workflow rather than an information page, and uses voice-first local-language input. If SACHET can be used, a "warning to claim" loop would be novel. Without it, it is incremental over the official app.

### 9. Honest weaknesses
- The weakest evidence of the four: the late-intimation to rejection link is quoted by insurers but not quantified.
- The official app already does geotagged intimation; judges who know it will push on differentiation.
- Target users are the hardest to reach and demo; most small farmers may not use a web app. Realistic channel is a family member or CSC operator.
- Cannot submit the claim for them.

---

## Considered and not selected (short)

- Gig worker "true hourly net" meter: strong evidence (IDInsight 2024: about Rs 115/hour net for typical two-wheeler delivery drivers after about 32% operating costs, about Rs 75/hour for drivers working over 8 hours; Zomato reports Rs 102/hour gross excluding tips while a union says about Rs 81 net) [SEARCH-ONLY]. Rejected because the problem is mostly pay and policy, not information the worker lacks, and screenshot formats differ per platform.
- Mandi price and "sell or hold" for farmers: Agmarknet covers 344 commodities in 650+ districts and many sales are below MSP [SEARCH-ONLY]. Rejected because it is heavily built already (Agmarknet, eNAM, Kisan apps) and I could not open the data.gov.in resource (403); it also said the API needs a request [SEARCH-ONLY], so data access is a risk.
- Hospital bill auditor as a standalone: good story (NPPA markups) but no open benchmark for private-hospital consumables; named-hospital claims carry defamation risk. Better kept as a small module inside Idea 1.
- Electricity bill checker: no verified complaint counts, state-specific bill formats and tariffs make a 2-day build unrealistic.
- Disaster alerts in local languages (SACHET): delivery channel (SMS needs registration; WhatsApp is not free) and Polly's lack of Indic voices beyond Hindi make it hard to demo as "live and useful".
- Air quality, potholes, and complaint-routing apps: already done to death; I did not find a fresh angle.
