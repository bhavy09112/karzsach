# Round 3, Hunter 1: Lived experience of IIT Bombay / Mumbai / Powai

Date: 29 Nov 2026. Deadline 30 Nov 23:59 IST. Weights: Impact /30, AWS Build /25, Innovation /25, Demo /20.

Tags: OPENED(url) = I fetched and read the page. SEARCH-ONLY = seen only as a search snippet. UNVERIFIED = from memory or not confirmed.

## 0. Honest headline

I did NOT find a 95-grade idea. Mumbai's loudest pains (local trains, potholes, water, rent) are either already served by an incumbent or have no public data we can use in 1.5 days. The best idea I found scores about 73/100 on my strict marking, with a ceiling of about 78 if the demo is flawless. Nothing here should be sold internally as a 95. Scores below are deliberately stingy.

Killed during this hunt (so the team does not re-open them):
- Crowd/coach/timetable apps for local trains. Yatri already shows "estimated crowd levels", chat per corridor, GPS-based live tracking (OPENED FPJ Yatri article; GPS claim SEARCH-ONLY). m-Indicator, RailYatri, Mumbai1, RailOne exist. Dead.
- Pothole reporting. BMC has a live pothole dashboard, the "Pothole QuickFix" app and WhatsApp bot 8999228999, with SMS updates and a reopen-if-unsatisfied option (SEARCH-ONLY, FPJ/Oneindia). Citizens allege "BMC closes complaints online without addressing it" (SEARCH-ONLY, one quote), but there is no data to prove it in 2 days. Dead.
- BMC water-cut alerts ("Paani Alert"). Real gap (no alert app or bot surfaced; Chandivali, i.e. Powai's neighbour, had 266 flats uninformed of a 15% cut in 2023, SEARCH-ONLY Midday). But it is Mumbai-only, the "extract notice, push alert" pattern is ordinary, and I score it about 66. Not in the top 3.
- Monsoon flood advisory. Not demoable in November.

---

## IDEA 1 (best): StaggerSlot, "the office that moves 15 minutes saves a life"

**Pitch.** A free tool that tells an employer or a college exactly how to stagger its staff or students' start times, in 15-minute slots, so the crush on the specific Mumbai local sections their people ride falls measurably, then generates the HR circular and each person's Marathi/Hindi/English nudge. Railways and the state have begged for staggered hours for two years; no one has given employers the "who moves, to when, and what it buys us" answer.

**Verified problem evidence**
- Deaths: GRP data reported as 2,287 commuter deaths on the suburban network in 2025 (about 6 a day), of which 1,063 track-crossing and 525 falls from trains (SEARCH-ONLY, secondary summary of FPJ/Mumbai Live). Other sources conflict: 2,590 (2023) and 2,468 (2024) in ThePrint; Bombay HC noting 3,588 in 2024 (SEARCH-ONLY). Quote the range and the source, never a single number.
- Crush: "Super Dense Crush Load" = 16 people per sq m (SEARCH-ONLY, ThePrint). 107 deaths and 203 injuries in 2024 in the Dombivli and Thane GRP jurisdictions alone; GRP says fast locals from Karjat/Kasara "are already overcrowded by the time they reach Kalyan" (OPENED https://www.freepressjournal.in/mumbai/mumbai-local-train-tragedy-21-year-old-dies-after-falling-from-overcrowded-coach-fourth-case-this-month-on-dombivlithane-stretch).
- Policy gap (the key finding): Central Railway asked 800+ offices to stagger; only 46 agreed as of 10 Jul 2025, mostly firms under 25 staff (OPENED https://www.oneindia.com/mumbai/mumbai-train-rush-railways-ask-offices-to-shift-timings-check-if-your-workplace-is-on-the-congested-7797147.html). In Dec 2023 it was 13 of 750+ (OPENED FPJ amp, "gains traction" article). The state formed a 12-member committee under the Chief Secretary after the June 2025 Mumbra-Kalwa deaths (OPENED https://www.freepressjournal.in/amp/mumbai/maharashtra-govt-forms-panel-to-study-staggered-office-timings-after-mumbra-kalwa-train-tragedy). The July 2026 minister statement was only "considering" (SEARCH-ONLY, Navbharat Live). I found no mandatory rule. Neither article mentions any tool or data for employers.
- Does staggering work? Prior studies show 6-25% peak relief: London flexible hours cut peak arrivals 11%; large variable-hours programmes saw 10-20% falls in peak loads; a 2023 Paris model puts the benefit at "up to 20%" of morning crowding cost (all SEARCH-ONLY; old and foreign). Not Mumbai evidence.

**Who is affected, how many.** CR suburban carries about 62 lakh on weekdays, about 1 crore across CR+WR (OPENED https://www.mumbailive.com/en/civic/over-12.7-crore-mumbai-local-passenger-footfall-recorded-in-january-2026-91760); 35 lakh a day on the CSMT-Thane corridor over 1,810 services (OPENED Oneindia). Peak windows 8-10/11 am and 5-7/9 pm (SEARCH-ONLY, HT/Citizen Matters).

**Incumbents and gap.** Railways' letter campaign (no tooling), state committee (no output seen), Yatri crowd estimates (rider-side, tells you to suffer more cleverly, does not coordinate demand). I found no employer-side staggering optimiser in India (SEARCH-ONLY; absence of evidence). The gap: the decision-maker (HR head, college principal) has no way to see the effect of moving 300 people 20 minutes. Colleges are an extra lever: one timetable decision moves thousands of students (share of peak load UNVERIFIED).

**3-minute demo, beat by beat**
1. 0:00-0:25 Hook: "About six people die on Mumbai locals every day. Railways wrote to 800 offices; 46 said yes. Why? Because nobody can tell an HR head what 15 minutes buys." Show the FPJ/oneindia headline numbers.
2. 0:25-0:55 Heatmap of Kalyan-Thane-CSMT sections by 15-min slot, red at 8:30-9:45 (modelled, labelled).
3. 0:55-1:35 HR uploads a CSV (400 staff: home station, current start, flexibility window; synthetic and labelled so). One click.
4. 1:35-2:15 Before/after: share of this firm's riders in the single worst 15-min window falls (target e.g. 41% to 23%; real figure is whatever the optimiser computes); modelled crush index on their 3 worst sections; a "fairness" panel (nobody shifted over 45 min, teams kept together).
5. 2:15-2:45 One employee's phone card in Marathi: "Start 9:30 not 9:00; take the 8:42; modelled crowd -30%, seat chance up." Bedrock-written HR circular PDF.
6. 2:45-3:00 Scale: "If the 800 offices Railways wrote to each used this, X% of one corridor's peak moves." Close on the human line.

**Impact metric.** Modelled percentage cut in the firm's peak-15-minute rider share and in the load index on named sections, with the sensitivity range shown. Honest: this is a model, not a measured outcome.

**AWS architecture**
- S3 + CloudFront: static React SPA, CSV uploads. Fallback: none needed.
- API Gateway (HTTP) + Lambda (Python): optimiser (greedy with local search over 15-min slots; no heavy solver) and the crush model. Runs in under a second for 500 people.
- DynamoDB: orgs, rosters, station and headway tables, results.
- Amazon Translate: Marathi/Hindi nudges ($15 per million characters, 2M free per month for 12 months, OPENED https://aws.amazon.com/translate/pricing/). Fallback: pre-translated template strings.
- Bedrock (Nova Lite, or Claude Haiku): HR circular and Q&A only. Mumbai (ap-south-1) is reachable only via geo cross-region inference for Nova Lite; Sydney has in-region (OPENED https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html). Claude Haiku 5.5 is global inference only in Mumbai (same page). Fallback: Jinja-style template letter. No model touches any number.
- Amazon Location Service: home locality to nearest station. Fallback: station dropdown.
- EventBridge Scheduler + SES: daily email nudge. SMS excluded (India DLT registration, UNVERIFIED but a known blocker).
- Cost: well under $5 for the demo.

**2-day MVP.** IN: CSV upload, station-to-section map for CR main + harbour + WR (hand-coded about 60 stations), headway-based capacity per 15-min slot, demand profile calibrated to public aggregates (62 lakh/day CR, 8-11 peak), optimiser, before/after, per-person card, letter. OUT: live data, accounts, SMS, payments, per-train real loads. Timetable source: m-indicated JSON is MIT-licensed but its provenance is not stated (OPENED https://github.com/js0753/m-indicated), so use it only as headway shape or hand-encode headways from CR's published timetable; do not claim it as official.

**Riskiest part.** Credibility of the load model: there is no public per-train load data (I found no hourly boarding figures; MRVC's survey is not accessible, SEARCH-ONLY). A sharp judge will ask "where did the demand come from?". Answer honestly: calibrated to the public aggregates, with a sensitivity band, and designed to accept an RTI/MRVC load file. Kill criterion: if by hour 10 the optimiser output is not stable under +/-20% demand-profile changes (recommendations flip), downgrade to illustrative and consider switching to Idea 2.

**Why innovative.** Demand-side crowd management as self-serve tooling for employers; every other Mumbai transit app serves the rider after the damage is done. Modest, not breakthrough: the optimiser is simple.

**Harsh self-score.** Impact 23/30 (severe, verified, huge scale, policy lever real; but the effect is modelled and adoption by employers is the 46-of-800 problem). Build 19/25 (clean serverless on AWS, real services used with fallbacks; none of it deep). Innovation 17/25 (new angle, simple maths). Demo 14/20 (strong hook and emotion; the "before/after" is a simulation and judges may discount it). **Total about 73.**

---

## IDEA 2: Sunai, live captions and "what do I do now" cards for station announcements

**Pitch.** Hold your phone up in a Mumbai local station: noisy Hindi/Marathi/English PA announcements become clean captions in your language, with the key action extracted ("Platform changed: Kalyan fast, now platform 3") and a vibrate alert, built for deaf/hard-of-hearing riders and the many riders who do not read the PA's language.

**Evidence.** Platform-change confusion is a known crowd-safety trigger: after the Feb 2025 New Delhi station stampede (18 dead), police cited confusion over two similarly named Prayagraj trains and announcements were reviewed; cause is contested and nothing found says announcements were unclear or inaccessible (SEARCH-ONLY). Railways launched an AI sign-language avatar on LED screens at Badshahnagar, Platform 1 only, English and Hindi, trial stage, no mobile app, no Mumbai (OPENED https://disabilityinsider.com/2026/07/08/technology/indian-railways-launches-ai-powered-sign-language-announcement-system/, 8 Jul 2026). Size of the hearing-impaired population is UNVERIFIED (Census 2011 figure of about 5 million is from memory); no Mumbai-specific rider count. Weak evidence base; the pain is intuitive, not measured.

**Incumbents and gap.** Soniox app markets Hindi/Marathi captions and mentions stations (SEARCH-ONLY, vendor marketing). Google Live Transcribe exists generally (UNVERIFIED on Indian PA). Railways' ISL screens are fixed, single-station. Gap: no one tunes recognition to Mumbai station vocabulary, extracts a structured action, and translates, and nobody publishes accuracy on real station audio.

**Demo.** (1) Play a real recording from Kanjurmarg/Dadar (the team records 20-30 clips in one trip). (2) Raw Transcribe output vs ours side by side. (3) Captions in Marathi, Hindi, English with an alert card. (4) The metric slide: word-error rate and action-extraction accuracy on N real clips, before vs after station-name vocabulary and constrained correction. (5) The story of a first-time commuter or deaf rider.

**AWS.** Transcribe: hi-IN batch+streaming, mr-IN batch+streaming* (not available in a few regions such as Tokyo, Malaysia, Thailand, Cape Town), custom vocabulary supported (OPENED https://docs.aws.amazon.com/transcribe/latest/dg/supported-languages.html); streaming $0.01/min, batch $0.006/min, 60 free min/month for 12 months (OPENED https://aws.amazon.com/transcribe/pricing/; US East figures). Translate for 3 languages; Bedrock for the action card with output constrained to a fixed station list; API Gateway WebSocket or simple upload + Lambda; S3, DynamoDB, CloudFront. Fallback: pre-transcribed clips cached in DynamoDB so the demo never depends on live noisy audio.

**MVP.** IN: clip upload and live mic in browser, station vocabulary file (about 60 stations), action extraction, 3-language captions, WER table. OUT: native app, offline mode, background listening.

**Riskiest part.** Transcribe accuracy on loud, reverberant PA audio in Marathi. Kill criterion: median WER above 40% on the team's real clips after custom vocabulary, then the demo is misleading; drop.

**Why innovative.** A memorable, tangible demo (real noisy audio becomes text) and an honest accuracy benchmark nobody has published. Innovation is capped because captioning itself is a standard capability.

**Harsh self-score.** Impact 17/30 (intuitive need, thin evidence and sizing, niche). Build 19/25. Innovation 18/25. Demo 15/20. **Total about 69.**

---

## IDEA 3: Deposit Kavach, the tenant's evidence locker for PG and rental deposits

**Pitch.** A student-built locker: at move-in, scan the agreement (Textract + clause flags), photograph the room (Rekognition labels, timestamped, write-once S3), record the deposit terms; at move-out, one tap builds an itemised dispute pack and a demand notice.

**Evidence.** Mostly anecdotal. Guidance exists on what evidence wins: dated move-in/move-out photos, agreement, receipts, itemised deductions, demand notice with a 7-15 day window, then National Consumer Helpline 1915, then District Commission via e-Jagriti; the guide says PG disputes can be challenged as "deficiency in service" and gives no statistics (OPENED https://righttoinformation.wiki/practical-guides/pg-coliving-security-deposit-not-returned-refund-guide). Fake-agent deposit frauds in Mumbai (Kashimira, 2024: four victims, about Rs 47 lakh; OPENED FPJ amp) are a different problem (upfront fraud). No Powai/IITB-specific evidence found (SEARCH-ONLY). Maharashtra has no statutory deposit cap under the Rent Control Act 1999, and sources conflict on whether the Model Tenancy Act's 2-month cap applies; treat the legal position as UNVERIFIED and avoid stating it.

**Incumbents and gap.** NoBroker, Housing.com, Square Yards publish checklists and sell agreements; managed platforms (Stanza, Zolo, Colive) hold deposits themselves (SEARCH-ONLY). I found no student-targeted evidence locker with tamper-evident timestamps (SEARCH-ONLY). Gap is real but small, and "rights letter generator" is a pattern the judges may already have seen (the AWS Builder Center MSME interest calculator, per the earlier final judgement).

**Demo.** Move-in walkthrough with photos, auto room inventory, agreement clause flags; fast-forward to move-out: landlord claims Rs 8,000 "wall damage"; locker shows the same photo from move-in; dispute pack and Marathi/Hindi notice generated.

**AWS.** S3 with Object Lock (compliance mode) + SHA-256 timestamps; Rekognition DetectLabels/Moderation; Textract AnalyzeDocument; Bedrock for clause flagging and notice drafting (deterministic checklist fallback); Translate; DynamoDB; Cognito; Lambda/API Gateway/CloudFront. Verify Textract/Rekognition regional availability and cost before building (not checked).

**MVP and risk.** IN: three flows above, English plus one regional language. OUT: payments, landlord side, e-sign. Riskiest: a legal overclaim, and a before/after metric that can only be illustrative. Kill criterion: if the team cannot cite one primary legal source for the dispute path by hour 6, ship as an evidence locker only.

**Harsh self-score.** Impact 19/30 (broad student and migrant pain, but no hard prevalence data). Build 20/25. Innovation 15/25 (known pattern). Demo 14/20. **Total about 68.**

---

## Ranking and pick

| # | Idea | Impact | Build | Innov | Demo | Total |
|---|---|---|---|---|---|---|
| 1 | StaggerSlot | 23 | 19 | 17 | 14 | **73** |
| 2 | Sunai | 17 | 19 | 18 | 15 | 69 |
| 3 | Deposit Kavach | 19 | 20 | 15 | 14 | 68 |

**Single best pick: StaggerSlot.** It has the strongest verified problem (deaths, 62 lakh daily riders), a live policy gap that can be quoted with exact numbers (46 of 800 offices; 12-member state committee with no tooling), and every AWS service in it has a safe fallback. Its weakness is plain: the load model is not measured data. Be upfront about that on stage and the weakness becomes a credibility asset. Do not present modelled percentages as measured outcomes.

Possible upgrade toward 78-80, if time allows: add a 2-minute "how crowded was your train today" pulse input on the demo page and show any real responses collected from IITB commuters by submission, labelled n=small.
