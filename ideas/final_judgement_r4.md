# Final judgement, Round 4 (written 29 Nov 2026; deadline 30 Nov 2026, 23:59 IST)

Judge's note: I read the brief, the four r4 inventor files and final_judgement.md in full, and re-checked the load-bearing claims myself with web fetches this session. Tags: CONFIRMED = I opened the primary page or extracted the PDF text myself. PARTLY = confirmed in part, caveat given. SECONDARY = news or blog only. UNVERIFIED = could not confirm. Weights: Impact 30, Build 25, Innovation 25, Demo 20.

---

## 0. Verdict in six lines

1. **Build Nal Sakshi (नल साक्षी), the tap's witness: an ESP32 + ultrasonic sensor that logs when water actually arrives, streams it through AWS IoT Core, warns the next lane, and prints an evidence card.** My honest score: **about 81 if the hardware works end to end, about 70-72 if it does not.** It is not the safest idea; it is the one with the highest ceiling and the biggest separation from the field.
2. **No finalist honestly reaches 90, and nothing buildable by tomorrow night does.** The gap is not code. It is outcome evidence (Impact is capped near 23-24 of 30 without a real adopter and weeks of data) and a genuinely new capability (Innovation is capped near 20-21 of 25). Best honest ceiling on perfect execution is about 84-86. Anyone claiming 90+ is guessing.
3. **Hard go/no-go gate tonight:** if by about 29 Nov 20:00 IST the team does not have an ESP32 (or NodeMCU/Pico W/Pi) plus a distance sensor in hand, and at least one person who can flash it, switch to **Pravasi Kavach** (about 76, software only, high floor). Do not drift into building both.
4. Round 1 is judged from a video and a URL against hundreds of submissions, most of which will be Bedrock chatbots/agents. A physical sensor in a bucket, data arriving on screen in two seconds, is the single most differentiating thing in this folder. That is why I accept the hardware risk.
5. Two claims in the hunters' files need correcting before anything goes into the brief (section 3): the IIT Madras "HC-SR04, 3% error on a 30,000 L tank" sentence conflates two case studies, and "NextDrop failed because the data was human" omits that the RCT found "null-to-modest" impact even so.
6. Keep every claim in its honest form: "we searched and found none", never "first".

---

## 1. Independent scoring of the five finalists

Scoring is deliberately harsher than the hunters'. Evidence anchors in brackets.

| Idea | Impact /30 | Build /25 | Innovation /25 | Demo /20 | Total | Hunter said |
|---|---|---|---|---|---|---|
| **Nal Sakshi** (hardware works) | 22 | 21 | 20 | 18 | **81** | 84 |
| Nal Sakshi (hardware fails, replay + QR only) | 20 | 17 | 15 | 15 | 67-72 | n/a |
| **Pravasi Kavach** | 22 | 19 | 17 | 17 | **75-76** | 82 |
| **Raashan Bol** | 23 | 19 | 16 | 16 | **74** | 82 |
| **Haq Ghadi** (Virasat hero) | 22 | 20 | 15 | 16 | **73-74** | 80 |
| **Chakkar Meter** | 20 | 20 | 17 | 15 | **72** | 78 |

Reasoning, short and harsh:

**Nal Sakshi.**
- Impact 22: the problem is real and named in the brief ("municipal water"); "over 150 million people served by intermittent piped water" is CONFIRMED on the Berkeley Blum Center page. But the audience for a Rs 600-1,000 device is households/societies with tanks and smartphones, the same NextDrop RCT of about 3,000 households found only "null-to-modest impact" with "a modest reduction in stress levels" as the most evident effect (CONFIRMED), and we have zero outcome data. A cap of 22-23.
- Build 21: IoT Core used the way it is meant to be used (device identity, MQTT, rules, presence) is the best "AWS used well" story in the folder. Loses points for single-digit nodes and for the live-push layer being optional. If it is flaky, this drops to 17.
- Innovation 20: sensor-for-valveman and downstream-lane propagation are fresh combos. Honest dampers: commercial tank controllers already detect municipal supply (Flosenso Pro "Pulse" add-on, Aquabrim; SECONDARY, reviews/press releases, notification behaviour unconfirmed), BMC is installing utility-side IoT ultrasonic meters at 31 tanker-filling centres (CONFIRMED, Free Press Journal 20 Sep 2026), NextDrop did the alert idea in 2010-16. Nothing surfaced that is citizen-owned, lane-level evidence plus calibrated crowd reports. Say "none surfaced", not "first".
- Demo 18: nothing else in the folder lets a judge watch a physical event become a data point and an alert in two seconds.

**Pravasi Kavach.** Stakes are the highest (rescued from scam compounds: about 6,700, per ThePrint reading of a Rajya Sabha reply, as opened by the hunter), the rules are verified (section 2), and the demo is dramatic. But (a) the audience is migrant-corridor families, not "the majority"; (b) "AI agent that calls tools" is the default 2026 hackathon pattern, and here the verdict is deterministic so the LLM is decorative, which undercuts "AWS services used well"; (c) the Bedrock-on-an-Indian-account risk is real (section 2.2). Innovation 17.

**Raashan Bol.** Best "majority" claim (about 81.35 crore NFSA beneficiaries, CONFIRMED via PMIndia/Rajya Sabha snippets). But the shortfall evidence is old (hunter cites a 2014-15 NCAER range; I found no 2024-26 beneficiary survey either) and governments are already wiring e-PoS to scales (Kerala, Delhi, Tamil Nadu, West Bengal social audit of 5,593 shops; SECONDARY). The "rules engine" is one line (5 kg x members, 35 kg AAY). The real work is a Hindi voice pipeline with four unverified joints (browser WebM/Opus to Lex PCM, free-speech number extraction from Lex, Polly Kajal in Sydney, noisy judge voice). Voice-assistant-for-welfare is the genre that already won AWS AI for Bharat (BimaSathi). Innovation 16.

**Haq Ghadi.** Low technical risk, verified RBI text (final_judgement.md). But I agree with that file's own warning: an AWS Builder Center post already shipped "deterministic engine + MSME interest calculator", and rights-letter generators are the saturated pattern in every earlier round. Innovation 15-16. Demo is a wizard and a letter: 16.

**Chakkar Meter.** Good design lessons (IPaidABribe, Sminq), but its score depends on 300+ real reports from WhatsApp networks in 30 hours and per-district cells will be thin; an empty map in the video costs more than any missing feature. Innovation 17 (crowd review of offices is a known pattern).

### Can anything honestly reach 90, and what would it take?

No. What each criterion would need, and whether 1.5 days can supply it:

| Criterion | Needed for 90 total | What it requires | Doable by 30 Nov? |
|---|---|---|---|
| Impact | 27+ of 30 | A real adopter (RWA, hostel, ward office, NGO) on camera saying they will use it, plus weeks of real data or measured outcome change | No. At best one hostel/home tank for 24-36 h |
| Innovation | 22+ of 25 | A capability no one has (e.g. live official data access, or a published dataset that did not exist) | No |
| Build | 23+ of 25 | Flawless live system, multiple real nodes, tests, IaC, observability | Partly: 22 is plausible |
| Demo | 19+ of 20 | Real user on camera, flawless live moment | Partly: 18-19 is plausible |

Best realistic outcome with perfect execution: 84-86 for Nal Sakshi. Also remember that scores come from a panel scoring relative to other submissions; the useful target is "top 35 for Demo Day, then top 3", not a number.

---

## 2. Verification of load-bearing claims

### 2.1 Nal Sakshi

| Claim | Status | Evidence / correction |
|---|---|---|
| NextDrop: "valvemen reported only 70 percent of the time and 63 percent of the reports were inaccurate" | **CONFIRMED** | Berkeley Blum Center page (opened). Same page: RCT aimed at "3,000 households"; result "null-to-modest impact"; "many women waiting for water at home didn't own their own cell phones". Valveman unreliability is "a major reason", not the only one. Do not quote 3,000 as enrolled; the page says "aimed to". |
| "over 150 million people served by intermittent piped water" | **CONFIRMED** | Same Blum Center page. Use this as the headline. |
| IIT Madras: level sensor + tank = inflow litres, about 3% error, about $75 vs about $500 + $250 | **PARTLY** | Frontiers in Water 2025 (opened): Chennai 30,000 L overhead tank MAPE 2.73% (predefined) / 2.76% (dynamic); cost about $75 vs about $500 + $250 installation for commercial meters (CONFIRMED). **Correction:** the HC-SR04 was used in Case Study 1 (a 100 L lab tank); the page names MaxSonar and DFRobot hydrostatic sensors for the other cases. Do not say "HC-SR04 achieved 3% on a 30,000 L tank". Also "actual supply only about 1.5-3 h a day" is the paper's general statement about India, not a measurement of the Chennai site. |
| AWS IoT Core free tier "500,000 messages, 2,250,000 connection minutes" | **CONFIRMED** | AWS pricing page: monthly, "12 months starting with the date you create your AWS account"; new customers also get up to $200 credits. Our load (3 nodes, 5-minute heartbeat) is about 26k messages/month. |
| IoT Core in the Free Plan | **CONFIRMED** | Supported-services page lists AWS IoT (Greengrass not supported), IoT Device Defender, Device Management, SiteWise, TwinMaker. |
| IoT Core available in ap-southeast-2 | **CONFIRMED** | AWS General Reference: data endpoint `data-ats.iot.ap-southeast-2.amazonaws.com`; per-account prefix via `aws iot describe-endpoint --endpoint-type iot:Data-ATS`. |
| India account lands in ap-southeast-2 | **CONFIRMED** | AWS "Regions for your projects" page (opened): India is in the Sydney list; not changeable without advanced sign-up. Confirm in AWS Settings, Project, Additional Info. |
| MQTT over WebSocket from the browser (Cognito unauth identity, subscribe-only) | **PARTLY, treat as stretch** | Supported by the AWS IoT Device SDK v2 for browsers (SigV4). But a Cognito identity needs both the IAM role policy and an IoT policy attached to the identity (`iot:AttachPolicy`); re:Post threads show 403/authorization-failure pain here. Not an "afternoon" item. Primary path: poll an API Gateway endpoint every 2 s. |
| ESP32 + HC-SR04/JSN-SR04T parts in India within a day | **PARTLY / UNVERIFIED for same day** | JSN-SR04T listed at about Rs 185-350 on IndiaMART, Hubtronics (Rs 265 + GST), Rees52 (Rs 249); The Engineer Store quotes 1-5 days from Bengaluru. No source confirms same-day delivery. Local electronics markets are the only same-day route; the team must check tonight. |
| Hardware gotchas (my knowledge, not web-checked) | UNVERIFIED | HC-SR04 echo is 5 V; ESP32 inputs are 3.3 V (use a 1k/2k divider or a 3.3 V-tolerant module such as JSN-SR04T v3 / AJ-SR04M). JSN-SR04T has about a 20-25 cm blind zone, fine if mounted above the tank's max level. NTP time sync needed before the first publish. |

### 2.2 Pravasi Kavach

| Claim | Status | Evidence / correction |
|---|---|---|
| 19 ECR countries incl. Thailand, Iran; EC suspended for Libya and Yemen | **CONFIRMED** | MEA "Overview of work of Overseas Employment & PGE", 21 Apr 2026 (PDF text extracted): "19 designated ECR countries namely Afghanistan, Bahrain, Indonesia, Iraq, Jordan, Kuwait, Lebanon, Libya, Malaysia, Oman, Qatar, Saudi Arabia, Iran, South Sudan, Sudan, Syria, Thailand, United Arab Emirates and Yemen." A search surfaced an older MEA page listing 18 (no Iran): the 2026 overview is the current source. Cambodia, Laos, Myanmar are not on it (derived, correct). |
| Fee cap Rs 30,000 + GST (18%) | **CONFIRMED (cap), PARTLY (GST basis)** | MEA OE&PGE advisory reproduced by Govt of Goa (PDF extracted): "no recruiting agent shall collect the service charges more than Rs. 30,000 + GST (18%)" and must issue a receipt; mission advisories (Vilnius Dec 2023, Jaffna) repeat it. Cap raised from Rs 20,000 to Rs 30,000 by the Emigration (Amendment) Rules 2017 (GSR 1510(E), 14 Dec 2017; Indian Kanoon summary, SECONDARY). I did not find the GST wording in rule text. mea.gov.in/ras.htm still shows the old Rs 20,000 / 45 days' wages: stale, do not use. Show "verify current cap" beside Rs 35,400. |
| Tourist visa not valid for work; WhatsApp-only recruiters; Rs 2-5 lakh overcharging; high-risk destinations | **CONFIRMED** | Same advisory text: names "several East European countries, some Gulf countries, Central Asian countries, Israel, Canada, Myanmar and Lao PDR". PBBY Rs 10 lakh cover, Rs 275 / Rs 375 premium also confirmed (advisory and MEA overview). |
| eMigrate "List of active RA" and the unregistered-RA list | **PARTLY** | Advisory tells people to check emigrate.gov.in "List of active RA" (CONFIRMED). A secondary piece says 3,505 unregistered RAs were notified by Dec 2025 (SECONDARY). The hunter could not load the portal (shell page), so the tool correctly makes registry check a human step. |
| Bedrock/AgentCore for a new student account | **RISK, not blocked** | Bedrock and AgentCore are on the Free Plan list (CONFIRMED). AgentCore is in Sydney (hunter-opened). **New finding:** an AWS Builder Center post (20 Sep 2026) reports Indian accounts are held by AISPL; Marketplace-billed models (the newer Anthropic cross-region profiles) fail with INVALID_PAYMENT_INSTRUMENT; the author fixed it by switching to first-party `apac.amazon.nova-pro-v1:0` through the Converse API with the model ID in an environment variable (SECONDARY, one report, worth heeding). re:Post has multiple "operation not allowed / not authorized" threads on new accounts, some tied to verification delays. Plan: Nova only, Converse API, model ID in config, scripted mode as default. |
| Incumbents | **No dedicated tool surfaced** | Search found MEA/embassy advisories, news, explainer blogs; no consumer "check my offer" tool and no AI tool tied to eMigrate (absence of evidence only). |

### 2.3 Raashan Bol

| Claim | Status | Evidence / correction |
|---|---|---|
| 81.35 crore NFSA beneficiaries, free grain five years from 1 Jan 2024 | **CONFIRMED (secondary official reproductions)** | Cabinet decision reproduced on pmindia.gov.in and narendramodi.in; 81.35 crore derived from Census 2011 (75% rural, 50% urban). A 2025 Rajya Sabha answer says 80.56 crore are receiving. |
| 35 kg per AAY household, 5 kg per person for priority households | **SECONDARY** | Consistent across sources I saw, but I did not open the Act. Day-one task: read NFSA s.3 and the state AAY/PHH schedule. |
| Evidence of shortfalls | **WEAK** | No 2024-26 beneficiary survey found. Governments are acting (e-PoS to scale integration: central letters to states; Delhi July 2025; Kerala Aug 2025 describing dealers not remitting full e-PoS-recorded quantities; Tamil Nadu 37,328 shops with Bluetooth scales; West Bengal social audit of 5,593 shops). Say "governments are spending to prevent short-weighing", not "X% are short-changed". |
| Lex hi_IN in ap-southeast-2 | **CONFIRMED (availability)** | Lex V2 languages page: hi_IN supported; the region exclusions list ap-southeast-1 and af-south-1 only. Not verified: that Lex is a good free-form Hindi number ASR. Lex RecognizeUtterance takes PCM/Opus-with-preamble, not browser WebM, so an ffmpeg conversion layer is needed (hunter flagged as unverified; I agree). |

---

## 3. Incumbent and honesty check (Innovation wording)

- **Water.** Sensors for the owner exist (Flosenso Pro with a municipal-supply "Pulse" add-on, Aquabrim, Faclon Labs, WEGoT/Agua), utility-side telemetry exists (BMC tanker meters, Jal Jeevan Mission), complaint apps exist (PMC Care, PAANI, Jal Grahak), and NextDrop did SMS alerts. Honest gap: citizen-owned, lane-level, timestamped evidence plus a downstream alert, with crowd reports anchored to sensor data. Wording: "We searched and found no product that does this."
- **Overseas jobs.** MEA advisories, eMigrate lists, PBSK helpline. No consumer verifier surfaced.
- **Ration.** Mera Ration 2.0, helplines 1967/14445, state IVRS. No beneficiary-voice or shop-level layer surfaced.
- **Corrections to carry into the brief:** (1) the 3% error is for a 30,000 L tank with a non-HC-SR04 level sensor per my reading; (2) NextDrop's RCT was "null-to-modest", so the claim is "we remove one named failure cause", not "we fix NextDrop"; (3) the "1.5-3 h a day" is a general India figure in the paper.

---

## 4. Finishability: 4 students, about 1.5 days, live URL through 17 Dec

**Why Nal Sakshi is feasible.** The hardware path is well trodden: ESP32 + Arduino MQTT client + three X.509 files into IoT Core is a standard tutorial; an ultrasonic distance read is 20 lines. The cloud is plain serverless the team can write in its sleep. The 90-minute trap is cert provisioning and TLS on the ESP32; the fallback is an HTTPS POST to an API Gateway endpoint (no certs), which still proves "real hardware" though it is weaker AWS IoT use.

**What makes it risky.**
1. Parts: if the team has no board or sensor, they must buy locally tonight or order (1-5 days online, too slow). Check with the team whether anyone owns an ESP32/NodeMCU/Pico W/Arduino+ESP-01 or Raspberry Pi: any board that can do Wi-Fi + a distance sensor works.
2. Real-tank data: a 24 h log from a real tank is the single most valuable Impact asset and needs the node installed by about midnight tonight at a team member's home or hostel tank. If a real tank cannot be arranged, a bucket plus a labelled "bench test log" is honest but weaker.
3. Stage/venue: the physical demo at IIT Bombay needs a hotspot and a spare node.
4. The Round 1 judges cannot touch hardware: the URL must be meaningful without it (section 6, deliverables).

**Phone-as-sensor fallback: does it undermine the story? Yes, materially.** A phone cannot sense water arrival. What a phone can do: (a) QR "paani aaya / nahi aaya" taps, which is the human-reporter model that NextDrop's valvemen represented (63% inaccurate) and which Nal Sakshi claims to replace; (b) act as the Wi-Fi hotspot and as the dashboard; (c) in theory, accelerometer-on-pipe vibration, which is unproven and I would not build. So a phone-only version is the crowd-report app with a "sensor planned" label: it scores about 67-72 and the pitch loses its central claim. Treat it as an emergency mode for the video, never as the plan. If the hardware is not working by G1, the right move is the Pravasi pivot (below), not the phone version, unless G1 slips only slightly.

**Deterministic fallbacks, in order:** (1) real node live; (2) real node over HTTPS POST instead of MQTT; (3) spare node; (4) replay of the real 24 h log recorded earlier, labelled "recorded"; (5) the simulate-a-pour button writing to a separate node named `sim-*` and drawn in a different colour; (6) the pre-recorded video. Never show a simulator as real.

**Pravasi Kavach as fallback product (summary).** Software only, scripted-mode default, Nova via Converse for extraction and plan text, deterministic tools over cited JSON (19-country list, Rs 30,000 + 18% GST fee cap, tourist-visa rule, channel flags), human-in-the-loop registry step, family card by SES, Polly Hindi. Hunter's scope and task split are sound (r4_inventor_4_agentic.md section 3.6). Add my three corrections: use Nova only with the model ID in config (AISPL/Marketplace risk), start the 15-min "can I call Bedrock at all" test in hour 1, and cite the 2026 MEA overview for the country list, not the older 18-country page.

---

## 5. Final recommendation

### Product
**Nal Sakshi (नल साक्षी), "the tap's witness".**

### One-line pitch
*A Rs 600 sensor turns "did the water come?" from a rumour and a valveman into a timestamped, litre-counted fact, warns the lane downstream when water has started upstream, and hands residents an evidence card their ward office cannot wave away.*

### Why this and not the others (one paragraph)
It is the only candidate with a physical, real-time, judge-visible event; it uses IoT Core as intended; it names a documented failure (NextDrop) and a brief-named domain (municipal water, and "campus" if the first node sits on a hostel tank); and the Impact claim ("about 150 million people on intermittent supply") is sourced to a page I opened. Its weaknesses are stated openly: tank inflow is not the main supply, phone-less recipients, small n, no outcome data.

### 3-minute demo (video; the same script works live on 17 Dec)
- **0:00-0:20 Hook (voice-over, no slides).** "About 150 million Indians plan their day around a tap that opens when it likes. The last attempt to fix this used valvemen: they reported 70% of the time and 63% of the reports were wrong. We removed the valveman." Show the real tank at a team member's home, the sensor taped to the lid.
- **0:20-0:55 The event.** Pour a jug into bucket A, sensor visible. The dashboard (CloudFront URL, phone in frame) pulses within about 2 s: "Lane A, water arrived 14:02:11, 38 L". Cut to the IoT Core MQTT test client for one second showing the same message: proof of real AWS.
- **0:55-1:35 Propagation.** Lane A is upstream of lane B. A phone buzzes (SNS email or Telegram): "Lane A got water. Lane B expected in about 2 min (demo-compressed)." Polly Hindi clip: "Paani aa raha hai, balti bhar lijiye." Do not pour bucket B; after the timeout the card goes red: "Lane B: not received today."
- **1:35-2:10 Crowd, anchored.** Scan the QR, tap "paani aaya"; the tap appears on the map marked verified or disputed against the sensor. One line: "We do not trust taps blindly; sensors anchor them."
- **2:10-2:40 Evidence card from real data.** From the 24 h real log: "Promised 06:00-08:00. Delivered 06:41-07:02, 21 min, about 310 L. 3 of the last 5 days under 30 min." One tap sends it by SES to a verified address and shows a permalink.
- **2:40-3:00 Why the majority cares and the honest limits.** Cost of about Rs 600-1,000 per node versus about $750 commercial meter installs (IIT Madras comparison). "It measures what reaches the tank, not the main. We are the evidence layer, not the fix." Close on the real numbers: N of N pours detected, latency in seconds, litres error against a measuring jug over 10 pours.

### Exact 1.5-day MVP

**In**
1. One real node (ESP32 + JSN-SR04T or HC-SR04) at a real tank, plus a bench node for the demo, plus one spare. Fill-start/fill-stop detection on level rise with a hysteresis threshold, litres from a stored tank-area constant, 5-minute heartbeat, NTP time, offline buffer.
2. IoT Core things, per-node X.509 and a topic-scoped policy; IoT Rule to a Lambda that writes `SupplyEvents` (PK node, SK ts) and `Nodes` (lane order, locality, tank area, ward).
3. Lane-propagation Lambda: expected arrival at downstream nodes from the median historical lag, "expected" and "skipped" decisions via a Step Functions Wait state; alert via SNS email (verified subscribers) and a Telegram bot through API Gateway + Lambda.
4. Dashboard (S3 + CloudFront): lane cards, live status, last-seen, English + hand-written Hindi labels; data via API Gateway polling every 2 s.
5. QR report page ("paani aaya / nahi aaya"), API throttling, device-cookie dedupe, sensor-anchored verified/disputed flag.
6. Evidence card: HTML with print-to-PDF, SES email to a verified address, permalink.
7. A clearly labelled **"Simulate a pour"** button writing to a `sim-*` node so Round 1 judges can see the live chain without hardware, and a **"recorded real log"** view of the 24 h data.
8. One real schedule for one ward (from a municipal notice with a link) to compare against, or "no official schedule found" stated honestly.
9. Calibration table: 10 scripted pours versus a measuring jug (litres error, latency seconds); 5-10 household questions as labelled anecdotes.
10. SAM/CloudFormation template, public repo with secrets excluded, README.

**Out (do not touch)**
Bedrock, SMS/WhatsApp Business API, MQTT-over-WebSocket in the browser (stretch only after G2), Amazon Location (use a static lane diagram), Timestream (closed to new LiveAnalytics customers per the hunter's notes), Kinesis, Transcribe, flow-meter plumbing, ML prediction, multi-tenant auth, municipal integration, water-quality sensing, power-cut channel (mention Last Will as next step), native app, payments.

**Gates**
- **G0, 29 Nov about 20:00:** board and sensor in hand, blink flashed, AWS day-one checks done. If not, pivot to Pravasi Kavach.
- **G1, 30 Nov about 00:00:** real sensor reading arrives in IoT Core test client and in DynamoDB; the real tank node is installed and logging (clock starts for the 24 h log).
- **G2, 30 Nov about 12:00:** dashboard, propagation alert, QR, evidence card working on the real CloudFront URL.
- **Record 30 Nov 16:00; deploy freeze 20:00; submit by 21:00 (hard 23:00).** Only the team leader's submission counts.

### Minimal AWS architecture
- **Region:** ap-southeast-2 (India accounts map there; confirm in AWS Settings, Project). Single region; cross-Region features are not supported on the new plan.
- **Services and why:**
  - IoT Core: device identity, MQTT, rules, presence; the right primitive for intermittent devices.
  - Lambda + DynamoDB: tiny keyed writes (events, nodes, reports).
  - Step Functions (Wait) or EventBridge Scheduler: the "expected / skipped" timers. Use Step Functions first (on the Free list; seconds-level waits). The Free list names EventBridge generally, so test Scheduler in the console before relying on it.
  - API Gateway HTTP API + Lambda: read API, QR report endpoint, Telegram webhook, throttling.
  - S3 + CloudFront: dashboard and evidence permalinks.
  - SNS (email) and SES (sandbox, verified recipients): alerts and evidence card. SMS is a trap (DLT registration, End User Messaging SMS is Paid-Plan only).
  - Polly hi-IN: pre-generate the Hindi clip at deploy time and serve from S3; test the voice in Sydney on day one.
  - CloudWatch alarm on missing heartbeat; AWS Budgets alert.
- **Free Plan vs Paid Plan:** every service above is on the Free Plan list (CONFIRMED). No upgrade is needed. Kinesis, Transcribe, Textract, Translate, End User Messaging SMS are Paid-only and unused. Greengrass is unsupported and unused. Free Plan credits are $100 (plus up to $100 from activities per the hackathon brief); the Free Plan ends after 6 months or when credits run out, then the account closes (per the hunters' read of the free-tier-plans page), so keep the budget alarm and check credits before 17 Dec. Optional upgrade to Paid keeps remaining credits but removes the hard stop only if you want safety margin; do it only if the team accepts the billing risk.
- **Budget:** set a Budgets alert at about $5 and $10 on day one. Expected spend: a few dollars at most (IoT Core about 26k messages/month against a 500k free allowance).
- **Cost of hardware:** about Rs 1,500-2,500 for 2 ESP32 + sensors + buckets + cable.

### 4-person task split (about 15-17 productive hours each over about 34 hours)

| Person | Tasks | Hours |
|---|---|---|
| **P1 Hardware and firmware** | Buy/source parts (1); wire and level-shift (1); firmware: distance filter, fill detection, NTP, offline buffer (4); IoT Core certs and MQTT publish, HTTPS-POST fallback (3); calibration against a jug, 10 pours (2); install the real node at the tank by midnight (1); spare node and stage rig (1.5); venue-day checklist (1) | about 15 |
| **P2 AWS backend** | Day-one checks: region, Budgets, Polly voice, SES verify, Step Functions test, IoT console (1.5); IoT Rule, Lambda ingest, DynamoDB schema (3); propagation + timers via Step Functions (3); SNS, Telegram webhook (2); QR report API with dedupe and throttle (1.5); evidence-card Lambda and SES (2); SAM template and deploy script (2); heartbeat alarm (0.5) | about 16 |
| **P3 Front end** | Dashboard: lane cards, status, last-seen (5); evidence card page and print CSS (2); QR page (1.5); Simulate-a-pour and recorded-log views (2); EN/HI strings (hand-written, reviewed by a fluent speaker) (1.5); phone layout and under-300 KB check (1); optional MQTT-over-WebSocket after G2 (2) | about 15 |
| **P4 Evidence, story, deliverables** | Find the real tank and host, get consent (1); municipal schedule with source link (1); 5-10 household questions (2); log analysis, calibration tables (2); idea brief, build summary, architecture diagram, README (4); video script, rehearsal, recording with P1/P3, captions (4); Drive folder, leader's submission, QA on the live URL from a phone (1.5) | about 15.5 |

### Biggest risk and mitigation
**Risk:** the hardware chain (ESP32, sensor, TLS to IoT Core, Wi-Fi) is not working by G1, or the real-tank log is empty when the video is recorded.
**Mitigation:** G0 gate tonight; HTTPS-POST fallback; spare node and a second board type; record the first real pours with timestamps the moment the chain works (this becomes the replay log); the Simulate button and recorded-log view so the live URL always shows something honest; pivot to Pravasi Kavach if G0 fails; never present simulated data as real. Secondary risks: the Round 1 judge cannot touch hardware (solved by the URL design above); Cognito/WebSocket auth pain (kept out of scope); SES sandbox and Polly region (day-one checks); public-repo secrets (add `*.pem`, `*.key`, certs, `secrets.h` to .gitignore before the first commit).

### Legal and data disclaimers
- "Indicative measurements from an uncalibrated low-cost sensor; not certified, not a legal document, not affiliated with any municipal body or utility. It records water reaching a tank, not the main line."
- "No names of officials, valvemen or dealers are collected or published; reports are anonymous and aggregated; per-lane figures show only when at least a minimum number of reports exist."
- "Evidence cards are user-generated records for the household to review and send; we file nothing on anyone's behalf."
- Privacy: no phone numbers or Aadhaar; locality-level only; Telegram chat IDs and emails stored only for alerts with a consent line and deletion on request; QR devices identified by a random cookie, not personal data; consent of the tank owner for the real node.
- Safety: USB-powered low-voltage only, no mains work on stage or at the tank; keep the node dry and out of reach.
- Hindi strings hand-written and reviewed; Polly voice is machine-generated and labelled so.
- "Simulate" and "recorded" views are visibly labelled; the NextDrop result is quoted as "null-to-modest impact on household welfare" so we do not overclaim.

### Idea brief outline (2 pages)
1. **Problem:** about 150 million Indians are served by intermittent piped water (Berkeley Blum Center); nobody has a timestamped record of when it actually arrives; today it is a valveman and a WhatsApp group. State what we could not find: a national "hours waited" figure.
2. **Who it is for:** households and societies on tank-fed intermittent supply; RWAs, hostel wardens, ward volunteers, women who wait at home (reached through a shared lane contact and a Hindi voice line, not only smartphones; say this gap is not fully solved).
3. **What exists and the gap:** NextDrop (valvemen, RCT null-to-modest, 70%/63% numbers), smart tank controllers (owner-side), utility meters (BMC, JJM), complaint apps. Gap: citizen-owned, sensor-grounded, lane-level evidence plus downstream alert; "we searched and found none".
4. **How it works:** sensor, IoT Core, rules, propagation, QR taps anchored to sensors, evidence card; the physics is from the peer-reviewed IIT Madras study (about $75 vs about $750 for commercial).
5. **AWS architecture and why each service** (one paragraph plus diagram; IoT Core, Lambda, DynamoDB, Step Functions, API Gateway, SNS/SES, Polly, S3/CloudFront, CloudWatch, Budgets).
6. **Impact and honest limits:** our measured numbers (pour detection N/N, latency, litres error, real 24 h log, household anecdotes labelled n=small); what we cannot claim: outcome change; tank inflow is not main supply; recipient phone gap.
7. **Safety, legal, privacy.**
8. **Scale path:** more nodes per lane, RWA/ward adoption, power-cut channel via MQTT Last Will on the same node, share anonymised data with ward offices.
9. **Team, repo, live URL, AWS Builder Center alias.**

---

## 6. What the team must do themselves

1. **AWS account:** create the account with an Indian contact address, confirm the project region in AWS Settings, check credit balance, decide on Free vs Paid Plan (no upgrade needed), set Budgets at $5 and $10, enable MFA, never commit keys. Complete the Builder Center profile and SheerID student verification (the brief asked for it by 27 Nov; if not done, do it now; credentials and student status are the team's own and cannot be done for them).
2. **SES and SNS:** verify sender email and every demo recipient address; confirm each alert subscriber's email before recording.
3. **Telegram:** create the bot via BotFather and have the demo phones press Start in advance (the token is a secret).
4. **Hardware purchase and install:** buy or borrow the ESP32 + sensors tonight; get a host's consent and install the real node by midnight; set up a phone hotspot and spare power for the venue.
5. **Real-world evidence:** collect the municipal schedule link, the 24 h real log, the calibration table, and 5-10 household answers; none of this can be invented.
6. **Recording the video:** under 3:00, voice-over, English captions plus Hindi, show the real tank, the pour, the MQTT test client, the alert on a phone, the evidence card. Record by 30 Nov 16:00.
7. **Submission:** put the live URL, idea brief, build summary, repo link and video in **one Google Drive folder** (set to view access) and paste its link into the Techfest "Submission Link" field together with the Builder Center alias. **Only the team leader's submission counts.** Registration and submission close 30 Nov 23:59 IST; aim for 21:00.
8. **After Round 1:** keep the AWS account within credits through 17 Dec; leave the real node running if the host allows; bring the spare node and a hotspot to IIT Bombay.

---

## 7. Sources opened or searched in this pass

Opened and read: Berkeley Blum Center NextDrop post; Frontiers in Water 10.3389/frwa.2025.1586916; AWS IoT Core pricing page; AWS General Reference IoT Core endpoints; AWS supported-services-sign-up-new; AWS project-regions; AWS Lex V2 languages page; MEA Overview of Overseas Employment (21 Apr 2026, PDF text extracted); Govt of Goa reproduction of the MEA overcharging advisory (PDF text extracted); AWS Builder Center post on Bedrock and Indian (AISPL) accounts (20 Sep 2026); Free Press Journal on BMC IoT tanker meters (20 Sep 2026).
Search only (SECONDARY): PMIndia/narendramodi.in 81.35 crore; Rajya Sabha 80.56 crore receiving; PDS e-PoS and weighing-scale integration reports (Kerala, Delhi, Tamil Nadu, West Bengal); JSN-SR04T listings (IndiaMART, Hubtronics, Rees52, The Engineer Store); Flosenso Pro and Aquabrim reviews; re:Post Bedrock-access threads; Emigration (Amendment) Rules 2017 summaries; mission advisories (Vilnius, Jaffna); Internshala and Deccan Herald on overseas-job scams.
Not verified by me: NFSA Act text itself; Polly Kajal availability in Sydney; EventBridge Scheduler availability on the Free Plan; ffmpeg-on-Lambda for Lex audio; hardware same-day availability; current Bank Rate and anything from final_judgement.md's RBI sections (not re-checked here).
