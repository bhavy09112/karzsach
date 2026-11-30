# Round 4, Inventor 3: Participatory / network-effect systems that generate their own data

Date: 29 Nov 2026. Deadline 30 Nov 23:59 IST. Tags: OPENED(url) = page read this session; SEARCH-ONLY = search snippet only; UNVERIFIED = from general knowledge or not found.

## 0. Honest headline
- Two ideas survive. Neither honestly reaches 90. My strict scores are 78 (Chakkar Meter) and 75 (Kitni Line). I do not think a 1.5-day build can honestly claim 90, because Bharat Impact (30) needs adoption evidence a team cannot produce in 36 hours. Section 5 lists exactly what would be needed.
- What this method does fix: the weakness of rounds 1-3 (modelled, unmeasured impact). Both ideas produce a real number from real people (the team's WhatsApp network before the deadline, the judges and audience on 17 Dec), and the dashboard moves within seconds of a tap.
- Lessons I designed around (IPaidABribe and Sminq are the only ones I checked; the rest is UNVERIFIED general knowledge about Waze, Swachhata, Google contributions):
  1. IPaidABribe (Janaagraha, 2010): about 14,300 reports across 453 cities at one point, millions of visitors, but funders pulled out and a former team member wrote that the database was never fully analysed. SEARCH-ONLY (ideasforindia, newsgram, LSE blog). Lesson: venting boards decay unless the output is useful to the NEXT person. So both ideas give the contributor a useful output in the same screen (give-to-get).
  2. Sminq "World's Places - Live Now": crowd-driven live status of 22,000 places in 128 cities including government offices, 50,000+ users in 4 months, 2018. OPENED(https://www.thenewsminute.com/atom/app-disrupting-india-s-real-time-update-space-making-world-s-places-live-87674). Lesson: generic "wait time for any place" was tried and did not become a habit. So I narrow to (a) a measured quantity nobody tracks (trips and surprise documents) and (b) events where everyone is physically present (cold start solved by a QR at the gate).
  3. Cold start recipe used in both: seed from an official baseline, start where the contributors already are (college WhatsApp groups, the demo room), show value before asking for more, publish a statistic only when n >= 5 (median plus IQR, not mean), otherwise show "not enough reports yet".

## 1. Step 1: eight raw concepts, and what happened to each

| # | Concept (2 lines) | Fate |
|---|---|---|
| 1 | **Chakkar Meter.** Crowd-measure trips, days and "sent back for X" reasons for every government service per district; compare with the statutory/charter timeline; auto-write a "carry this" checklist from what people were actually asked for. | SURVIVES, deep-dive A. |
| 2 | **Kitni Line.** QR at every gate, water point, toilet, food counter of a mass event or campus mess; one-tap line length; live "use gate 4, 11 min instead of 38"; organiser alert on a spike. | SURVIVES, deep-dive B. |
| 3 | **Ilaaj Ka Bhav.** Crowd-reported "what I actually paid" for diagnostic tests and procedures vs CGHS rates. Out-of-pocket is 39.4% of total health expenditure (NHA 2021-22, SEARCH-ONLY, PIB/Health Ministry). | DIED, kept as fallback. My search found no Indian crowd platform, but also no price-variance evidence I could open (only aggregator and insurer pages). Cells (test x city) stay empty for weeks, hospitals can claim defamation, health-adjacent privacy. SC warned in Feb 2024 it may apply CGHS rates if the Centre does not notify standard rates (SEARCH-ONLY, LiveLaw/BusinessToday) and a 2026 LiveLaw item shows the rule is still being litigated, so the "why now" is good but the data cannot be built in 36 hours. |
| 4 | **Bijli-Pani ledger.** One tap when power or water goes and comes back, clustered by locality, compared with discom claims. | DIED. Needs persistent, always-on presence; judges cannot contribute from the room (nobody's power is out); empty map at demo; compensation-claim angle repeats the rights-letter pattern already saturated. |
| 5 | **Campus mess/hostel scorecards scaled to every campus.** | DIED. Not "majority"; campus food-rating apps are numerous (UNVERIFIED, none searched); a rating is an opinion, not a measurement; Impact would score about 12-15. |
| 6 | **Transit crowding and women's lit-route reports.** | DIED. m-Indicator, Google Maps transit, Chalo, Safetipin already own these (UNVERIFIED, not searched this round; round-3 StaggerSlot file already covered Mumbai commute). Contributors cannot verify a route from a seat. |
| 7 | **Official-dashboard auditor (Har Ghar Jal taps, ration shop open/stock) vs ground truth.** | DIED. Right idea (crowd vs official), wrong contributors: rural beneficiaries are not in the room or the team's network, so the demo would be fake data. Folded into idea 1, which audits official timelines. |
| 8 | **Hostel fever/food-poisoning outbreak map.** | DIED. Demo data would be staged; health-symptom privacy (DPDP); official IDSP exists (UNVERIFIED). A scam-number radar was also rejected as saturated (round-3 file lists phishing/scam detectors as saturated). |

## 2. Step 2 kill filters applied to survivors
- Incumbent: none found that crowd-measures trips/surprise documents (A); public gate-level wait crowd-reporting at events not found, only institutional CCTV/AI (B).
- Cold start: A uses retrospective reports (everyone has a recent errand), so the room can contribute instantly. B uses presence, so the room is the venue.
- Spam/trust: median + n>=5 gating, per-device rate limits, no free text visible without moderation, no officer or shop names (kills defamation and the IPaidABribe "bribe board" trap).
- Privacy: no login, no phone number, no precise GPS, district-level only (A); venue-level station only (B). A short consent line on the form.
- Finishing risk: both are one form, one write path, one live dashboard. No OCR, no paid-plan service on the critical path.

---

## 3. DEEP-DIVE A: CHAKKAR METER (चक्कर मीटर)

### 3.1 One-line pitch
Every Indian pays a tax that no budget counts: the repeat trips to a government office. Chakkar Meter lets people report their last errand in 40 seconds, measures trips, days and the surprise documents office by office against the official timeline, and hands the next person a checklist of what offices actually ask for.

### 3.2 Evidence and scale
- Statutory promise exists: Right to Services laws now in about 22 States/UTs (Wikipedia via search, SEARCH-ONLY; older counts 8 to 20 depending on year). Maharashtra example: CAG audit found 28 departments notified 506 services by March 2021 and 57% of services were notified late (SEARCH-ONLY, cag.gov.in Report 1 of 2023). Time limits are district-notified and sources disagree (income certificate 15 days in Latur and Anantam list; caste certificate 15, 21 or 45 days depending on source), which is itself the point: citizens cannot know the rule, and nobody measures reality. SEARCH-ONLY.
- Repeat trips are real but unmeasured nationally. World Bank Bihar survey (500+ residents, 33 local governments): over four-fifths of residents of local governments with temporary offices made two or more visits; more visits meant higher transaction cost. OPENED(https://blogs.worldbank.org/en/endpovertyinsouthasia/india-building-trust-local-governance-institutions-bihar-s-villages). Jharkhand survey (IndiaSpend): 55% of service-centre users spent more time than anticipated. SEARCH-ONLY. Indus Action 2026 "Admin Burden" report measures visits as part of time cost for welfare access. SEARCH-ONLY (PDF unreadable via fetch).
- I found NO national statistic on trips per service. State this on stage as the reason the meter exists ("we looked for this number and it does not exist"). SEARCH-ONLY for the absence.
- Who: anyone who has applied for a driving licence, caste/income/domicile certificate, Aadhaar update, passport, scholarship or ration card. In a student network this is nearly everyone.

### 3.3 Incumbents and the gap
Searched: "crowdsourced wait time government office India", "IPaidABribe lessons", "Google Maps wait time government office India", "LocalCircles visits survey".
- IPaidABribe: bribe reports; output is a name-and-shame archive, not a checklist (SEARCH-ONLY).
- Sminq World's Places: generic live status incl. government offices, 2018 (OPENED above). Not trips, not documents, not benchmarked to law.
- Aaple Sarkar and state RTS portals: track an application you already filed; do not publish the realised delay or the unwritten document demands (SEARCH-ONLY).
- Queue-management vendors (Qwaiting, Qminder, Skiplino) sell token systems to offices (SEARCH-ONLY).
- MEA publishes static average waiting time per Passport Seva Kendra (SEARCH-ONLY).
- Google Maps popular times: my search could not confirm any wait-time feature for Indian government offices; I believe popular-times bars exist for many offices. UNVERIFIED, test on three Pune/Mumbai offices before claiming "nobody".
- Gap: (1) trips and time per SERVICE, not per place; (2) "what they asked for that was not on the list" as structured data; (3) realised vs statutory gap per district. Wording rule: say "first neutral crowd measurement of trips and surprise documents", never "first complaint tool".

### 3.4 3-minute demo, beat by beat
- 0:00-0:20 Hook. "Raise your hand if you went back to a government office a second time for one missing paper." (Hands up. This works in any room of Indians.) "Nobody counts those trips. Today we count them."
- 0:20-0:45 Problem in two numbers: the law promises 15 days (income certificate, Maharashtra list); World Bank found four in five people in the surveyed Bihar offices made 2+ visits. "We looked for the national number. There is none."
- 0:45-1:30 LIVE AUDIENCE MOMENT. QR on screen. Judges and audience open the form on their phones, pick the last service they used, district, trips, days, what they were sent back for. Dashboard counter and India bubble map update in 1-3 seconds via a subscription (AppSync). A big running counter: "This room has lost 412 hours across 11 states." A pre-reveal guess ("how many trips for a driving licence?" by show of hands) then the crowd median: the "expectation gap".
- 1:30-2:15 Product moment. Open "Caste certificate, Pune": official 15 days (with source link), crowd median X days, average Y trips, top three "sent back for" reasons with percentages, best day/time band. One tap generates a Hindi/Marathi/English "carry these" checklist with Polly voice and a WhatsApp share link. Where n < 5 the card says "only 3 reports so far, here is the official list" (honest fallback).
- 2:15-2:45 Measured impact (all computed from real submissions, labelled): (a) N reports from M districts by recording time; (b) hours lost per report; (c) backtest: build the checklist from 70% of reports, test on the held-out 30%: "the top-5 checklist would have covered X% of the reasons people were sent back" (the number to quote, it is real and reproducible); (d) trips avoidable = share of return trips whose reason is in the checklist, multiplied by respondents' own reported cost per trip.
- 2:45-3:00 One-line architecture, the open dataset link, and the ask: "pin your district's office to the next person".
- Before/after honesty: a true before/after (people with vs without checklist) cannot be run in 1.5 days. The honest substitutes are the expectation gap (guess vs reality) and the backtest coverage. Say so.

### 3.5 AWS architecture (region and cost)
- Region: a new India-address account is mapped to ap-southeast-2 (Sydney) and cannot be changed without advanced sign-up. OPENED(https://docs.aws.amazon.com/accounts/latest/reference/project-regions.md). Latency from India about 100-150 ms is fine for a form.
- Free Tier list includes API Gateway, Lambda, DynamoDB, AppSync, Cognito, Location Service, Rekognition, Bedrock, Athena, Polly, SES, SNS, EventBridge, CloudFront, Amplify, S3. Kinesis, Transcribe, Translate, Textract, End User Messaging SMS need the Paid Plan; Comprehend is in neither list; WAF is available only in us-east-1 and cannot front CloudFront in the new experience. OPENED(https://docs.aws.amazon.com/accounts/latest/reference/supported-services-sign-up-new.md).
- Services and why:
  - S3 + CloudFront: static React/HTML app and the public open-data CSV.
  - API Gateway (REST) + Lambda: POST /report with validation, throttling and usage plan (stands in for WAF, which is unavailable). Lambda in Python or Node.
  - Cognito identity pool (unauthenticated identities): gives each device a signed identity for per-device dedupe and rate limits without a login.
  - DynamoDB: reports table (pk=service#district, sk=timestamp+device hash) and an aggregates table with histogram buckets (trips 1..6+, days in buckets) so the median is computable without scans. DynamoDB Streams to Lambda updates aggregates atomically.
  - AppSync (GraphQL subscriptions): pushes the aggregate delta to every open dashboard in about a second. Free tier: 250k queries, 250k real-time updates, 600k connection-minutes for 12 months; then $2.00 per million real-time updates. OPENED(https://aws.amazon.com/appsync/pricing/). A 200-person room is far inside this.
  - Amazon Location Service: India map for the bubble layer (MapLibre). Free-tier access is listed; I did not confirm current per-tile prices (SEARCH-ONLY). Fallback: static SVG map of districts.
  - Bedrock (Claude Haiku-class): offline, off the critical path. Clusters free-text "sent back for" into reason chips, flags names/abuse for moderation. Cached output plus a keyword blocklist is the fallback if throttled (rate-limit failure is a known hackathon killer, see r3_hunter_5).
  - S3 + Athena: nightly JSONL export of reports; Athena query is the evidence for the backtest and powers the open dataset. Shows an analytics layer, not only CRUD.
  - Polly (hi-IN, en-IN only among Indian languages; OPENED in r3_hunter_5): reads the checklist aloud. Marathi/Tamil etc. by static pre-translated text only.
  - CloudWatch: dashboards and alarms on write errors.
- Cost: all inside Free Tier for a few thousand reports; the $200 new-customer credit noted on the AWS Location pricing page (SEARCH-ONLY) is the buffer. Set an AWS Budgets alert at Rs 500.
- Fallbacks: AppSync down: API Gateway polling every 3 s; Location blocked: SVG map; Bedrock throttled: precomputed chips; account on Free Plan blocks something: none on the critical path.

### 3.6 1.5-day MVP scope
IN: 3-screen mobile form (service from 15 presets, state and district from a static list, trips, days, hours waited last visit, outcome, multi-select reason chips, optional 140-char note that is hidden until moderated); aggregates and live dashboard; service card with official-vs-crowd and checklist; seed official timelines for 6-8 services with source links (Maharashtra RTS income/domicile/caste, driving licence, passport, Aadhaar update, scholarship); English + Hindi UI; open CSV; Athena backtest; consent line; README/brief.
OUT: login, officer or office names, bribery, photos, OCR, SMS, native app, ML ranking, Marathi voice, state-wide coverage claims.
Team of 4 (hour 0-36):
- P1 Backend: CDK/SAM, API Gateway + Lambda + DynamoDB + Streams + Cognito, throttling, export to S3 (hours 0-14), then Athena backtest query (14-24).
- P2 Realtime front-end: dashboard, AppSync subscription, map/bubbles, live counter, big-screen mode (0-24).
- P3 Data and outreach: seed official timelines with source URLs, chip taxonomy, post to 20+ college/hostel WhatsApp groups at hour 2 and again at hour 20, target 300+ real reports across 15+ districts, clean outliers, compute the numbers (0-36).
- P4 Form UX and storytelling: Hindi/English copy, checklist generator, moderation (Bedrock + blocklist), Idea Brief, Build Summary, 3-minute video script and recording (0-36).
Cut order if late: Location map, then Bedrock chips, then Hindi voice.

### 3.7 Why innovative
1. Measures a quantity nobody measures: repeat trips. 2. Turns undocumented, tribal knowledge ("the clerk wants an affidavit on Rs 100 stamp paper") into structured public data and a checklist. 3. Benchmarks reality against statutory timelines per district. 4. Backtestable (held-out coverage), which is rare for civic crowd apps. 5. Designed against the IPaidABribe failure mode: useful output to the next person, no naming.

### 3.8 Harsh self-score
| Criterion | Score | Why |
|---|---|---|
| Bharat Impact /30 | 22 | Universal pain, clear unmeasured gap, real data from real people. Sample is students and WhatsApp, not the rural poor; per-district cells will be thin; no proven trips saved. |
| Working AWS Build /25 | 21 | Live, interactive, 8-9 services each with a reason, realtime push, analytics. Not 24-25 because there is no scale test and Location/Bedrock are decoration if cut. |
| Innovation /25 | 19 | New measure and new data layer; but crowd review of offices is a known pattern (Sminq, IPaidABribe). |
| Demo /20 | 16 | Hands-up opener plus live counter is strong; risk of an empty map in the recorded video if reports are few. |
| **Total** | **78** | |

What 90+ needs (honestly): 1,000+ real reports across 25+ districts with at least 10 districts at n>=10; one named pilot (a CSC, ward office or university registrar) where a checklist was handed out and trips were counted before and after; an official statutory baseline verified from gazettes for every seeded service; a real person quote from someone who avoided a trip. None is achievable by 23:59 tomorrow except partial coverage, so keep the claim at "measured, with the limits shown".

---

## 4. DEEP-DIVE B: KITNI LINE? (कितनी लाइन?)

### 4.1 One-line pitch
A QR code on every gate, water point, toilet and food counter turns the crowd itself into the sensor: one tap reports the line, and everyone in the venue sees which gate is 11 minutes and which is 38, while organisers get an instant alert when many people flag the same place.

### 4.2 Evidence and scale
- Crowd crush deaths in 2025: Tirupati token queue, 8 Jan, six dead; New Delhi railway station, 15 Feb, 18 dead; Maha Kumbh, 29 Jan, official toll 37 vs BBC Hindi count of at least 82 across four stampedes; Puri Rath Yatra, Goa Lairai jatra, Kasibugga and others. Roundups sum to over 100-120 deaths in major 2025 stampedes. SEARCH-ONLY (Free Press Journal, Outlook, WION, Deccan Herald, ThePrint lists). The gap between official and independent counts shows even the count is unreliable.
- Scale of gatherings: Maha Kumbh managed with about 2,750 CCTV cameras, about 250 AI-enabled, and a vendor AI platform (Echelon Edge) covering a claimed 660 million people. SEARCH-ONLY, vendor-reported. Techfest itself has been cited at 1.5 to 1.75 lakh footfall (SEARCH-ONLY, year unclear), so the finals venue is a legitimate pilot site.
- Honest limits: I have no evidence that crowd-reported lines prevent crushes. Claim only wait transparency and load balancing, and an extra signal for organisers.

### 4.3 Incumbents and gap
- Institutional AI/CCTV command centres (Kumbh) and an announced UP Kumbh app with "real-time crowd density" claims (pre-event descriptions only, SEARCH-ONLY). They are organiser-side; the person in the line sees nothing.
- Google Maps popular times and live traffic: place-level, not gate-level, not minutes.
- Event apps (Techfest app etc.): schedules and maps, UNVERIFIED for live queues.
- Gap: a public, gate-level, crowd-sourced wait that works with no sensors and no organiser integration. Search found no public product doing this; absence of evidence only.

### 4.4 3-minute demo, beat by beat
- 0:00-0:25 Hook with the 2025 numbers and the official-vs-BBC toll gap. "Fix the count of people AND the line they stand in."
- 0:25-0:50 The idea: you are the sensor; tap once, get the answer.
- 0:50-1:50 LIVE AUDIENCE MOMENT. Posters with QR on the room's doors, the water cooler, the tea counter and the registration table (real stations in the finals hall). Audience taps "short / medium / long / blocked". Station tiles change colour within seconds, estimated minutes appear, a recommendation "use door B, about 9 min less" updates. A teammate with a stopwatch at one station reads the true wait; the screen shows crowd estimate vs stopwatch.
- 1:50-2:20 Organiser view: three "crowded" flags on one station within two minutes raise an alert (SNS to a phone on stage) and a Polly Hindi announcement text. Reports expire after 10 minutes (DynamoDB TTL) so the board is always fresh.
- 2:20-2:50 Impact metric (real): from the team's own campus pilot (hostel mess at dinner, or a college event on 30 Nov): median wait with vs without live suggestions on two successive evenings, and the crowd-estimate error vs stopwatch (mean absolute error in minutes). Plus mass-event stakes.
- 2:50-3:00 "Any event, no hardware, one poster." 
- Honest before/after: the mess pilot needs about 100 diners on both days to mean anything; if the team cannot get that, report only the estimate-vs-stopwatch error.

### 4.5 AWS architecture
- Region ap-southeast-2 (same source as A).
- API Gateway WebSocket or AppSync subscriptions (both on the Free Tier list): fan-out of station state. Lambda: ingest and compute rolling estimate (weighted median of last 10 minutes, newest first, outliers trimmed). DynamoDB with TTL: ephemeral reports (this is the right use of TTL, freshness is the product). EventBridge Scheduler: recompute and decay every 30 s. SNS: organiser alert on threshold. Polly (hi-IN/en-IN): announcement audio. S3 + CloudFront: PWA and QR posters (generated by a Lambda, PNG to S3). Amazon Location Service: venue map overlay (outdoor), SVG floor plan for indoor (Location is not indoor). Athena over S3 logs: post-event heatmap report for organisers. Kinesis is Paid-Plan only, so do not use it.
- Cost: inside Free Tier. Fallback to polling if WebSocket fails.

### 4.6 1.5-day MVP scope and split
IN: station registry (JSON), QR per station, one-tap report (4 levels plus "very crowded" flag), rolling estimate, live board, organiser page with threshold alert, TTL expiry, anti-spam (one report per device per station per 2 minutes, outlier trim), Hindi/English, mess pilot.
OUT: indoor positioning, GPS verification, accounts, photos, stampede prediction, official integration, public panic messaging.
Team: P1 backend and TTL/aggregation; P2 realtime board and organiser dashboard; P3 pilot logistics (mess, stopwatch, poster printing, data collection) and metrics; P4 UX, copy, brief and video.

### 4.7 Why innovative
Turns every attendee into a sensor with zero hardware; ephemeral by design (privacy and freshness); the live demo is itself the pilot because the finals hall is the venue.

### 4.8 Harsh self-score
| Criterion | Score | Why |
|---|---|---|
| Bharat Impact /30 | 20 | Strong stakes, but no evidence it reduces harm; pilot tiny; claims must be limited to wait time. |
| Working AWS Build /25 | 21 | Realtime + TTL + alert + voice is a natural serverless story. |
| Innovation /25 | 17 | Waze-for-queues is an easy analogy and similar ideas exist outside India (UNVERIFIED). |
| Demo /20 | 17 | Best live-room moment of any idea; recorded video lacks a crowd. |
| **Total** | **75** | |

What 90+ needs: a real event of 5,000+ people with organiser buy-in, a measured reduction in median wait, and a safety partner (police or event cell) validating the alert. Not possible by tomorrow. Risk: false-alarm abuse; mitigate by gating alerts on k independent devices and never publishing "crush risk" to the public.

---

## 5. Why nothing here honestly scores 90, and what moves the needle
1. Impact is capped by evidence you cannot create in 36 hours. Participation gives the best honest number available (real n, real cities), but a 20-30 point impact score needs outcomes (trips avoided), not reports.
2. Cheapest way to add 4-6 points: one real pilot with an institutional partner before 23:59 tomorrow (a CSC, a college registrar for certificates, the campus mess) and report the before/after exactly as measured, including that it is small.
3. Demo: record the video with at least 150 real reports on screen. An empty map costs more points than any missing feature, so the outreach task (P3) is the most important job in the plan.

## 6. Best pick
**Chakkar Meter (A).** It beats B on Impact reach (almost every adult has a trips story), has a real measurable (reports, hours lost, backtest coverage), and its contributors do not need to be present in a venue, so the recorded video can show real data. Reuse B's AppSync-plus-TTL live-board pattern for A's dashboard if time allows. Choose B only if the team can run a real campus-mess pilot on 30 Nov with 100+ participants.

## Sources (tags as above)
- OPENED https://docs.aws.amazon.com/accounts/latest/reference/supported-services-sign-up-new.md
- OPENED https://docs.aws.amazon.com/accounts/latest/reference/project-regions.md
- OPENED https://aws.amazon.com/appsync/pricing/
- OPENED https://www.thenewsminute.com/atom/app-disrupting-india-s-real-time-update-space-making-world-s-places-live-87674
- OPENED https://blogs.worldbank.org/en/endpovertyinsouthasia/india-building-trust-local-governance-institutions-bihar-s-villages
- SEARCH-ONLY CAG Report 1 of 2023 (https://cag.gov.in/uploads/download_audit_report/2023/Report-No.-1-of-2023-PA-on-DPS-English-hyperlimked-0642151c79caa69.45874680.pdf); Latur/Chanda/Ahmednagar district RTS lists; Wikipedia Right to Public Services legislation; IndiaSpend Jharkhand survey; ideasforindia and LSE blog on IPaidABribe; stampede roundups (freepressjournal, outlookindia, deccanherald, theprint); telecomtalk/cxotoday on Echelon Edge Kumbh; livelaw/businesstoday on SC and CGHS rates; PIB NHA 2021-22.
