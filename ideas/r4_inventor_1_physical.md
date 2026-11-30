# Round 4, Inventor 1: Physical world + cloud (IoT, sensors, phone-as-sensor)

Date: 29 Nov 2026. Evidence tags: OPENED(url) = I read the page in this session; SEARCH-ONLY = seen only in search results; UNVERIFIED = not confirmed.
Context read: final_judgement.md, r3_hunter_1/3/4/5 (saturated list, killed list, AWS free-plan facts). Not repeated: rights-clock letters, bill checkers, mandi/AQI/Sachet alerts, pothole apps (BMC app + bot), label scanners, voice claims assistants (BimaSathi genre).

## Headline
Best honest outcome of this lane: **Nal Sakshi (water-supply witness), about 84/100**, with a credible path to 90 only if the team brings real field data (see 90+ notes). The second deep-dive (Bijli Sakshi, power-cut witness) is about 74 and is best used as a free second channel of the same node, not a separate product. I am not claiming a sure 90.

---

## Step 1: 8 raw concepts and fate

| # | Concept | Fate and reason |
|---|---|---|
| 1 | **Nal Sakshi**: a Rs 600 ESP32 + ultrasonic level sensor on a tank/tap logs when municipal water actually arrives, for how long, how many litres; alerts the lane downstream; builds an evidence card per lane | SURVIVED (deep-dive 1). Brief names municipal water; measurable; physical live demo. |
| 2 | **Bijli Sakshi**: old phone on a charger (or the same ESP32) logs power cuts and low voltage per household/feeder, drafts compensation evidence | SURVIVED as deep-dive 2. Incumbent Prayas ESMI is the same idea in research form; metros rarely have outages, so mass relevance is lower. |
| 3 | Road roughness/pothole from phone accelerometer | KILLED. Saturated (BMC Pothole QuickFix + bot, per r3_hunter_1); no before/after; phone-sensor noise. |
| 4 | Hostel/campus phantom-load energy waste (PIR + current clamp per room) | KILLED. Campus-only reach (Bharat Impact too low), BEMS vendors exist, savings not provable in 1.5 days. |
| 5 | Drinking-water quality (TDS meter or phone camera on test strips) | KILLED. TDS does not mean safe; Jal Jeevan Mission already runs field test kits and a water-quality MIS (SEARCH-ONLY); false "safe" claims are dangerous. |
| 6 | Queue/crowd counting by camera + Rekognition (mess, OPD, station) | KILLED. Privacy, CCTV analytics vendors, no honest before/after, no way to show a real queue on stage. |
| 7 | LPG cylinder weigh-at-delivery load cell | KILLED. Narrow, supply-side pain, r3 already killed the LPG lane; hardware calibration risk. |
| 8 | Indoor-heat logger for tin-roof homes; also phone-mic noise meter | KILLED. Not demoable in November, intervention (cool roof) cannot be shown; noise: uncalibrated phone mics are not evidence and NoiseCapture exists (UNVERIFIED but well known). |

Pattern note: the only two that pass a "measure -> evidence -> action" test, have a named incumbent gap, and are physically demoable are 1 and 2. Both share one architecture, which is why I recommend one platform with water as the hero.

---

## Deep-dive 1: NAL SAKSHI (नल साक्षी), "the tap's witness"

**One-line pitch.** India's tap water arrives by a valve and a rumour; a Rs 600 sensor makes every lane's supply a timestamped, litre-counted fact, warns the lanes downstream when water has started upstream, and turns "we never get water" into evidence a ward office cannot wave away.

### Verified evidence and scale
- Intermittent piped supply: "over 150 million people in India are served by intermittent piped water". OPENED(https://blumcenter.berkeley.edu/learning-from-failure-nextdrops-water-information-pilot-in-bangalore). Search summaries put typical continuity at about 3 to 4.5 h/day and show tail-end neighbourhoods getting under half an hour a week: SEARCH-ONLY (iwaponline, frontiersin, thesourcemagazine results; a 2012 govt benchmark figure of 3.1 h and a 2025 Karnataka study finding only 10% of households in demo zones reaching 24x7). Use "about 150 million" as the headline and cite the Blum Center page; treat hours-per-day numbers as indicative.
- Real measured example: IIT Madras study of a 30,000 L overhead tank in peri-urban Chennai: "Supply is intermittent, with actual supply only about 1.5-3 h a day"; level sensors (HC-SR04, MaxSonar, hydrostatic) estimate inflow with errors around 3% MAPE in the 13-day uncontrolled case; whole system about $75 versus about $500 + $250 installation for commercial 3-inch meters. OPENED(https://www.frontiersin.org/journals/water/articles/10.3389/frwa.2025.1586916/full). This is the peer-reviewed basis for "level sensor on a tank = inflow litres", so we are not inventing the physics.
- Why now: Pune moved to alternate-day supply from 15 June 2026 citing 5.03 TMC left in the Khadakwasla system and a weak-monsoon forecast; complaints go to a call centre, a WhatsApp number and the PMC Care app. OPENED(https://www.freepressjournal.in/amp/pune/water-crisis-in-pune-all-you-need-to-know-about-pmcs-alternate-day-supply-from-monday). (A search snippet claimed about 1,200 complaints in nine days; its date is unclear, so do not quote it. SEARCH-ONLY.)
- Women's time burden is real but the waiting-time number is not nailed: UNICEF-type global 200 million hours/day (SEARCH-ONLY), rural India average 42 minutes/day among women who collect water (Policy Edge, SEARCH-ONLY). I found no clean India-specific "hours waiting at home for the tap" figure. Do not state one; collect it (see demo).

### Incumbents and the gap (what I searched: "IoT household water supply monitoring India", "water supply timing app India", "NextDrop", "municipal water supply notification app 2026", Prayas/ESMI for the power cousin)
- **NextDrop** (Hubli-Dharwad 2010, Bangalore, 2011-2016): SMS alerts of water arrival built on valvemen reporting. Y Combinator page lists it Inactive (SEARCH-ONLY). Berkeley Blum Center post-mortem: an RCT of about 3,000 households found "null-to-modest" impact; valvemen "reported only 70 percent of the time and 63 percent of the reports were inaccurate"; and "the intended beneficiaries of their information didn't have the means to receive it" (many women at home had no phone). OPENED (link above). **This is the key insight: the data source was human and the delivery channel excluded the people who wait. A sensor fixes the first; a voice/shared-point channel plus the family's phone fixes the second.**
- Smart meters for consumption/leak: Agua (Bengaluru apartments), WEGoT (Chennai, ultrasonic inlet sensors), Kritsnam Dhaara flowmeter (groundwater), SmartTerra (utility water-loss AI). All SEARCH-ONLY (YourStory, Better India, NITI Frontier Tech). They measure usage/leakage for owners or utilities. None surfaced as citizen-owned "when did supply come, was it on schedule, how does my lane compare" evidence.
- Utility side: Jal Jeevan Mission rural IoT sensors at village outlets and tail end (SEARCH-ONLY, utility-owned, rural). Municipal apps are complaint/wastage channels: Hyderabad PAANI app (reports wastage), Nagpur Jal Grahak app (bills, complaints), PMC Care app (all SEARCH-ONLY/OPENED snippets). A Hyderabad social-audit app collecting supply time from about 6,000 people per cycle was reported as a trial (SEARCH-ONLY): the closest sign that the data is wanted, and it is self-reported, not sensed.
- I did not find a WhatsApp-group or app product doing sensor-verified "water arrived" alerts. SEARCH-ONLY, absence of evidence: say "none surfaced", never "first".
- **Gap:** citizen-owned, sensor-grounded, cheap, lane-level evidence plus downstream alert, with crowd reports calibrated against sensor anchors.

### 3-minute demo (live at Demo Day; a bucket "tank" with a sensor on the table, a second bucket node, a jug of water, a printed QR)
- 0:00-0:20 Hook (voice, no slides): "In Pune the water goes to alternate days this June. Nobody has a timestamp for when it actually arrives. Today it is a valveman and a WhatsApp group." One line on NextDrop: "Tried 10 years ago with valvemen: 63% of reports wrong. We removed the valveman."
- 0:20-0:55 Pour a jug into bucket A. The laptop map (served from CloudFront) pulses within 2 seconds: "Lane A, water arrived 14:02:11, 38 L" (ESP32 -> IoT Core -> browser by MQTT over WebSocket). Show the raw MQTT test client in the IoT console for one second as proof it is live AWS.
- 0:55-1:35 Propagation: lane A is upstream of lane B. A judge's phone (joined to the Telegram bot beforehand) buzzes: "Lane A got water. Lane B expected in about 2 minutes (demo-compressed)". Polly Hindi voice clip plays: "Paani aa raha hai, balti bhar lijiye." Bucket B is then NOT poured; after the timeout the map turns red and the alert says "Lane B skipped today".
- 1:35-2:10 Judges scan the printed QR: "Paani aaya / nahi aaya", their taps appear on the map; show that reports near a sensor are marked verified/disputed against it.
- 2:10-2:40 Evidence card for a lane (from the real 24-hour node we have been logging at a team member's tank/hostel): "Promised 06:00-08:00. Delivered 06:41-07:02, 21 min, 310 L. 3 of the last 5 days delivered under 30 minutes." One tap sends it to the ward office email via SES and gives a permalink + QR.
- 2:40-3:00 Why the majority cares: about 150 million people plan their day around a tap. Same node also logs power cuts (Last Will message). Cost Rs 600 versus about Rs 60,000 for a commercial smart meter install (from the IIT Madras comparison, USD converted roughly).
- **Concrete before/after metrics (all measured by us, none invented):**
  1. Detection: N of N scripted pours detected, median latency sensor event to alert in seconds (target under 5 s), litres error versus a measuring jug over 10 pours (target within about 5%).
  2. Real-world log: hours of continuous logging at one real tank, number of real supply events captured, schedule-versus-actual delta for those days.
  3. Info quality: valveman reports 70% timely and 63% wrong (NextDrop, OPENED) versus sensor events N/N correct in our test.
  4. User check: ask 5 to 10 real households "how do you know when water has come" and "how long do you wait?" before the demo; report their answers as anecdotes, labelled n=small.

### AWS architecture (region: ap-southeast-2 Sydney, because an India address maps there and it cannot be changed; OPENED project-regions doc; IoT Core data endpoint exists in ap-southeast-2 and ap-south-1, OPENED iot-core endpoints doc)
- **AWS IoT Core** (in the Free Tier list for new accounts, OPENED; Greengrass is NOT supported): MQTT ingest with per-node X.509 certificate and a topic-scoped policy; presence/lifecycle events and MQTT Last Will for "node vanished = power or network cut" evidence; MQTT over WebSocket to the browser for the live map (Cognito unauthenticated identity pool with a subscribe-only policy; the AWS JS SDK has a browser example, SEARCH-ONLY). Why it is the right service: devices need authenticated, intermittent-connection-tolerant pub/sub, not REST.
- **IoT Rules -> Lambda -> DynamoDB** (SupplyEvents PK node / SK ts; Nodes with lane order, ward, lat/lon, tank area; Reports; Schedules with municipal notice URL). DynamoDB because writes are tiny and key-based and it is Free-Tier-supported.
- **Lambda "fusion"**: on an upstream fill-start, compute expected arrival at downstream nodes from the median historical lag (plain statistics, no ML), schedule a one-shot with **EventBridge Scheduler/Step Functions Wait** for the "expected" and "skipped" decisions. Deterministic, explainable, cheap.
- **SNS** (email) + a Telegram bot through **API Gateway + Lambda** as the stand-in for the lane WhatsApp group; **Amazon Polly hi-IN** for the Hindi voice line (Polly supports only Hindi and Indian English among Indian languages, OPENED in r3 file). **SES** sends the evidence card (sandbox: verified addresses only, fine for demo).
- **API Gateway + Lambda** for the QR report endpoint and read APIs (dedupe by device cookie plus usage-plan throttling); **S3 + CloudFront** static dashboard; **Amazon Location Service** map style via API key (Free Tier supported, OPENED; map-tile free tier is time-limited, confirm in console; fallback OSM tiles via Leaflet). **CloudWatch** alarm if a node's heartbeat goes missing.
- NOT used on purpose: Kinesis/Firehose and Transcribe/Textract need the Paid Plan (OPENED); **Timestream for LiveAnalytics is closed to new customers since 20 June 2025** (OPENED search result of AWS notice), Timestream for InfluxDB is in the Free Tier list but adds setup risk, Amazon Managed Grafana is not supported on the new experience (OPENED). DynamoDB + a small custom chart is the safe path. SMS from SNS in India needs DLT sender registration (UNVERIFIED here, widely known): do not depend on it.
- Deploy as one SAM/CDK template, public repo, so the judges can see IaC.
- **Cost:** IoT Core free tier "500,000 messages, 2,250,000 connection minutes" for 12 months (OPENED pricing page; confirm on your account whether credits apply). Design: edge sends events plus a 5-minute heartbeat, so 5 nodes is under about 2,000 messages/day (about 60k/month), roughly 12% of the free allowance. Everything else is far below free-tier limits. Estimated AWS spend for the demo: Rs 0 to a few dollars of credits. Hardware: ESP32 dev board Rs 450 + HC-SR04 (demo) or JSN-SR04T waterproof (real tank) Rs 80 to 500 + USB supply, roughly Rs 600 to 1,000 per node; 3 nodes about Rs 2,500.
- **Fallbacks if hardware fails:** (1) Backup ESP32 pre-flashed and a second sensor type (YF-S201 hall flow sensor on a tap) as spare plan; (2) replay script that publishes the previously recorded REAL events from the 24-hour log through IoT Core, clearly labelled "replay" in the UI; (3) phone-only mode: the QR "paani aaya" button is already a sensor-free crowd channel; (4) venue Wi-Fi dead: phone hotspot, and have the pre-recorded video as the last resort. Never show a simulator as real.

### Exact 1.5-day MVP (hard cutoff: video recording starts 30 Nov 17:00)
- IN: 2 physical nodes (+1 spare) with level-based fill detection and offline buffering; IoT Core things/rules; DynamoDB; live map + lane cards; downstream "expected/skipped" alert to Telegram + email + Polly Hindi clip; QR crowd report with sensor-anchored verification flag; evidence card with permalink + SES email; schedule table for one ward (from a real municipal notice with link); English + Hindi labels; one real 24h node at a real tank; SAM template; calibration test table.
- OUT: SMS/WhatsApp Business API, flow-meter plumbing, ML prediction, multi-tenant auth, municipal integration, water-quality sensing, payments, Bedrock (add only as a non-critical Hindi summariser if time remains), native app.
- Gates: G1 by 29 Nov 23:00: node -> IoT Core -> DynamoDB -> live page on the real CloudFront URL. G2 by 30 Nov 14:00: alerts + QR + evidence card. Video start 30 Nov 17:00 regardless. If G1 is missed, run the pure phone/QR version plus replay and say so.
- **4-person split:** P1 hardware/firmware (ESP32, sensor, event detection, NTP, offline buffer, cert provisioning, calibration, install the real node by hour 10). P2 AWS backend (IoT Core, rules, Lambdas, DynamoDB, EventBridge, SNS/Telegram/Polly, SAM). P3 front-end (map, lane cards, QR page, evidence card, MQTT-WebSocket, Hindi strings). P4 evidence and story (real municipal schedule, 24h log analysis, 5 to 10 household questions, test tables, idea brief, build summary, video script and recording, README, integration QA).

### Why it is innovative
(a) Removes the unreliable human data source that sank NextDrop and says so with sources; (b) crowd reports are calibrated against sensor anchors instead of trusted blindly; (c) downstream-lane propagation alert from one upstream sensor; (d) tank-level inference is peer-reviewed (IIT Madras) at about one-tenth smart-meter cost; (e) MQTT Last Will turns the same node into a power-cut witness; (f) citizen-owned evidence rather than utility-owned telemetry; (g) physical, live, interactive demo that judges can touch.

### Harsh self-score
Impact 25/30 (about 150M people, brief-named domain, but only households with tanks; no real outcome change yet). Build 22/25 (genuine IoT Core use with devices, rules, live WebSocket; risk is flaky hardware on stage). Innovation 20/25 (sensor-for-valveman and anchor-calibrated crowd data are new combos, but level-sensing tanks, smart meters and NextDrop exist). Demo 17/20 (physical, interactive, clear story). **Total about 84.**
**What is needed for 90+:** (1) at least 3 real nodes running at real homes/hostels/a society tank for 24 to 36 hours before the deadline, with the actual schedule-versus-delivery table on screen; (2) a named host (RWA, college hostel warden, NGO or ward volunteer) willing to say on video "we will use it", or a municipal contact's reply; (3) real before/after numbers from the household questions and the calibration test; (4) a flawless live propagation demo; (5) honest handling of the phone-less-recipient gap (voice clip, shared lane contact). Without 1 and 2, expect 80 to 84.

---

## Deep-dive 2: BIJLI SAKSHI (बिजली साक्षी), "the socket's witness"

**One-line pitch.** An old phone on a charger, or the same Rs 600 ESP32, silently logs every power cut and low-voltage spell in a home or shop, and produces a per-feeder reliability report and a claim-ready evidence sheet.

### Verified evidence and scale
- Prayas Energy Group's Electricity Supply Monitoring Initiative: a plug-in device that records voltage every minute and sends it over mobile data; launched in 2015 at 60 locations in 8 states, "a few hundred more" planned. OPENED(https://energy.prayaspune.org/our-work/policy-regulatory-engagements/electricity-supply-monitoring-initiative). Later summaries say about 200 locations in 17 states and about 1 million location-hours of public data on watchyourpower.org, and that Delhi and Mumbai locations rarely see outages (SEARCH-ONLY). ESMI data has supported regulator submissions (SEARCH-ONLY).
- Rights angle: Electricity (Rights of Consumers) Rules 2020 require state regulators to notify performance standards with compensation, and automatic compensation where parameters can be remotely monitored; the outage thresholds and amounts are per state and I could not read them (SEARCH-ONLY, UNVERIFIED for any specific number). Do not quote a rupee amount.

### Incumbents and the gap
ESMI (research-grade, curated, about 200 sites, no self-serve, no alerts, no claim pack); discom outage notices and apps (SEARCH-ONLY, not searched in depth); smart meters (utility-owned data). Gap: self-serve, phone-only, citizen-owned outage evidence at scale. Weakness: ESMI already proves the concept, metros have few outages (lower mass relevance), and Battery Status API support is Chrome-on-Android only and may be restricted (UNVERIFIED), so a phone heartbeat cannot distinguish "power cut" from "internet down" without a second signal.

### 3-minute demo
Pull the plug of the ESP32 adapter live: map pin goes grey, "Power cut at 14:05:03" appears from the IoT Core Last Will/presence event; plug back, "restored after 41 s"; no mains tampering on stage. Then show real overnight data from the team's homes (flat line plus any real cuts) and a phone-heartbeat dot from a judge's old phone page. Then the per-feeder report and evidence sheet. Before/after: duration and count of cuts measured per household versus "supply is bad" with no proof; accuracy test of cut detection latency (seconds) over N plug pulls.

### AWS architecture
Same platform as Nal Sakshi: IoT Core (presence events + Last Will), Lambda, DynamoDB, EventBridge, SNS, API Gateway, S3/CloudFront, Location Service. Phone mode: PWA posting a 30-second heartbeat through API Gateway with `navigator.getBattery()` charging state. Region ap-southeast-2. Cost essentially zero. Fallback: replay of the real overnight log; manual "light gayi" button via QR.

### MVP and split
IN: ESP32 mains-presence node, phone PWA heartbeat, outage log, feeder map by locality tag, evidence sheet. OUT: voltage measurement (needs a ZMPT/transformer module and mains-safe handling, not for a 1.5-day student build), compensation calculation (state-specific, unverified), discom integration. Split like deep-dive 1 with P1 on firmware/PWA.

### Innovation and score
Innovation: self-serve citizen-owned version of ESMI, MQTT Last Will as witness, phone-as-sensor. Impact 19/30 (real but metros rarely affected, existing research incumbent), Build 21/25, Innovation 16/25, Demo 15/20 (unplugging a charger is less dramatic than water). **Total about 71 to 74.** For 90+ it would need a village/small-town host with real daily cuts and an actual discom response: not obtainable in 1.5 days.

---

## Best pick
**Nal Sakshi, with the power-cut channel included as a cheap second sensor (Last Will, no extra hardware) and the QR crowd button as the phone-only fallback.** It scores about 84 honestly and is the only idea I found in this lane that puts a physical device on the judges' table, uses IoT Core in the way it is meant to be used, answers a named failure (NextDrop) and hits the brief's "municipal water" line. Reaching 90 depends almost entirely on real field data and a named user host collected in the next 36 hours; the code is the easy part. Biggest risks: stage hardware flakiness (mitigated by replay + QR), a sensor-on-tank measuring what reaches the tank rather than the main (say so openly), and recipients without phones (voice clip and shared lane contact; do not claim it is solved).

## Sources (OPENED unless noted)
- https://blumcenter.berkeley.edu/learning-from-failure-nextdrops-water-information-pilot-in-bangalore
- https://www.frontiersin.org/journals/water/articles/10.3389/frwa.2025.1586916/full
- https://www.freepressjournal.in/amp/pune/water-crisis-in-pune-all-you-need-to-know-about-pmcs-alternate-day-supply-from-monday
- https://docs.aws.amazon.com/accounts/latest/reference/supported-services-sign-up-new.md
- https://docs.aws.amazon.com/accounts/latest/reference/project-regions.md
- https://docs.aws.amazon.com/general/latest/gr/iot-core.html
- https://aws.amazon.com/iot-core/pricing/
- https://energy.prayaspune.org/our-work/policy-regulatory-engagements/electricity-supply-monitoring-initiative
- SEARCH-ONLY: Timestream LiveAnalytics availability change (docs.aws.amazon.com/timestream/latest/developerguide/AmazonTimestreamForLiveAnalytics-availability-change.html); YourStory SmartTerra/WEGoT/Agua results; Hyderabad PAANI app (thenewsminute); Electricity (Rights of Consumers) Rules 2020 (PIB, Drishti, Vikaspedia results); Amazon Location pricing results.
