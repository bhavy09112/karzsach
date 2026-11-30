# Hunter 1: Transport and Mobility - 4 ranked ideas

Lens: local trains, buses, last mile, ticketing, road safety, cab/auto, accessibility.
Date of research: 28 Nov 2026 (submission deadline is 30 Nov, so the 2 days are real).

Evidence legend: [OPENED] = I fetched and read the page. [SEARCH-ONLY] = seen only in a search snippet/summary, not opened. [UNVERIFIED] = could not confirm, treat as a claim to check before putting it in the brief.

Note on AWS credits: the brief says Free Tier with up to $200 credits. Bedrock, Textract, Translate, Polly are not "always free", so they run on credits/12-month free allowances. Re-check the current Free Plan terms in the console before relying on any free-allowance number below. Keep a budget alert.

## Ranking at a glance

| Rank | Idea | Bharat impact | Innovation | Build risk |
|---|---|---|---|---|
| 1 | **Driver Dhan Meter**: "is this ride worth it?" plus true take-home for app cab/auto/bike-taxi drivers (screenshot + Hindi voice) | High | High | Low-Med |
| 2 | **RailRefund Saathi**: refund-rights engine and fake-helpline shield for IRCTC passengers | High | Medium | Low-Med |
| 3 | **Hadsa Saathi**: road-accident aftermath navigator (cashless treatment, hit-and-run fund, claim kit and compensation estimate) | Very high per case, low frequency | Medium-High | Medium (legal accuracy) |
| 4 | **Challan Kavach**: transport-scam checker (fake e-challan / HSRP / FASTag / fake apps) | Medium-High | Low-Medium | Low |

Ideas I looked at and rejected (so nobody re-hunts them):
- Deaf-passenger station announcements: Indian Railways is already piloting an AI sign-language announcement system (search snippet, disabilityinsider/constructionworld, July 2026 [SEARCH-ONLY]). Crowded now.
- Bus-board reader for migrants (photo of bus board to route in your language): real anecdote (Citizen Matters, Bengaluru commuter who could not read Kannada boards [SEARCH-ONLY]) but I found no scale data; weak "how real" story.
- Mumbai local deaths: very real (see Idea 3 numbers) but I see no software lever a 4-student team can credibly pull in 2 days.
- Auto fare checker (is this meter fare fair?): evidence is good (see Idea 1 side note) but dozens of Play Store fare calculators exist and tariffs change per city. Low innovation.
- Waitlist/alternate-train finder: needs IRCTC availability data, which has no legal public API. Scraping is fragile and likely against terms.

---

## IDEA 1: Driver Dhan Meter

### (1) Pitch
A multilingual (Hindi/English first) tool for Uber/Ola/Rapido/Namma Yatri drivers that reads a screenshot of a ride offer or an earnings screen and answers in seconds: "After fuel, commission and your EMI, this ride pays Rs X per hour. Accept or skip." It also shows each week's true take-home.

### (2) The problem and evidence
App drivers see gross fares. They do not see net per hour after fuel/CNG, commission, GST, vehicle EMI and dead km driven to the pickup.
- PAIGAM + IFAT survey, released 11 Mar 2024, 5,308 cab drivers and 5,028 delivery workers in 8 cities (Delhi, Lucknow, Jaipur, Indore, Mumbai, Bengaluru, Kolkata, Hyderabad): 43% of cab drivers earn under Rs 500/day after fuel and food; 72% say earnings do not cover monthly expenses; one in three say aggregators take 31-40% commission; two in three report unexplained deductions; 83% work more than 10 h a day, 31% more than 14 h. [OPENED] https://www.thequint.com/news/india/gig-workers-cab-drivers-delivery-persons-working-conditions-survey-aggregators-apps (self-advocacy-group survey, so treat as indicative not census-grade).
- Multi-country study (VoxDev/NBER, March 2026): India full-time driver net earnings about US$3.5/h PPP; IDR summary says about Rs 170/h gross with fuel/maintenance about 32%, leaving about Rs 115/h. [SEARCH-ONLY] https://www.voxdev.org/topic/labour-markets/understanding-gig-economy-lessons-drivers-india-indonesia-and-kenya (page returned 403 to me) and https://idronline.org/article/livelihoods/what-the-data-reveals-about-indias-gig-workers/
- Driver behaviour is already "mental-math optimisation": BuzzFeed (2018) reports drivers cancelling long rides because several short rides earn more; Uber's own newsroom post acknowledges driver concerns about fuel cost, long pickups and payment schedules. [SEARCH-ONLY] https://www.buzzfeednews.com/article/pranavdixit/uber-ola-drivers-cancel-india
- Passenger side of the same conflict (shows why drivers push back): Pune, March 2026, drivers refuse app-fixed auto fares and demand meter fare. [OPENED] https://www.freepressjournal.in/pune/pay-by-meter-or-cancel-ola-uber-rapido-auto-drivers-harass-pune-commuters
- Not verified: current Fairwork Tamil Nadu 2026 numbers for Uber/Ola/Rapido (PDF exists, I did not open it): https://fairwork.oii.ox.ac.uk/wp-content/uploads/sites/17/2026/03/Study-on-the-Status-of-Platform-Based-Gig-Workers-in-Tamil-Nadu-2026.pdf

### (3) Who and how many
Cab, auto and bike-taxi drivers on aggregator apps. NITI Aayog (June 2022) estimated about 1.3 million gig workers in transportation within a 7.7 million gig workforce in 2020-21, growing to 23.5 million by 2029-30 (the 1.3M figure came via a secondary summary, not the PDF) [SEARCH-ONLY] https://www.niti.gov.in/sites/default/files/2022-06/Policy_Brief_India's_Booming_Gig_and_Platform_Economy_27062022.pdf . Realistically the addressable group is in the low millions; do not claim a precise number.

### (4) What exists and why it falls short
- Aggregator apps show gross fare and some earnings, not net after your own costs. Namma Yatri reportedly has a driver dashboard of trips and earnings [SEARCH-ONLY, Deccan Herald/Citizen Matters], but it covers only its own app.
- Generic driver trackers (RideEarn, Profytics, CabBook) exist, but my search found none that is India-focused, multi-app, rupee/CNG-aware, voice-first and reads screenshots [SEARCH-ONLY; absence of evidence, not proof. Check Play Store before claiming "first"].
- Manual expense logging is something drivers will not do at 10-14 h/day.

### (5) Solution and 3-minute demo
Flow: driver (or a volunteer) sets up once by voice or taps: vehicle type (petrol/CNG/EV auto, car, bike), mileage, fuel price, monthly EMI, which apps. Then:
1. **Offer check**: screenshot of a ride-request screen (fare, pickup distance, trip distance). Output in under 5 s: gross Rs, estimated cost, net Rs/h, a green/amber/red verdict, spoken in Hindi.
2. **Weekly truth**: upload end-of-day earnings screenshots; dashboard shows gross vs net, best hours, worst platforms, "you drove 38% of km unpaid".
3. **Speak back** in Hindi via Polly (and written in other languages via Translate).
Demo story (3 min): 0:00 meet Raju, a Bengaluru auto driver, thinks he earns Rs 1,400/day. 0:30 he screenshots three offers; Dhan Meter marks one red (Rs 74/h) and one green. 1:15 upload a week of screenshots; real take-home Rs 520/day on 12 h = Rs 43/h, with the biggest leak (dead km). 2:00 show the stat (43% under Rs 500/day). 2:30 AWS architecture on one slide, live URL. Close with "decisions he can make tomorrow". To make impact "measurable", ship a before/after counter: Rs/h of accepted rides vs skipped rides on the sample data (be clear it is sample/simulated data unless you collect real consenting drivers; try to get 3-5 real drivers to test).

### (6) AWS architecture, data, legal
- S3 (screenshot upload via presigned URL, 1-day lifecycle delete for privacy) + CloudFront/Amplify Hosting (mobile-first PWA).
- API Gateway + Lambda (Python) for the cost model (pure deterministic math: net = fare - commission - fuel(km_total x cost/km) - EMI/hour share; km_total = pickup km + trip km + empty-return factor).
- Textract (DetectDocumentText) for numeric extraction from clean screenshots; Bedrock multimodal (Claude Haiku-class vision, via ap-south-1 or an APAC cross-region profile; check model availability) as the fallback for Hindi/odd layouts. Use model output as JSON-schema-constrained extraction only; the maths stays in code.
- DynamoDB (driver profile, trips; on-demand, within always-free 25 GB) , Cognito (phone/email login, optional), Polly (Hindi neural voice, Indian English), Translate for other Indian languages text, Transcribe (hi-IN) optional for voice setup ("mera auto CNG hai"). Check exact language support in the console.
- Optional: Amazon Location Service for distance when screenshot lacks it (free trial period only; do not depend on it).
- Data sources: user-supplied only. No scraping, no aggregator APIs. Legal risk: low. Uploading your own screenshot is not accessing the platform; do not claim affiliation or use brand logos beyond text names. Privacy: screenshots contain phone numbers and names; auto-delete images, store only extracted numbers, and add a consent line.

### (7) Feasibility (4 students, ~2 days)
- Day 1: cost model + profile + PWA front end + Textract pipeline + deploy skeleton. Day 2: Bedrock fallback, Polly voice, dashboard, seed data, demo video.
- Riskiest part: screenshot extraction accuracy across Uber/Ola/Rapido/Namma Yatri layouts that change often, and the fact you need real screenshots to test. Mitigation: collect 15-20 real/mock screenshots on day 1.
- Fallback: a manual quick-entry form (fare, pickup km, trip km, minutes) with the same engine and voice verdict. The demo still works without any vision.

### (8) Why innovative
Flips the usual "help the rider" framing: puts the decision-support on the worker's side, in their language, using a vision-to-maths pipeline from screenshots they already take, with zero platform integration. Net-per-hour is a number drivers do not currently get.

### (9) Honest weaknesses
- Drivers are a hard-to-reach user group; judges may ask "have real drivers used it?" Try to get even 3-5 on video.
- Estimated costs (mileage, empty-return km) are approximations; do not call the output exact.
- Survey figures come from a worker-advocacy group; say so.
- Aggregators could change layouts; Textract path is brittle, hence the manual fallback.
- Some may see it as "just a calculator". Win it on voice, screenshot UX and the visible Rs/h story.

---

## IDEA 2: RailRefund Saathi

### (1) Pitch
Upload your ticket screenshot and the "train is late" SMS; get a plain-language answer to "Can I get my money back, how much, by when, and exactly what to click", with a built-in warning against the fake IRCTC helpline numbers that prey on exactly these people.

### (2) The problem and evidence
Two linked problems: (a) refund rules are confusing and TDR claims get rejected; (b) people who go looking for help get scammed.
- Scale: IRCTC averaged 14.53 lakh tickets/day in 2025-26; online handled about 89% of reserved tickets. [SEARCH-ONLY, secondary news summary] https://ianslive.in/irctc-delivers-58-crore-meals-a-year-handles-18-lakh-daily-tickets--20260603170101
- Delays: Mail/Express punctuality 77.12% in 2024-25 and about 80% in Apr-Oct 2025-26 per Railway Minister's Lok Sabha reply; so roughly one in five trains is late by the Railways' own metric (terminating-basis measurement, so impact on a given passenger may differ). [SEARCH-ONLY] https://www.devdiscourse.com/article/business/3718465-overall-punctuality-of-mail-express-trains-was-80-in-2025-26-vaishnaw
- The rule: if a train is more than 3 hours late from the boarding station and no passenger on the PNR travels, full refund via online TDR, to be filed before the train's actual departure. [OPENED but old: erail.in page last updated 12 Apr 2018] https://erail.in/info/cancel-refund-train-late-more-than-3-hrs/308 . Secondary sources disagree on the deadline (scheduled vs actual departure; a 72-hour window also appears) and on processing time, and one site (Railmitra) claims an April 2026 change to the refund structure which I could NOT confirm. [UNVERIFIED] The team must read the current official IRCTC/Railway Board rule before building. This ambiguity is itself the problem statement.
- Rejected TDRs: a posted complaint (Sep 2023) where the passenger got an IRCTC SMS at 04:16 saying train 22404 was 3h16m late, filed TDR at 04:51, did not travel, and was marked "cr repudiate" with no reason given. [OPENED] https://www.consumercomplaints.in/indian-railway-catering-tourism-corporation-irctc-no-refund-for-3hrs-late-train-tdr-filed-status-cr-repudiate-c3468634 (single anecdote from a complaints site; not representative, but shows the failure mode). Several similar complaints appear in search results [SEARCH-ONLY].
- Scam linkage: a Mumbai software engineer cancelled railway tickets, googled for IRCTC support, called a fake helpline, installed a screen-sharing app and lost Rs 1.98 lakh in 20 transactions; an official said "The number provided on search engines can be fake." [OPENED] https://www.freepressjournal.in/mumbai/fpj-cyber-secure-software-engineer-loses-198-lakh-to-fraudulent-irctc-helpline . South Central Railway officials warned of refund-related fraud calls and phishing links and stressed that refunds are automated and need no human contact. [OPENED] https://www.siasat.com/beware-of-fraudulent-customer-care-numbers-scr-officials-2690639 . Other cases (Rs 5 lakh techie, Rs 45 lakh ex-government employee, Rs 3.37 lakh Bengaluru teacher via fake app) appear in search results; I could not open the Deccan Herald one (403). [SEARCH-ONLY]

### (3) Who and how many
Online rail ticket holders who need to cancel, face a long delay or a cancelled train, especially first-time and older users who cannot navigate IRCTC refund screens. Base population: about 14.5 lakh tickets/day booked. The share that has a refund problem in a given week is unknown; do not state one.

### (4) What exists and why it falls short
- IRCTC/ConfirmTkt/RailYatri/redBus give TDR instructions as long text articles; Rail Madad/139 and e-queries handle complaints. [SEARCH-ONLY] None, as far as I found, takes your actual ticket and says "eligible: yes/no, deadline, amount, what to file".
- Official advisories against fake numbers exist but are generic, and the scam targets people at the moment they search for help.
- Deliberately not building a "delay tracker": those are done to death. This is a rights and decision tool.

### (5) Solution and 3-minute demo
Inputs: ticket screenshot (PNR, train, class, fare, boarding station, scheduled departure, status) via Textract; plus either the IRCTC delay SMS screenshot or a typed delay. Output card: scenario (cancelled by Railways / delayed over 3 h / waitlisted / AC failure / own cancellation), refund entitlement with the rule cited, estimated deduction using a rules table, the deadline countdown relative to scheduled/actual departure, and step-by-step screens in the user's language (Translate + Polly). Add a "Support safety" panel: official channels only (14646, irctc.co.in, 139, cybercrime 1930) and a text box where you can paste a number/SMS you were given and get "this is not an official channel" if it is not on the allow-list.
Demo story: Anita booked 3AC for Rs 1,850 Bhopal. Train shows 3h16m late. She uploads the screenshot, sees "eligible for full refund, file TDR before 04:38, 4 taps", plays it in Hindi. Then she googled a number and pastes it: red flag, "never share OTP/screen". Close with the Rs 1.98 lakh story.

### (6) AWS architecture, data, legal
- Amplify/S3+CloudFront front end; API Gateway + Lambda; Textract for ticket text; Bedrock (text) only to normalise and to explain the result in plain language, with the decision made by a deterministic rules JSON (version it, include "rules last verified on" date in the UI).
- DynamoDB for rules table and anonymous usage counters (the "refund value surfaced" counter is your impact metric); Translate + Polly for language; SNS/SES or EventBridge Scheduler to send a "file TDR before HH:MM" reminder (this is a nice live AWS touch).
- Data: user-supplied ticket and SMS only. Do NOT scrape IRCTC or NTES; no IRCTC login. Legal risk: low, but you must not present as official and must not give guaranteed outcomes. Fix the rules by reading the official refund-rule pages, not blogs.

### (7) Feasibility
- 2 days is comfortable for a rules engine of 6-8 scenarios. Day 1 rules + Textract + UI; day 2 reminders, voice, scam allow-list, demo.
- Riskiest part: correctness and freshness of the refund rules (conflicting sources, possible 2026 changes). If you encode a wrong deadline, the tool misleads users. Mitigation: show the source and date for every rule and an "official rule" link.
- Fallback: manual scenario picker (no OCR) with the same output cards.

### (8) Why innovative
Combines two things normally separate: entitlements assistant plus fraud prevention at the exact point of the scam (the refund search). The countdown reminder via EventBridge is a concrete, demonstrable cloud feature, not a chatbot wrapper.

### (9) Honest weaknesses
- Medium innovation; ConfirmTkt-type apps could add this in a week. Competes on focus and on the scam angle.
- Impact frequency: a given user hits a refund problem a few times a year, not daily.
- You cannot confirm live train delay from a legal public API, so delay input is user-supplied; the "wow" of live data is absent.
- Rule ambiguity above. Also the refund decision is made by the zonal railway, so "eligible" is not "will be paid".

---

## IDEA 3: Hadsa Saathi (road-accident aftermath navigator)

### (1) Pitch
After a road accident, a victim's family has to navigate cashless treatment, the hit-and-run compensation fund, police papers and a tribunal claim, in a crisis. Hadsa Saathi tells them what they are entitled to, what documents to gather (from photos of FIR/hospital papers), and shows a transparent compensation estimate they can take to a lawyer or legal-aid cell.

### (2) The problem and evidence
- Scale: 4,80,583 road accidents and 1,72,890 deaths in 2023 (MoRTH, via press summaries; the PDF would not open for me). Hit-and-run about 31,209 deaths (18%) in one summary. [SEARCH-ONLY] https://morth.nic.in/sites/default/files/Road-Accident-in-India-2023-Publications.pdf , https://www.siasat.com/1-72-lakh-people-died-in-road-accidents-in-2023-road-ministry-report-3264450/
- Hit-and-run fund under-used: in 2021 there were 57,415 hit-and-run accidents, 25,938 deaths, 45,355 injuries; FY2022-23 under the new scheme 205 claims, 95 settled, Rs 1.78 crore paid; commentary cites 595 compensated of 98,452 victims in 2017. Reasons given: weak awareness, document discrepancies/unclear copies, bystanders avoiding "legal hassles". Scheme from 1 Apr 2022: Rs 2 lakh for death, Rs 50,000 grievous hurt. [OPENED] https://swarajyamag.com/commentary/explained-why-few-hit-and-run-victims-have-been-compensated-and-legal-reforms-underway (opinion/explainer; the 2017 figure is from a secondary search summary).
- Supreme Court (12 Jan 2024, S. Rajaseekaran v UoI) recorded that very few victims have used the scheme and directed awareness measures. [SEARCH-ONLY; I could not open the judgment PDF]
- Delays: Supreme Court (Shishupal v Surjeet, reported 11 Jun 2026) found about 6 years average pendency before MACTs and 8 years in High Courts for MV Act appeals, and listed documents claimants must file (age proof, disability certificate, income proof, attested bills). [OPENED] https://www.livelaw.in/supreme-court/supreme-court-issues-directions-to-expedite-motor-accident-compensation-claims-537516 . Backlog counts conflict (10.73 lakh vs 1.05 million, May 2024) [SEARCH-ONLY, not opened].
- Cashless Treatment of Road Accident Victims Scheme 2025: up to Rs 1.5 lakh at designated hospitals, up to 7 days from accident, non-designated hospitals only stabilise; effective 5 May 2025. [SEARCH-ONLY, parliamentary replies and press] https://www.deccanchronicle.com/nation/govt-rolls-out-nationwide-cashless-treatment-scheme-for-road-accident-victims-1877259 . Awareness gap is only indirectly evidenced (a politician urging awareness); I found no hard survey. [UNVERIFIED]
- Context on Mumbai locals (adjacent, for storytelling): 922 accidental deaths in 5 months of 2025 on the Mumbai suburban network per an RTI reply. [OPENED] https://www.freepressjournal.in/mumbai/922-commuter-deaths-in-mumbai-locals-in-just-5-months-including-210-fell-from-running-trains (this is rail, not road; rail compensation runs under a different regime, do not mix them).

### (3) Who and how many
Road accident victims and families: 1.7 lakh deaths a year plus several lakh injured, concentrated among two-wheeler riders and pedestrians, often low-income, often outside metros. The group that actually needs claim help is a fraction; no good number found.

### (4) What exists and why it falls short
- Government schemes and portals exist (MoRTH scheme notifications, state portals, 108 ambulance), but they are PDFs and legal language. Insurer and lawyer-led claims are the main route; no free, plain-language, multilingual "what am I owed and what do I need" tool was found in my search. [SEARCH-ONLY; weakly verified]
- Legal-tech startups and lawyers' sites are lead-generation for claims, not neutral guidance.

### (5) Solution and 3-minute demo
Three modes: (a) "Right now" for bystanders/family: nearest steps, call 108, Good Samaritan protection summary, cashless-treatment rights card for the hospital desk; (b) "Papers": photo of FIR/MLC/discharge/bills, Textract extracts fields, checklist of what is missing against the claim documents list in the Supreme Court direction; (c) "What it could be worth": deterministic compensation estimate (multiplier method) with every assumption shown, plus an eligibility pointer (hit-and-run fund vs MACT). Output is a PDF packet to hand a legal-aid lawyer (District Legal Services Authority), with a clear "not legal advice" line.
Demo story: a pillion rider's father, a daily-wage worker in Nashik, 8 pm. Speak in Marathi/Hindi; get the 3 cards; upload a blurry FIR photo; see missing items; estimate; download packet. Then the numbers: 595 vs 98,452.
Note the compensation maths (Sarla Verma multiplier table, Pranay Sethi future-prospects 40/25/10%, standard heads like funeral/consortium) is from my memory of the case law. [UNVERIFIED] The team must verify against the judgments and have a law-student or lawyer review before demo.

### (6) AWS architecture, data, legal
- Amplify front end; API Gateway + Lambda; Textract for document fields; Bedrock for plain-language explanation constrained to a curated knowledge JSON of scheme rules (skip OpenSearch/Knowledge Bases; they are not free tier friendly, just load rules into the prompt); Transcribe (hi-IN, mr-IN if available, check) + Translate + Polly for voice; S3 with short retention for uploaded papers; DynamoDB for session state; SES to email the PDF packet.
- Data: public scheme notifications, Supreme Court judgments (public). No personal data scraping. Legal risk: medium. Giving legal advice or unlicensed estimates could mislead; present as information, cite sources, add disclaimers, avoid "you will get Rs X".

### (7) Feasibility
- Medium. Content curation (rules, checklists, multipliers) is the bulk of the work and needs a verifier. Engineering is straightforward.
- Riskiest part: correctness of legal content and over-promising. Mitigation: narrow to three well-sourced flows (cashless treatment card, hit-and-run fund eligibility, document checklist) and drop the estimator if no reviewer.
- Fallback: ship just (a) and (b) with no estimator.

### (8) Why innovative
Frames India's road-death problem from the "day after" angle that most road-safety projects ignore, and combines document-vision, multilingual voice and curated scheme rules into one crisis-time tool.

### (9) Honest weaknesses
- Not an "everyday" problem for any one user, and it is emotionally heavy to demo; judges may prefer something used weekly.
- Legal content risk is the largest of the four ideas. A wrong statement looks bad in front of AWS judges.
- Hard to show "measurably better" in 2 days without real users; impact will be argued from public statistics, not from usage.
- Awareness of the cashless scheme gap lacks hard evidence in what I found.

---

## IDEA 4: Challan Kavach (transport-scam checker)

### (1) Pitch
Paste or photograph any "e-challan / HSRP / FASTag / RTO / mParivahan" SMS or WhatsApp message and get a clear verdict (real-looking or scam), why, and what to do next, in your language.

### (2) The problem and evidence
- A Mumbai comedian received an SMS from a normal-looking mobile number claiming overspeeding, with a shortened link to echallan.pasvahan.icu (real portal: echallan.parivahan.gov.in), Ashoka emblem, Rs 500 "fine", threats of licence suspension; he nearly entered card details. Another user lost Rs 999 to a fake HSRP plate site. [OPENED] https://www.businesstoday.in/amp/latest/trends/story/sophisticated-scam-how-a-fake-e-challan-url-nearly-landed-mumbai-comedian-in-trouble-511650-2026-01-20 (article cites no official stats).
- Hyderabad police: citizens lost "lakhs"; one victim paid a Rs 500 fake fine and then lost nearly Rs 6 lakh to unauthorised international card transactions; advice: type the Parivahan portal directly, never pay via links, call 1930. [OPENED] https://telanganatoday.com/cyber-frauds-target-motorists-with-fake-e-challan-messages-in-hyderabad (no case count given)
- Red flags: genuine messages come from sender ID VM-PARIVAHAN; fakes from random numbers; fakes often omit the vehicle number; an I4C nationwide alert, Kerala MVD warning (Jan 2025), Cyble finding auto-generated rotating phishing domains. [SEARCH-ONLY, from search summaries; I could not open Cyble (403)] https://cyble.com/blog/rto-scam-wave-continues/amp/
- I found no official complaint counts for this specific scam. [UNVERIFIED]

### (3) Who and how many
Every Indian vehicle owner (hundreds of millions of registered vehicles; I did not verify the exact count) who gets challan-type messages, and particularly first-time and older users. Victim count unknown.

### (4) What exists and why it falls short
Google Messages and carrier spam filters, Sanchar Saathi guidance PDF and Chakshu reporting, bank "vigil" blogs. These are generic or guidance pages; fakes evolve through rotating domains so blocklists lag. A transport-specific explainer in regional languages with the exact official domains/senders is thin, though not absent. [SEARCH-ONLY]

### (5) Solution and 3-minute demo
Rules plus LLM: (1) extract URL, sender, amounts via Textract (for screenshots) or text; (2) deterministic checks: domain vs allow-list (parivahan.gov.in, state traffic police domains, fastag/NHAI/IHMCL official), lookalike-domain distance (Levenshtein), URL shorteners, TLD like .icu/.top/.live, sender ID format, missing vehicle number, urgency words, APK download request; (3) Bedrock writes the plain explanation; (4) Polly/Translate output; (5) one-tap "report" steps (1930, cybercrime.gov.in, bank block). Add a "verify the real way" guide to the official challan portal.
Demo story: replay the comedian's SMS, show red verdict in 3 seconds with highlighted lookalike domain; then a genuine VM-PARIVAHAN style message that scores green; share via WhatsApp link to family.

### (6) AWS architecture, data, legal
S3/CloudFront static site, API Gateway + Lambda (rules), Textract, Bedrock, Translate/Polly, DynamoDB (anonymised verdict log and domain reputation counts), optional WHOIS-age check via a free API (verify its terms) or just skip. EventBridge not required. Data: user-supplied messages only; domain allow-list from official sites. Legal risk low. Do not store user phone numbers or message bodies longer than needed; do not call the tool a guarantee.

### (7) Feasibility
Easiest of the four; a working version in one day. Riskiest part: false negatives (calling a clever fake "safe"). Mitigation: never output "safe", only "no red flags found, still verify on official portal". Fallback: rules-only with no Bedrock.

### (8) Why innovative
Honestly: low. The edge is being transport-specific (challan, HSRP, FASTag, IRCTC, mParivahan APK) with regional-language voice output and transparent reasoning.

### (9) Honest weaknesses
- Crowded space (Google, banks, carriers, many scam-checker sites); judges may call it a generic scam detector.
- Scam domains rotate, so a static rules list ages quickly.
- It's the least differentiated on innovation score, but the safest build. Best used as a feature inside Idea 2 (the "Support safety" panel) rather than standalone.

---

## Recommendation
1. If the team has an Android/phone-savvy member and can reach a few drivers: build Idea 1, which has the freshest angle and a visible number-driven demo.
2. If the team wants the highest-evidence, broadest-audience, lowest-risk build: Idea 2, with Idea 4's scam checker folded in as a panel.
3. Idea 3 only if you can get a law student or lawyer to verify the content; otherwise skip.
Before committing, spend the first hour on three checks: (a) confirm the current Free Plan allowances for Bedrock/Textract/Polly/Translate in your region; (b) confirm model availability in ap-south-1; (c) for Idea 2, read the official refund rules, not blogs.
