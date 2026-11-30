# Fable final pick: Campus to Cloud (Techfest IIT Bombay, AWS)

Written 29 Nov 2026. Deadline 30 Nov 2026 23:59 IST. Weights: Bharat Impact 30, Working AWS Build 25, Innovation 25, Demo and Storytelling 20.
Tags: OPENED(url) = I fetched and read the page this session. SEARCH-ONLY = I saw it only in search results. UNVERIFIED = my own knowledge or not confirmed. I read the brief, final_judgement_r4.md in full, and the raw-concept and kill lists in rounds 1 to 4 so this does not repeat dead ends.

---

## 0. Verdict

**Pick: METER SACH (मीटर सच, "the meter's truth"). Your phone camera becomes an electricity-meter tester.** Point the phone at the blinking LED on any Indian electricity meter (smart or electronic). The app reads the meter's pulse constant from a photo of the nameplate (Amazon Rekognition), talks the household through three 3-to-5-minute tests in Hindi or English (Amazon Polly), and counts the LED blinks live in the browser:
1. **Khali Ghar (empty house):** everything off. Does the meter still record? It then separates *meter creep or a fault before your MCB* from *leakage or a forgotten load in your own wiring*.
2. **Jaana-pehchaana load (known load):** one resistive appliance such as a kettle or iron. Is the meter grossly fast?
3. **Kaun kitna khaata hai (who eats how much):** each appliance alone, giving watts and rupees a month. This explains most "my bill doubled" cases.

It then produces a dated evidence pack that cites the consumer's legal right to a check meter, and adds the anonymised result to a public **Meter Sach Index**: the first citizen-run dataset of Indian meter tests that we could find.

**Honest score: about 82/100** (range 76 to 86). Impact 24, Build 21, Innovation 19, Demo 18.
- **It does not honestly reach 90.** That would take outcome evidence: real households whose disputes were settled, or a discom or RWA using it. It would also take more novelty than "the phone-camera LED counting method exists abroad; we built the Indian dispute workflow and dataset around it".
- **The single addition that would raise it most** is a measured field dataset made by the team: at least 25 real meters tested across homes, hostels and friends' families, plus a validation table of phone versus reference meter. This alone moves Impact from about 24 to 26 and Demo to about 19, for about 85 to 86.

**Why it beats every earlier finalist:**
- **Reach.** Nal Sakshi (about 81) is for tank owners. Every household has an electricity meter.
- **Why now.** It is hotter, current national news:
  - 7.24 crore smart meters were installed by 30 June 2026, with 19.79 crore consumer meters sanctioned.
  - The UP Chief Minister ordered a probe into smart-meter overbilling in April 2026, and UP suspended meter replacement and turned prepaid off in May 2026.
  - Aaj Tak told readers in October 2026 to judge their meter by watching the red LED blink.
- **Lower risk.** There is no firmware: the sensor is the phone the user already owns.
- **Its own evidence.** The system generates evidence during the demo: a judge plugs in a kettle, and the phone beeps on every blink and gives a verdict.

---

## 1. Longlist (30 concepts) and one-line fates

Fates: KILLED (reason), FOLDED (merged into another idea), DEEP-DIVE.

| # | Concept | Fate |
|---|---|---|
| 1 | **Meter Sach**: phone camera counts meter LED pulses; creep, known-load and appliance tests; evidence pack; public index | **DEEP-DIVE A, THE PICK** |
| 2 | **Do Sau Ki Seema**: weekly meter-reading photo, forecast against free-unit cliffs (Telangana 200 units, where 201 units means paying the whole bill) | **DEEP-DIVE B**; folded into the pick as a stretch |
| 3 | **Nal Sakshi** (ESP32 tank-arrival witness, from round 4) | **DEEP-DIVE C** (benchmark). About 81 if the hardware works, about 70 if not |
| 4 | Auto-rickshaw "Meter Sach" (GPS trip distance vs legal fare card, crowd list of tampered meters) | KILLED. m-Indicator and fare-calculator apps cover the calculation (UNVERIFIED in depth); cannot be demoed on stage; city-specific |
| 5 | Petrol pump short-delivery check (5-litre measure right) | KILLED. A phone cannot measure fuel; it becomes a rights-letter tool (saturated pattern) |
| 6 | Kirana weighing-scale honesty check | KILLED. A phone cannot weigh; Legal Metrology complaint apps exist (UNVERIFIED) |
| 7 | Milk adulteration test with phone colour reading of FSSAI DART kit results | KILLED. Chemical kit needed, safety claims are dangerous, demo would be staged |
| 8 | Prescription handwriting reader for pharmacists | KILLED. LLM/OCR on the critical path, patient-safety liability; the medicine lane is saturated |
| 9 | Smart-meter prepaid balance runway alert | KILLED. Discom apps already show balance; UP switched prepaid off in May 2026 (OPENED, Business Today) |
| 10 | Power-cut ledger (Bijli Sakshi) | KILLED in r4 (Prayas ESMI incumbent; metros rarely see outages) |
| 11 | Electoral-roll name check during SIR | KILLED. ECI portal is the incumbent; politically sensitive |
| 12 | Aadhaar-bank seeding (NPCI mapper) check for DBT | KILLED. UIDAI and banks provide the check; rules lookup |
| 13 | Call-drop and network-quality crowd map | KILLED. TRAI MySpeed and call-drop apps exist (UNVERIFIED) |
| 14 | Hearing screening by phone for elderly people | KILLED. hearWHO and other incumbents (UNVERIFIED); medical claims |
| 15 | Anaemia from eyelid photo | KILLED. Medical machine learning in 1.5 days is not credible |
| 16 | Hostel mess food-waste photo meter | KILLED. Campus-only; Impact too low |
| 17 | Classroom CO2 / ventilation sensor | KILLED. Hardware, unclear action, small reach |
| 18 | Mumbai local train crowd/coach position | KILLED in r3 (Yatri, m-Indicator) |
| 19 | Office-hour staggering optimiser (StaggerSlot) | KILLED in r3 (modelled impact only, about 73) |
| 20 | Street-light outage night photo map | KILLED. Pothole-style municipal-app incumbents |
| 21 | Fake job / overseas job offer agent (Pravasi Kavach) | Benchmarked at about 76 in r4; narrower audience |
| 22 | Ration voice check-in (Raashan Bol) | Benchmarked at about 74 in r4; old shortfall data |
| 23 | Bank claims, gold-loan papers, failed UPI rights clocks | KILLED in r1-r2 (rights-letter pattern caps Innovation) |
| 24 | Appliance energy-label truth check (star label vs measured watts via meter LED) | FOLDED into the pick's Test 3 |
| 25 | Inverter/UPS battery standby-loss tester (via the meter LED) | FOLDED into the pick's Test 1 as a "hidden load" finding |
| 26 | Rooftop-solar net-meter export check (export LED) | KILLED for MVP (few users; export LED behaviour varies). Listed as a scale path |
| 27 | Neighbour tapping your neutral or supply (meter records with your MCB off) | FOLDED into the pick's Test 1 decision tree |
| 28 | Water-meter pulse/dial reader for society water bills | KILLED. Few Indian homes have individual water meters |
| 29 | Government-office trip counter (Chakkar Meter) | Benchmarked at about 72 in r4 (cold-start map) |
| 30 | Public-data "promise vs delivery" tracker for RDSS smart-meter rollout by state | KILLED as a standalone (dashboard, no user action); its numbers feed the pick's story |

---

## 2. Deep-dives of the top 3

### A. METER SACH (the pick): evidence, incumbents, free tier, score

**Problem evidence and scale**
- **Scale.** 7.24 crore smart meters were installed nationwide by 30 June 2026, 5.73 crore of them under RDSS. 20.33 crore are sanctioned under RDSS, of which 19.79 crore are consumer meters (Minister of State for Power, written reply in Parliament). OPENED(https://www.tndindia.com/indias-smart-meter-population-at-7-24-crore-parliament/amp/). This is the meter that most Indian households will have by the end of the scheme.
- **Trust is the stated bottleneck.**
  - Down To Earth, 21 Jan 2026, reports "resistance, misinformation and billing anxieties" causing complaints and political pressure. It quotes a Power Ministry official: "It is not about deploying more meters, but about ensuring consumers clearly see the benefits." OPENED(https://www.downtoearth.org.in/energy/smart-meters-promise-power-sector-turnaround-but-data-gaps-skills-consumer-trust-hurdles-remain)
- **Uttar Pradesh, 2026.**
  - On 9 Apr 2026 the Chief Minister ordered an investigation and an expert committee on smart-meter overbilling complaints. More than 84 lakh smart meters are installed in the state. OPENED(https://www.freepressjournal.in/uttar-pradesh/yogi-adityanath-orders-probe-into-smart-meter-overbilling-complaints-across-uttar-pradesh)
  - On 4 May 2026 UP moved 83 lakh prepaid smart meters to postpaid mode and suspended replacement of old meters. OPENED(https://www.businesstoday.in/india/story/up-smart-electricity-meters-postpaid-mode-after-consumer-complaints-529732-2026-05-05)
- **Maharashtra (the team's state), 31 Jul 2026.**
  - In Thane, more than 3 lakh smart meters are installed out of about 7.5 lakh consumers. Bill complaints are rising, so MSEDCL will install old meters as check meters beside 20-25% of new installations, and on request for anyone who complained.
  - MSEDCL's chief engineer says smart and old meters record the same way.
  - OPENED(https://www.freepressjournal.in/amp/mumbai/thane-msedcl-steps-in-as-smart-meter-complaints-rise-check-meters-to-be-installed-for-accuracy-audits)
- **The other side, which we must state.** UPPCL said 550 inspected smart meters showed no abnormal running (Aug 2025, utility's own statement). SEARCH-ONLY. Most bill jumps may come from earlier slow or tampered meters, estimated billing, real usage, or house-wiring leakage, not from faulty meters. **This is why the tool is valuable either way:** it settles the doubt in minutes and points to the real cause.
- **People are already told to "test" by eye.** On 7 Oct 2026 Aaj Tak advised: switch off all appliances with the main MCB on; if the red LED still blinks fast, the meter is faulty. OPENED(https://www.aajtak.in/information/story/electricity-meter-red-light-blinking-fast-high-bill-fault-tstsd-dskc-2663231-2026-10-07). That advice is half right: a blink with the MCB on can also be leakage or a forgotten load. Meter Sach turns the folk test into a measured, correct decision tree.
- **The legal hook.** Under the Electricity (Rights of Consumers) Amendment Rules 2024, if a consumer complains that readings do not match consumption, the licensee must install an additional meter within five days, to verify consumption for at least three months. OPENED(https://powerline.net.in/2024/02/26/mop-notifies-electricity-rights-of-consumers-amendment-rules-2024/). Testing within thirty days of a complaint (rule 5(7) as amended) is SEARCH-ONLY. Day-one task: read the Gazette G.S.R. text before quoting rule numbers.
- **The physics is standard.** The meter's test LED emits a fixed number of impulses per kWh, printed on the nameplate as "imp/kWh" (for example 1600 or 3200). Energy = pulses / constant, and power follows from the pulse interval.
  - Indian type tests require the output to produce no more than one pulse at no load (no-load/creep test) and require the constant to match the nameplate. SEARCH-ONLY (CBIP smart-meter presentation, https://cbip.org/Smart%20Meter%20November%202017/Data/5.pdf).
  - Utility specifications call for a front-visible kWh LED. SEARCH-ONLY (BSES Appendix 5).

**Incumbents and the gap**
- **Generic camera LED counters exist abroad:**
  - "LED Powermeter" on iOS: point the camera at the LED and pick the imp/kWh; shows watts.
  - "Energy Meter Reader" on the Play Store / Chrome.
  - Home Assistant and ESPHome DIY pulse readers.
  - All SEARCH-ONLY. None of them is Indian, voice-guided in Hindi, or does a creep / known-load screening verdict. None ties to Indian consumer rules or builds a public accuracy dataset.
- **Discom side.** Smart-meter apps show daily consumption, which is the meter grading itself. Helplines (UPPCL 1912, WhatsApp bot) take complaints. Check meters take 3 months and need a complaint first.
- **India-specific search** ("app check electricity meter fast camera blink India") found no Indian consumer verifier. Wording for the brief: "we searched and found none", never "first".
- **The gap:** an independent, free, 10-minute screening that any household can run without hardware or an electrician. It ends in a verdict with honest error bands, a cause, and an evidence pack. It feeds a public dataset that neither discoms nor critics currently have.

**Free-tier verification (all OPENED today unless noted)**
- **On the Free Plan list:** API Gateway, CloudFront (no Lambda@Edge), CloudWatch, Cognito, DynamoDB, EventBridge, Lambda, Polly, Rekognition, SES (no deliverability dashboard), SNS, S3, Step Functions, Athena, Bedrock, Budgets, CloudFormation, WAF.
- **Paid Plan only:** Textract, Transcribe, Translate, Kinesis, End User Messaging SMS. "Multi-Region or cross-Region features are not supported." "AWS Marketplace: Bedrock and Free only."
- Source: OPENED(https://docs.aws.amazon.com/accounts/latest/reference/supported-services-sign-up-new.html)
- **Rekognition (DetectText) is available in Asia Pacific (Sydney) ap-southeast-2,** default 5 TPS. OPENED(https://docs.aws.amazon.com/general/latest/gr/rekognition.html)
- **Polly Hindi (hi-IN) voices:** Aditi (standard), Kajal (neural and generative), Arjun and Kiara (generative). OPENED(https://docs.aws.amazon.com/polly/latest/dg/available-voices.html). Use Aditi standard as the safe default. Regional engine support for Kajal neural in Sydney is UNVERIFIED, and prompts are pre-generated anyway.
- **Sydney region and credits.** India-address accounts land in ap-southeast-2 (OPENED by the r4 judge). Free Plan credits are about $100 plus activities. Rekognition DetectText is about $0.001 per image (UNVERIFIED price; trivial either way).
- **No Paid-Plan dependency anywhere. No LLM on the critical path.**

**Score A: Impact 24, Build 21, Innovation 19, Demo 18 = 82.** The deductions:
- Impact: no outcome data yet; most meters will pass, so the "win" is reassurance plus cause-finding.
- Build: the clever part runs in the browser, so the AWS share is ordinary serverless plus Rekognition and Polly.
- Innovation: the core sensing method exists abroad.

### B. DO SAU KI SEEMA (free-unit cliff guard)

- **Problem.** Telangana Gruha Jyothi beneficiaries who use even one unit over 200 lose the zero bill and pay the entire bill. A meter-reading delay of a day can push a household over. 40,33,703 beneficiaries were enrolled by March 2024. OPENED(https://telanganatoday.com/gruha-jyothi-scheme-beneficiaries-to-pay-full-bill-if-usage-exceeds-200-units)
  - Similar free-unit schemes exist in Karnataka, Punjab and Delhi (SEARCH-ONLY; rules differ: Karnataka's is average-linked, Delhi's has a 50% band).
- **Idea.** A weekly meter photo is read by Rekognition DetectText. The app forecasts the month-end units and warns "you will cross 200 on the 26th; this costs Rs X".
- **Incumbents.** Smart-meter apps show usage but no cliff warning (SEARCH-ONLY). Non-smart users have nothing.
- **Why not the pick:**
  - It is state-specific (not "majority").
  - Rekognition on seven-segment LCD digits is unproven (UNVERIFIED, likely flaky).
  - Rules change by state order.
  - The demo is a forecast chart, not a live event.
- **Score:** Impact 21, Build 19, Innovation 17, Demo 15 = **72**.
- **Kept as a stretch inside Meter Sach:** Test 3 gives watts per appliance, so the app can tell a Gruha Jyothi household which appliance to cut to stay under 200.

### C. NAL SAKSHI (benchmark from round 4)

- **Scoring and evidence.** I re-used the r4 judge's verified evidence (150 million people on intermittent supply; NextDrop 70%/63%; IoT Core on the Free Plan) and agree with the scoring: **81 with working hardware, 67-72 without**.
- **Why Meter Sach beats it:**
  1. **No firmware.** It needs no ESP32 purchase or firmware gate tonight. The sensor is the user's phone, so Round 1 judges can try it themselves on their own meter at home. They cannot do that with a bucket sensor.
  2. **Reach.** Every household has a meter; not every household has a tank.
  3. **Why now.** Smart meters are 2026 national news.
  4. **Better failure mode.** If camera detection is flaky, the app falls back to a manual "tap on each blink" mode and still works (about 76). Nal Sakshi without hardware loses its central claim.

---

## 3. THE PICK: Meter Sach (मीटर सच)

### 3.1 One-line pitch
*India is putting 20 crore smart meters into homes and millions don't trust them. Meter Sach turns any phone into a meter tester: in 10 minutes, for free, it tells you whether your meter is honest, where your units really go, and gives you the evidence pack the law lets you act on.*

### 3.2 Problem and who is affected (sourced in section 2A)
- **Who.** Every electricity-paying household, about 20 crore consumer smart meters sanctioned, and specifically:
  - families whose bill jumped after a meter change (UP, Maharashtra/Thane, MP news, 2026);
  - tenants and PG residents billed by sub-meters by landlords (UNVERIFIED scale; strong campus relevance);
  - free-unit scheme households at a cliff (Telangana 200);
  - RWAs and hostel wardens handling disputes.
- **The pain.**
  - Today the only ways to check are to complain and wait (a check meter for at least 3 months) or to squint at a blinking LED (Aaj Tak's advice).
  - Discoms say the meters are accurate; consumers don't believe them; there is no shared, neutral evidence.
  - Bills are commonly large enough to dispute: a 1-2 kW sanctioned-load household (UP data: 83 lakh prepaid, "mostly 1 kW and 2 kW", OPENED Business Today).

### 3.3 The incumbent gap (one paragraph for the brief)
Generic camera LED-counter apps exist outside India, and discom apps show the meter's own numbers. Nobody gives an Indian household an independent, voice-guided screening that:
- separates meter creep from house-wiring leakage;
- checks gross accuracy against a known load with honest error bands;
- prices each appliance;
- packages the result with the right to a check meter;
- adds it to a public, anonymised accuracy index.

Say "we searched and found none".

### 3.4 How it works (method, exact and honest)
1. **Nameplate.** The user photographs the meter nameplate. The image goes to S3 via a presigned URL; Lambda calls Rekognition DetectText and regex-extracts `(\d{3,5})\s*imp/?kWh`, the make and the model.
   - Fallback: buttons for 1000 / 1600 / 3200 / 6400 and manual entry.
   - The meter serial number stays on the device unless the user opts in.
2. **Lock on the LED.** The user taps the LED on the live camera view. The browser samples a 16x16 to 24x24 pixel region every frame (`requestVideoFrameCallback` plus canvas), tracks red-channel brightness with an adaptive threshold (running median plus k times MAD), and detects rising edges with a 120 ms refractory period. It beeps and flashes the screen on every pulse.
   - Watts = 3,600,000 / (C x interval in seconds), where C is the imp/kWh constant.
   - A rolling median over the last N intervals is shown.
   - It requests 60 fps and manual exposure where Android Chrome supports it.
   - Fallback: "tap on every blink" mode.
3. **Test 1, Khali Ghar.** All appliances off (fridge too, for 3 minutes), MCB on. The app reports residual watts.
   - If above a threshold (default 10 W, labelled as a heuristic): **switch the main MCB off.**
     - LED still pulses: possible meter creep, a fault before your MCB, or a neutral or supply tap. Strong case: the evidence pack and a check-meter request.
     - LED stops: the load is inside your house (a forgotten device, inverter/UPS standby, leakage). Call an electrician. The app shows Rs per month for that residual load.
4. **Test 2, known load.** The user picks a resistive appliance (kettle, iron, immersion rod, room heater, incandescent bulb) and enters its nameplate wattage. If the meter display shows voltage, the user enters it (smart meters usually scroll it; otherwise the app assumes 230 V and widens the band). Expected watts = P_rated x (V/230)^2.
   - **Verdicts:**
     - within ±10%: "no gross error detectable";
     - +10% to +20%: "inconclusive; repeat with another appliance";
     - above +20% on two appliances: "possible fast meter; request a check meter".
   - Bands are deliberately wide because nameplate tolerance and voltage drift exist. It is a screening test, not a calibration, and the screen says so.
   - **Reference mode (team and RWA):** a plug-in energy monitor in series gives a ±2-3% comparison (UNVERIFIED accuracy of cheap monitors; the team measures and reports it).
5. **Test 3, appliance audit.** One appliance at a time gives measured watts. The user enters the last bill amount and units, giving an average Rs per unit (no tariff tables needed; universal across states). Hours per day is chosen with chips, giving Rs per month per appliance and "your top 3".
6. **Evidence pack.** A permalink page with:
   - the pulse log chart and timestamps;
   - the method;
   - the verdicts with bands;
   - the rule citation (additional meter within 5 days, at least 3 months);
   - a pre-filled complaint text (Hindi and English) for the discom portal or helpline.
   - Sharing: a WhatsApp share via a `wa.me/?text=` link (no API needed), print to PDF, and optional SES email to a verified address.
7. **Meter Sach Index.** The anonymised result is stored with state, discom (user-chosen), meter make, meter type, test outcomes and error. A public page shows N tests, the distribution, creep findings and leakage findings, and hides cells with n < 5.

### 3.5 Three-minute demo, beat by beat (video)
- **0:00-0:20, hook.** Over real headlines, on screen with source and date: "UP CM orders probe" (Apr 2026), "UP suspends meter replacement" (May 2026), Aaj Tak "red light blinking fast" (Oct 2026). Voice-over: "20 crore smart meters are coming to Indian homes. Millions don't trust them. The law gives you a check meter, after you complain and wait three months. What if you could check in ten minutes?"
- **0:20-0:40, who.** A team member's real family (with consent), in front of their real meter: "Our bill went up after the new meter." State the honest stakes.
- **0:40-1:05, nameplate.** Photo; Rekognition reads "3200 imp/kWh"; on-screen tag "Amazon Rekognition". Hindi Polly voice: "Ab ghar ke saare upkaran band kijiye."
- **1:05-1:30, Test 1.** The phone on the LED counts zero blinks in 3 minutes (sped up, timer visible): "No creep." *(If the real home shows a residual, keep it. Do the MCB-off step on camera: that is the best possible footage.)*
- **1:30-2:00, Test 2.** Kettle on. The phone beeps with every blink and the watts converge: "1,47x W measured; expected 1,46x W at 229 V; within ±10%: no gross error". A split screen shows a slow-motion video of the LED to prove the count.
- **2:00-2:20, Test 3.** Geyser and fridge measured: "Your geyser costs Rs N a month. That is your bill jump, not the meter." This is the emotional turn: the meter is honest and the cause is found.
- **2:20-2:40, evidence and index.** WhatsApp share of the evidence pack. The live Meter Sach Index shows "N meters tested by citizens: X passed, Y residual-load findings", using the real numbers from the team's field tests.
- **2:40-3:00, why everyone should care, plus architecture.** A 10-second architecture card. Honest limits: "screening, not calibration; most meters will pass, and that is good news people can finally verify". Close: "Trust, measured."

**Live Demo Day moment (17 Dec, IIT Bombay).**
- **The rig.** A pre-built, enclosed meter rig: a DIN-rail single-phase meter with a pulse LED, wired by an electrician into a closed box with an input plug and one output socket. A plug-in reference monitor is in series.
- **The moment.** A judge picks an appliance from a basket (kettle, iron) and plugs it in. The phone on a stand, projected, beeps on every blink. In about 60 seconds it shows measured watts next to the reference monitor and gives a verdict. Then the judge unplugs it and the creep test reads 0.
- **Backups:** the team's recorded real-home video, and tap mode.

### 3.6 Before/after impact metric (measured, not modelled)
| | Before | After (Meter Sach) | How we measure it by 30 Nov |
|---|---|---|---|
| Time to a first answer on "is my meter honest?" | Complaint, then an additional meter in 5 days, then at least 3 months of verification (rule as amended 2024) | About 10 minutes | Stopwatch on each field test |
| Cost to the household | A test fee in some states (UP Rs 50 per a 2025 report, SEARCH-ONLY) plus trips | Rs 0 | n/a |
| Cause of a bill jump identified | Rarely, without an electrician | Appliance and residual-load breakdown in rupees | Count of field households where Test 1 or 3 named a cause |
| Method accuracy | n/a | Phone vs reference: mean absolute error % over at least 10 runs; pulse detection rate (detected vs slow-motion ground truth) | Validation table (P1) |
| Public evidence | None | Meter Sach Index: N real tests | Live counter |

**Targets for honesty:**
- at least 25 real meters by 30 Nov evening (team homes, hostel blocks, friends' families via video call: they test their own meters with the live URL);
- pulse detection of at least 95% at a kettle-level load on at least 3 phone models;
- a published error table.

Never present simulated tests in the Index. A "demo" flag keeps rig and test runs out of the public counts.

### 3.7 Free-AWS architecture (region ap-southeast-2; every service is on the Free Plan list)
```
Phone browser (PWA, camera + Web Audio; pulse detection runs on-device)
  └─ CloudFront (HTTPS, required for camera) ─ S3 (static app, Polly audio prompts, public index JSON)
  └─ API Gateway HTTP API (throttled) ─ Lambda (Python)
        ├─ POST /nameplate-url  → presigned S3 PUT (nameplate photos bucket, 1-day lifecycle delete)
        ├─ POST /nameplate      → Rekognition DetectText → {constant, make, model}
        ├─ POST /tests          → DynamoDB Tests (PK testId), atomic counters in IndexAgg
        ├─ GET  /pack/{id}      → evidence-pack JSON (page renders it)
        └─ POST /pack/{id}/email→ SES (sandbox, verified recipients) [optional]
  EventBridge schedule (every 5 min) → Lambda → writes public index.json to S3 (n<5 suppression)
  CloudWatch alarms (5xx, Lambda errors) + AWS Budgets ($5/$10) ; IaC: AWS SAM/CloudFormation
```

| Service | Why it is used | Fallback |
|---|---|---|
| S3 + CloudFront | HTTPS static PWA (camera needs a secure context); audio and index served cheaply; nameplate photos with lifecycle delete | Amplify Hosting (also on the Free list) |
| API Gateway HTTP API | Throttled public endpoints, CORS | Lambda function URL |
| Lambda | Nameplate OCR orchestration, test intake, evidence pack, aggregation | n/a |
| Rekognition DetectText | Reads "3200 imp/kWh", make and model from a nameplate photo: removes the most error-prone manual step | Constant chips plus manual entry |
| DynamoDB | Test records and atomic index counters (on-demand) | n/a |
| EventBridge (scheduled rule) | Rebuilds the public index JSON every 5 min (cheap reads, n<5 suppression) | Recompute inside the /tests Lambda |
| Polly (hi-IN Aditi standard; en-IN) | Hands-free voice guidance at the meter (you can't read a screen while holding a phone to a meter in a dark corridor); pre-synthesised at deploy and stored in S3 | On-screen text |
| SES | Email the evidence pack (sandbox: verified addresses) | WhatsApp `wa.me` share plus print-to-PDF (primary anyway) |
| CloudWatch + Budgets | Uptime through 17 Dec; cost guardrails | n/a |
| CloudFormation/SAM | Reproducible deploy; credibility for "AWS used well" | Console |
| Bedrock (Nova only, OFF by default) | Optional plain-language explanation of results | Deterministic templates (the default) |

**Region and cost.**
- One region, no cross-Region features. If CloudWatch Logs is restricted in the project region (an r3 note), test on day one.
- Expected cost: well under $2 through 17 Dec.
- Keep the account on the Free Plan. Check the credit balance before 17 Dec.

### 3.8 Exact 1.5-day MVP scope

**IN**
1. PWA: Hindi and English toggle, the 3 tests, a large-type mobile layout, beep plus flash per pulse, and a live watts chart (canvas, no chart library needed).
2. Pulse detector with an adaptive threshold, refractory period and confidence indicator; tap mode fallback; a "LED too dim / too fast" warning.
3. Rekognition nameplate read with the regex and the manual fallback.
4. Test logic and verdict bands exactly as in 3.4, with the MCB-off decision tree.
5. Appliance audit with average Rs per unit from the user's last bill.
6. Evidence-pack permalink, WhatsApp share and print CSS. The complaint text cites only verified rule wording.
7. DynamoDB intake, public index page and EventBridge aggregation.
8. Polly prompts: about 15 phrases x 2 languages, pre-generated.
9. SAM template, a public repo (no secrets), and a README with method and limits.
10. Field data: at least 25 real tests, the validation table, and 3-5 short household quotes (with consent, no names on screen unless they agree).
11. The stage rig (can be built after submission, before 17 Dec).

**OUT (do not touch before submission)**
- Login and Cognito; native app; Bedrock; SMS or WhatsApp API.
- Seven-segment display OCR and the cliff forecaster (stretch only after G2).
- Three-phase meters (say "single-phase only").
- Discom integrations; any automated complaint filing.
- Solar export tests; IoT hardware.

**Gates**
- **G0, 29 Nov 23:00.** Prototype detector (even a bare HTML file) counts blinks on at least 2 real meters with 2 phones, against a slow-motion ground truth. If detection is below 80%, make tap mode primary, keep the camera mode as "beta", and lower the expected score to about 76.
- **G1, 30 Nov 09:00.** Deployed end to end on CloudFront with the API, Rekognition and DynamoDB.
- **G2, 30 Nov 14:00.** Field tests underway; index live; evidence pack done.
- **Record 30 Nov 16:00-18:00. Freeze 20:00. Submit by 21:30** (hard limit 23:59; team leader only).

### 3.9 Four-person split (about 30-34 working hours available)
| Person | Tasks | Hours |
|---|---|---|
| **P1, signal and validation** | G0 detector prototype on real meters (3); productionise the detector: threshold, refractory, fps and exposure constraints, confidence (4); tap mode (1); slow-motion ground-truth checks on 3 phones (2); validation runs vs reference monitor or known loads, error table (3); field tests with P4 (2); buy reference monitor and rig parts, brief the electrician (1.5) | about 16.5 |
| **P2, AWS backend** | Day-one checks: region, Budgets, Rekognition DetectText from the console on a nameplate photo, Polly Aditi test, SES verify (1.5); SAM: S3/CloudFront/API GW/Lambda/DynamoDB (3); nameplate Lambda plus regex plus presigned upload (2.5); tests intake, counters, pack endpoint (2.5); EventBridge index builder with n<5 suppression (1.5); Polly pre-synthesis script (1); alarms, throttling, CORS, lifecycle rules (1.5); README and architecture diagram (1.5) | about 15 |
| **P3, front end** | PWA shell, language toggle, test wizard (4); live camera view, tap-to-select LED, beep and flash, watts chart (3, integrates P1's detector); verdict screens and decision tree (2); audit screen (1.5); evidence-pack page, print CSS, wa.me share (2); index page (1.5); phone QA on Android Chrome and iOS Safari (1.5) | about 15.5 |
| **P4, evidence, story, deliverables** | Read the 2024 amendment Gazette text and fix the citation wording (1); recruit 25+ testers (family video calls, hostel wings), consent script (2); run or coordinate field tests and log stopwatch times (3); Hindi strings written and reviewed by a fluent speaker (1.5); idea brief and build summary (3); video script, recording, captions, edit (4); Drive folder, leader's submission, final live-URL QA (1.5) | about 16 |

### 3.10 Biggest risks and mitigations
1. **The camera misses pulses** (short LED pulse, auto exposure, rolling shutter). Mitigation:
   - Test G0 tonight on real meters; tight region of interest; red channel; 60 fps request; ask the user to shade the meter.
   - Show a confidence badge.
   - Tap mode fallback. At a 1.5 kW load and 3200 imp/kWh, pulses come about every 0.75 s, which is countable by hand; for fast cases, advise a smaller load.
   - Never give a verdict below the confidence threshold.
2. **Wide error bands make the accuracy verdict weak.** Mitigation:
   - Frame it as screening. Lead with Test 1 (creep vs leakage, binary and robust) and Test 3 (causes), where the tool is strongest.
   - Publish the validation table.
3. **"Your meter is fine" in almost every test** (likely). Mitigation: this is the story. Verified reassurance plus the real cause, a public dataset that helps both consumers and discoms, and the Index shows it honestly.
4. **Meter access** (locked meter rooms, meters high up). Mitigation: a society secretary or watchman; the camera zooms; the stage rig.
5. **Safety.** Users only switch appliances and the MCB, never touch wiring; a warning screen. The rig is built and enclosed by a qualified electrician; low-power appliances on stage.
6. **Defamation and blame.** No discom ranking from small samples; n<5 suppression; neutral wording ("screening found no gross error" / "possible issue; request a check meter").
7. **AWS day-one surprises** (CloudWatch Logs or SES in the project region). Mitigation: test in hour 1; the core path (S3/CloudFront/API GW/Lambda/DynamoDB) is certain; Rekognition and Polly have local fallbacks.
8. **Deadline.** The detector is the only novel engineering; everything else is plain serverless. Freeze at 20:00.

### 3.11 Legal, data and safety disclaimers (put on the site and in the brief)
- "Meter Sach is a consumer screening aid, not a calibrated test under IS 16444 / IS 13779 and not a legal certificate. Only your distribution licensee or an accredited lab can certify meter accuracy."
- "Not affiliated with any discom, ministry or regulator. Rule citations are summaries; check the official Gazette and your state's supply code."
- "Electrical safety: do not open the meter, touch wiring or remove seals. Only switch appliances and your main switch. Tampering with a meter is an offence."
- Privacy:
  - No login, no phone number, no Aadhaar, no precise location.
  - Nameplate photos are deleted after 24 hours. The serial number stays on the device unless the user opts in.
  - The public index uses state/discom/make only, with n<5 suppression.
  - Consent text on submission; a deletion link on every evidence pack.
- Field participants give informed consent; no faces or names in the video without written consent.
- Hindi strings are human-reviewed. The Polly voice is labelled machine-generated.
- Repo: no keys, `.env` git-ignored, IAM least privilege.

### 3.12 Idea brief outline (2 pages)
1. **Problem.** 20.33 crore smart meters sanctioned, 7.24 crore installed (Parliament reply, June 2026). Trust crisis: UP probe and suspension, Thane check meters, Aaj Tak's folk test. Discoms say meters are accurate and consumers don't believe them; there is no neutral, fast evidence.
2. **Who it's for.** Every household paying a bill. First users: families after a meter swap, tenants and PG residents, free-unit scheme households, RWAs and hostel wardens.
3. **What exists and the gap.** Discom apps (self-reported), check meters (3 months, after a complaint), foreign LED-counter apps (no Indian workflow). We searched and found no Indian independent screening tool.
4. **How it works.** Nameplate OCR, LED pulse counting in the browser, the 3 tests, the evidence pack, the public index. Include the method and its error bands.
5. **AWS build.** The diagram plus a one-line "why" per service.
6. **Impact.** Measured numbers: tests run, time per test, detection rate, error vs reference, causes found, index count. Plus the honest limits (screening only; most meters pass; single-phase only).
7. **Safety, privacy, legal.**
8. **Scale path.**
   - RWAs and hostel wardens run "meter camps".
   - Discoms could embed it as a pre-complaint triage (fewer field visits).
   - Free-unit cliff guard; tenant sub-meter checks; solar export check.
   - Open data release.
9. **Team, repo, live URL, Builder Center alias.**

---

## 4. What the team must do themselves
1. **AWS account.**
   - Create it with the Builder ID, confirm the project region (expected ap-southeast-2) in AWS Settings, and stay on the Free Plan.
   - Set AWS Budgets alerts at $5 and $10, enable MFA, and never commit keys.
   - Complete the Builder Center profile and SheerID student verification if not done.
2. **SES.** Verify the sender and any demo recipient addresses (sandbox).
3. **Purchases** (only for validation and Demo Day; not needed for the Round 1 URL):
   - a plug-in energy monitor (reference);
   - for the stage rig, a DIN-rail single-phase meter with a pulse LED, an enclosure, plug and socket;
   - a phone stand.
   - **A qualified electrician must build the rig.** Students should not do mains wiring.
4. **Field evidence.** Recruit at least 25 real households or hostel rooms with consent. Run and log the tests; record a slow-motion ground truth. None of this can be invented, and simulated runs must be flagged and excluded from the Index.
5. **Legal text check.** Read the official Gazette for the Rights of Consumers Rules 2020 and the 2024 amendment, and quote only verified wording.
6. **Video.** Record by 30 Nov 18:00: real meter, real family (with consent), under 3:00, Hindi and English captions.
7. **Submission.** One Google Drive folder (viewable by link) with the idea brief, build summary, live URL, public repo link and video. The **team leader** pastes the folder link and Builder Center alias into the Techfest Submission Link before 30 Nov 23:59 IST (aim for 21:30).
8. **Until 17 Dec.** Keep the stack up, watch credits and alarms, keep adding real tests, build and rehearse the rig, and bring a hotspot and a backup video.

---

## 5. Sources
**Opened this session:**
- tndindia (Parliament reply, 7.24 crore / 20.33 crore)
- Down To Earth (21 Jan 2026)
- Free Press Journal (UP CM probe, 9 Apr 2026; Thane MSEDCL check meters, 31 Jul 2026)
- Business Today (UP postpaid switch, 5 May 2026)
- Aaj Tak (7 Oct 2026)
- Powerline (2024 amendment, check meter within 5 days, at least 3 months)
- Telangana Today (Gruha Jyothi 200-unit rule, 9 Mar 2024)
- AWS supported-services page (Free vs Paid Plan)
- AWS Rekognition endpoints (Sydney)
- AWS Polly available voices (hi-IN)

**Search-only:**
- UPPCL 550-meter inspection (Aug 2025)
- Amar Ujala Rs 50 test fee (2025)
- 30-day testing rule wording
- CBIP no-load/creep and meter-constant tests
- BSES spec on the front LED
- LED Powermeter / Energy Meter Reader apps
- Karnataka/Punjab/Delhi free-unit rules

**Carried from r4 (opened by that judge):** project-region mapping to Sydney; NextDrop and Blum Center figures.
