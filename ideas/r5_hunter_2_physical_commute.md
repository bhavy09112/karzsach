# Round 5, Hunter 2: Everyday Physical World, Daily Commute, Local Transport, Civic Infrastructure & Zero-Hardware Phone-as-Sensor

**Date:** 29 Nov 2026 (~18:30 IST) | **Round 1 Deadline:** 30 Nov 2026, 23:59 IST (~29.5 hours remaining) | **Demo Day:** 17 Dec 2026 (IIT Bombay)  
**Official Weights:** Bharat Impact 30% | Working AWS Build 25% | Innovation 25% | Demo & Storytelling 20%  
**Evidence Tags:** `OPENED(path)` = read directly from workspace files in this session; `SEARCH-ONLY` = confirmed via `search_web` summaries and citations (individual external pages not fetched directly); `UNVERIFIED` = unconfirmed or inferred.

---

## 0. Honest Executive Verdict

1. **No physical/transit/civic/sensor concept honestly hits 90+/100 in 29.5 hours.** Just as `final_judgement_r4.md` (`OPENED`) concluded, hitting 90+ requires both breakthrough capability novelty (22+/25) and verified multi-week real-world adoption/outcome data (27+/30). In ~29.5 hours, the honest ceiling for a pure-software / phone-as-sensor build backed by 1 day of real Mumbai/IITB field data is **82–86/100**.
2. **Saturated Incumbent Reality:** Almost every intuitive "everyday India" commute or civic sensor idea already has an active Indian incumbent verified in `search_web`: `GateTrack` & `Fatak App` (53,000 railway crossings), `IndiaRoad Map` & `Mappls` (phone-IMU potholes & speedbreaker alerts), `QuickNG` & `GasView` (CNG pump queues & gas pressure), `My Safetipin` & `112 India` (night safety maps, SOS, SHOUT), `Indore 311` / `PMC CARE` / `PCMC` (live *Ghantagadi* garbage vans), `PTP` / `MTPtow` / `Park+` / `MCD Park Pro` (towed vehicles & parking rates), `Idi Vandi` / `Traffic Prahari` (citizen bus/traffic violation reporting), `SchoolBuswala` / `DVM Techno` (zero-hardware school van tracking), `TRAI MySpeed`, `NoiseCapture`, and `Sugamya Bharat`.
3. **Top 2 Survivors (Both Zero-Hardware, 100% AWS Free Plan `ap-southeast-2`, Genuine Daily Pain):**
   - **Survivor #1 — `SawaariPulse` (सवारी पल्स): ~83/100 (range 80–86 with 30 Nov field data).** Zero-hardware live corridor telemetry, stand-queue check-in, and instant "Wait vs Walk vs Split-Auto" matching for **India's informal shared autos, e-rickshaws, and defunct-tracker campus shuttles** (including IIT Bombay's own defunct `TumTum Tracker`). Solves a **twice-daily pain** far more practical than `Meter Sach`'s 10-minute dark meter-room LED test, gives **far stronger AWS cloud heavy lifting** (`AWS IoT Core` MQTT-over-WSS + `AppSync` + `Amazon Location Service` + `DynamoDB Streams` + `EventBridge` + `Rekognition` + `Polly`), and delivers **unbeatable live Demo Day theater** right at IIT Bombay. Weaknesses: cold-start dependency outside seeded corridors and ~19/25 Innovation ceiling.
   - **Survivor #2 — `SafarSach` (सफ़र सच): ~80/100 (range 76–82).** Zero-hardware "Bharat NCAP for Buses & Vans" — 60-second passenger boarding audit (`Rekognition` plate OCR + emergency-exit / hammer / extinguisher check) + live ride speed & harsh-braking/swerve telemetry (`Location Service` + `DeviceMotion`) feeding an anonymized (`n >= 5`) public operator safety index. Anchored in India's severe 2025–2026 sleeper-bus fire crisis (`redBus Primo` only measures comfort/punctuality, not blocked exits or actual speed-governor compliance). Weaknesses: overnight browser screen-lock issue, occasional (not daily) intercity travel frequency, and weaker live stage demo.
4. **Comparison to Prior Picks (`Meter Sach` 82, `Nal Sakshi` 81):** `SawaariPulse` (~83) edges out `Meter Sach` (82) on **everyday commuter frequency** and **AWS architecture depth** (`IoT Core` + `AppSync` + `Location` vs browser-only LED pixel math), while `Meter Sach` remains safer against cold-start risk because Test 1–3 work for a single household alone.

---

## 1. Raw Longlist (14 Concepts Across All 6 Lanes) & Ruthless Kill Table

*Note: Concepts already killed or finalized in Rounds 1–4 (`Meter Sach`, `Nal Sakshi`, `Bijli Sakshi`, `StaggerSlot`, `Sunai`, `Chakkar Meter`, `Kitni Line`, `Challan Ghadi`, `Rail Rahat`, `Bill Ka Sach`, `Deposit Kavach`, `Haq Ghadi`) were reviewed first (`OPENED`) and excluded from re-pitching.*

| # | Concept & Lane | Core Mechanism (Zero Hardware) | Fate & Ruthless Kill / Survival Reason |
|---|---|---|---|
| 1 | **`SawaariPulse`** *(Non-metro buses, shared autos, last-mile)* | Co-rider browser GPS+IMU beacon (`IoT Core` WSS) + stand QR queue + `AppSync` wait-vs-split matching + `Polly` stop wake-up | **SURVIVED (#1, ~83/100).** Covers the exact blind spot of `Chalo`, `Google Maps`, `m-Indicator`, `Yatri`, `RailOne`, and defunct IITB `TumTum Tracker`. Twice-daily pain; live Demo Day vehicle outside IITB hall. |
| 2 | **`SafarSach`** *(Road/commuter safety & local/intercity buses)* | Passenger camera exit/hammer/plate audit (`Rekognition`) + GPS/IMU overspeed & harsh-braking telemetry (`n>=5` operator index) | **SURVIVED (#2, ~80/100).** Massive 2025–2026 sleeper-bus fire crisis; fills safety-rating gap missed by `redBus Primo` (comfort/punctuality) and `Idi Vandi` (Kerala traffic challans). |
| 3 | **`PhatakLive`** *(Daily commute / traffic)* | Train schedule + commuter phone geofence velocity drop to predict railway level crossing closures | **KILLED.** `GateTrack` (53,000 mapped crossings, crowd + timetable + 1 km alerts) and `Fatak App` already exist (`SEARCH-ONLY`). Indian Railways eliminated broad-gauge unmanned LCs and crossed 14,362+ ROB/RUBs (`SEARCH-ONLY`, PIB). |
| 4 | **`SadakDhwani`** *(Phone IMU / road safety)* | Accelerometer + gyro detection of unmarked speedbreakers and potholes for two-wheeler audio alerts | **KILLED.** `Mappls` already gives voice alerts for speedbreakers, potholes & blackspots; `Google Maps` integrates police blackspots; `IndiaRoad Map` already uses smartphone accelerometer/gyroscope for automatic jolt detection (`SEARCH-ONLY`); also killed in `r4_inventor_1_physical.md`. |
| 5 | **`RiderCrashPWA`** *(Two-wheeler safety / phone IMU)* | Browser `DeviceMotion` crash/fall detection for budget Android two-wheeler riders | **KILLED.** Mobile browsers suspend `DeviceMotion` and `Geolocation` when screen locks in a pocket; PWAs cannot send offline SMS in highway dead zones; Indian potholes trigger severe false alarms (`SEARCH-ONLY`); native apps (`HelpQR`, `CRUIZR`) + Pixel Car Crash Detection exist (`SEARCH-ONLY`). |
| 6 | **`RaahiPlate`** *(Last-mile / night safety)* | Offline auto plate OCR + `Location` corridor-deviation timer + SOS alert | **KILLED.** `My Safetipin` (safety score, safest route, Stay with Me), `112 India` (SOS, SHOUT volunteers, trip tracking, power x3), `DIMTS AutoTaxi`, `Rakshana`, and Android Safety Check cover the base (`SEARCH-ONLY`); hackathon SOS pattern caps Innovation ~14/25. |
| 7 | **`CNGLine`** *(Daily commute / fuel queues)* | Passive geofenced wait-time & low-pressure queue tracker for auto/cab/CNG drivers | **KILLED.** `QuickNG`, `GasView` (live queue minutes, pressure in bar, stock badges), `CNG Guide`, and `CNGWALA` already operate across IGL/MGL/Adani networks (`SEARCH-ONLY`). |
| 8 | **`ParkTowGuard`** *(Parking / towing / traffic)* | P1/P2 odd-even parking checker + municipal fee check + crowd tow-van alerts | **KILLED.** `PTP App` (Pune P1/P2 rules & violations), `MTP App` / `MTPtow` (Mumbai towed vehicle finder), `MCD Park Pro` (QR municipal tariff), and `Park+` already exist (`SEARCH-ONLY`); tow-van alerts risk aiding illegal parking evasion. |
| 9 | **`KachraGaadiLive`** *(Urban civic infrastructure)* | Acoustic jingle / crowd tracker for municipal door-to-door garbage vans | **KILLED.** `Indore 311`, `PMC CARE`, `PCMC` (live *Ghantagadi* tracking), and `MyBMC MARG` + VTMS already exist (`SEARCH-ONLY`). Acoustic jingle pickup from balconies is noisy and impractical. |
| 10 | **`CylinderTap`** *(Home physical / acoustic phone-as-sensor)* | Phone mic analyzes knock resonance down an LPG cylinder side to estimate remaining gas | **KILLED.** Acoustic tap resonance varies unpredictably with cylinder rust, paint thickness, hand damping, and kitchen noise (`SEARCH-ONLY` confirms acoustic apps are inconsistent); impossible to calibrate without a digital scale in 29h. |
| 11 | **`SchoolVanBeacon`** *(Local transport / safety)* | Driver browser GPS + parent live tracking for private Omni/Eeco school vans | **KILLED as standalone.** `SchoolBuswala`, `DVM Techno`, `Educlawd`, and `e-Saraswati` already provide zero-hardware driver-phone tracking + WhatsApp alerts (`SEARCH-ONLY`). Speed/audit angle folded into `SafarSach`. |
| 12 | **`DanglingWireWatch`** *(Civic infrastructure / vision)* | Photo + `Rekognition` detection of hanging electrical wires/open boxes routed to DISCOMs | **KILLED.** Classic "photo civic complaint portal" pattern (`BMC QuickFix` / `Swachhata` already exist); zero continuous sensing; utilities ignore unintegrated student portals. |
| 13 | **`TapLeakAudio`** *(Hostel/home infrastructure / acoustics)* | Phone mic held against pipes/cisterns to detect hidden flush or tap leaks | **KILLED.** Background hostel/traffic noise overwhelms uncalibrated mics; low daily urgency; cannot verify false-positive rates across real plumbing in 29h. |
| 14 | **`CrosswalkVoice`** *(Pedestrian safety / vision)* | Live browser camera reads pedestrian signals & oncoming bikes for visually impaired | **KILLED.** Fatal false-safe liability if browser CV misses a silent electric scooter or low-light vehicle; `Lookout by Google`, `Seeing AI`, and `Sugamya Bharat` exist (`SEARCH-ONLY`). |

---

## 2. Deep-Dive Survivor #1: `SawaariPulse` (सवारी पल्स) — *"Last-Mile Shared Transit & Queue Truth"*

### 2.1 One-Line Pitch
*Google Maps and Chalo track municipal buses, leaving India's shared autos, e-rickshaws, and campus shuttles completely invisible. `SawaariPulse` turns any passenger's or driver's mobile browser into a zero-hardware transit beacon—giving riders spoken Hindi stop alerts and auto-plate safety in exchange for live corridor ETAs, stand queue times, and instant 3-person auto-split matches.*

### 2.2 Verified Problem Evidence & Scale
- **Massive Informal Fleet Blind Spot:** According to India's Vahan dashboard figures cited in market reports (`SEARCH-ONLY`, IMARC / MarkNtel / ITDP), cumulative registered e-rickshaws alone crossed **1.81 million (18.1 lakh) units** (with significant additional unregistered units), carrying **50–80+ commuter trips per vehicle per day**—totaling **tens of millions of daily last-mile trips** (`SEARCH-ONLY`). Adding fixed-route ICE shared autos, Gramin Sewa, Tata Magic, and campus/private shuttles pushes daily riders far higher.
- **Exact Incumbent Gap (`SEARCH-ONLY` verified across 6 queries):**
  - `RailOne`, `Where is My Train`, `m-Indicator`, `Yatri` = rail/suburban trains only.
  - `Chalo` & `Tummoc` = municipal buses in ~35–40 major cities (via paid GPS/ETM hardware); `MSRTC Aapli ST` / `UPSRTC` = state highway buses.
  - `Google Maps` = struggles with unstructured shared autos, e-rickshaws, and private mini-buses lacking GTFS-RT feeds (`SEARCH-ONLY`).
  - `Rapido`, `Ola`, `Uber`, `inDrive`, `Namma Yatri` = **solo on-demand bookings** (₹60–200+ vs ₹10–30 shared fares).
  - `Local Auto` (Vijayawada-only driver-call directory) and `SaathChalo` / `Hopr` / `sRide` / `Quick Ride` (scheduled office carpooling) do **not** give live stand-queue lengths, real-time fixed-route headway, or walk-up instant splits at station exits.
  - **IIT Bombay Hyper-Local Proof:** IITB's own legacy `TumTum Tracker` is **defunct / inactive** specifically because dedicated vehicle GPS/mesh hardware transponders failed or went unmaintained (`SEARCH-ONLY`, `InstiApp` / `pkp.io` / Rediff).
- **Wording Discipline:** Say *"we searched Indian transit apps and found no zero-hardware passenger-beacon network combining stand queue decay, Hindi stop alerts, and instant micro-splitting for fixed-route shared autos"* — never claim *"first in the world"*.

### 2.3 How It Works (Zero-Hardware "Give-to-Get" Mechanism)
1. **Works Even at `n = 0` Live Beacons (Cold-Start Mitigation):**
   - At any mapped corridor/stand (e.g., *Kanjurmarg West ↔ IITB Main Gate ↔ Powai Plaza*; *IITB Hostel 12 ↔ Main Building TumTum Loop*), commuters immediately see **(a) Official/Street Fare Truth Card** (prevents ₹50–100 late-night overcharging on ₹15–20 shared routes), **(b) Time-of-Day Historical Headway Band** (e.g., *09:00 avg wait 3 min vs 22:00 avg wait 14 min*), and **(c) Stand Queue Pulse** via QR/1-tap check-in (*"14 waiting / Auto left just now / Dry for 10+ min"*).
2. **Co-Rider Live Beacon ("Give-to-Get" Loop):**
   - A passenger *already riding* a shared auto, e-rickshaw, or TumTum taps **"Ride Companion"** (`WakeLock` keeps screen active during the 5–20 min ride).
   - **What the rider gets immediately:**
     - **Hands-Free Spoken Stop Alert (`Amazon Polly` hi-IN/en-IN):** Chimes in Hindi/English 250 m before their selected stop (*"Agla stop IIT Main Gate aa raha hai"*), solving missed stops in dark, rain, or packed vehicles.
     - **Optional Boarding Plate Safety Vault (`Rekognition DetectText`):** 1-snap auto plate check + live family view link (`AppSync`) for late-evening rides.
   - **What the corridor gets automatically:** The rider's browser streams `Geolocation` (speed, heading, coords) + `DeviceMotion` (stop-vs-cruising classifier) over **`AWS IoT Core` MQTT-over-WSS** every 5 seconds -> `Amazon Location Service` snaps to corridor & updates live ETA for every downstream stand!
3. **Wait-vs-Walk-vs-Split Engine (`DynamoDB Streams` + `EventBridge`):**
   - Stand check-ins decay automatically after **8 minutes** via `EventBridge Scheduler` / DynamoDB TTL so stale lines never pollute the UI.
   - If wait > 8 minutes (or `Dry` flagged), waiting users going to the same micro-drop (e.g., 3 riders at Kanjurmarg going to Hiranandani/IITB) see **"3 others here going to IITB Gate — Split ₹120 Auto = ₹40 each"** matched via `DynamoDB Streams` + `AppSync` room code (zero phone numbers exposed; ephemeral 4-digit meetup badge like *"Near Gate 2 Bookstall"*).

### 2.4 AWS Free Plan Architecture (`ap-southeast-2` Sydney — Verified 100% Free Plan Safe)
```text
[Rider / Stand Commuter Mobile Browser PWA (HTTPS via CloudFront)]
   ├─ Static Assets & Cached Polly MP3s ◄── S3 + CloudFront (HTTPS mandatory for Geo/Motion/Camera/WakeLock)
   ├─ Live Ride Telemetry (every 5s) ────► AWS IoT Core (MQTT over WebSocket; X.509 / Cognito auth policy)
   │                                           └─► IoT Rule ─► Lambda (Corridor Snap + Location Service + Stop ETA)
   ├─ Stand QR / Split / Plate Upload ────► API Gateway (HTTP API, throttled) ─► Lambda
   │                                           ├─► S3 Presigned (1-day lifecycle) ─► Amazon Rekognition DetectText (Plate)
   │                                           └─► DynamoDB (Stands, ActiveRides, QueueEvents w/ TTL, SplitRooms)
   ├─ Real-Time State & Alerts ◄─────────── AWS AppSync (GraphQL Subscriptions fed by DynamoDB Streams)
   ├─ Automated Queue Confidence Decay ───► EventBridge Scheduler (8-min expiry) / Step Functions
   └─ Hindi/English Spoken Stop Clips ────► Amazon Polly (hi-IN Aditi std / en-IN pre-synthesized to S3)
Observability & Guardrails: CloudWatch Alarms (5xx, IoT disconnect) + AWS Budgets ($5/$10) + AWS SAM IaC
```
- **Why AWS Does Genuine Heavy Lifting:** Real-time bi-directional pub/sub (`IoT Core` + `AppSync`), geospatial snapping/ETA (`Location Service`), event-driven queue matching (`DynamoDB Streams`), timed state decay (`EventBridge`), computer vision (`Rekognition`), and Indic voice (`Polly`).
- **Critical `ap-southeast-2` Day-One Engineering Gotchas (Verified via `final_judgement_r4.md` & `search_web`):**
  1. `AWS IoT Core` MQTT-over-WSS from browser requires **both** a Cognito Unauthenticated Identity Pool IAM policy **and** `iot:AttachPolicy` on the identity (`final_judgement_r4.md` flagged 403 pain here!). **Hour-1 Gate:** Test Cognito+IoT WSS in 60 min; if finicky, primary fallback is HTTPS `POST /telemetry` via API Gateway every 3s -> Lambda -> `AppSync` mutation (still real-time downstream push!).
  2. `Amazon Location Service` has a 3-month free trial (`500k` map tiles, `30k` geofence/route ops; `SEARCH-ONLY`). Fallback: Leaflet + OpenStreetMap tiles with Lambda Haversine corridor math.
  3. **Zero Paid-Plan / Restricted Services:** No `Translate`, `Transcribe`, `Textract`, `End User Messaging SMS`, `Timestream`, `Kinesis`, or `Bedrock` on critical path. Pre-write Hindi strings cleanly.

### 2.5 Exact 29.5-Hour MVP Scope, Team Split & Collectible Field Data
- **Real Field Data Plan (Collectible Tonight 29 Nov 20:00–23:00 & Tomorrow 30 Nov 08:00–15:00 — NO fake data!):**
  - Target 1–2 real high-density local corridors: **(1) IITB Main Gate ↔ Kanjurmarg Station / Powai Plaza shared autos**, and **(2) IITB TumTum Loop**.
  - Collect **50+ timestamped stand queue & headway observations** (stopwatch wait times, riders in line, actual fare quoted vs standard), **15+ real live-beacon rides** on shared autos/TumTums (logging GPS + IMU stop accuracy vs ground truth), and **25+ short commuter pulse answers** (*"How long did you guess you'd wait vs actual?"*).
- **IN Scope:** 2 seeded Powai/IITB corridors (+ editable custom corridor tool); Stand QR check-in + 8-min decay; Co-Rider Beacon (`IoT Core`/API GW + `WakeLock` + `DeviceMotion` state); `Polly` Hindi/English stop alert; `AppSync` live dashboard; 3-person split meetup room; optional `Rekognition` plate snap; SAM template; public GitHub repo; "Demo Replay of Real 30 Nov Field Traces" clearly badged `"REPLAY"` for asynchronous Round 1 judges.
- **OUT Scope:** Payments/UPI settlement, user login/phone verification, SMS alerts, nationwide corridor database, background locked-screen tracking.
- **Hard Gates:** **G0 (29 Nov 22:30):** AWS IoT/AppSync/Location verified in `ap-southeast-2` + live browser beacon moving on CloudFront URL. **G1 (30 Nov 09:00):** Stand QR, decay timer, Polly stop alert, and Split matching end-to-end. **G2 (30 Nov 15:00):** 50+ field logs + 15+ real rides analyzed. **Record Video 16:30–18:30; Freeze 20:00; Submit 21:30** (Leader only).

### 2.6 Three-Minute Demo & IIT Bombay Demo Day Moment
- **Video (3:00):**
  - `0:00–0:25`: Hook at Kanjurmarg Station / IITB Main Gate shared-auto stand at peak hour. Show IITB's defunct `TumTum Tracker` & `Google Maps` showing zero shared-auto info. *"Over 18 lakh e-rickshaws and shared autos move Bharat daily, and every app is blind to them."*
  - `0:25–1:15`: Teammate boards a real Powai shared auto, taps **Ride Companion** (optional plate snap via `Rekognition` -> plate logged). Live phone screen + CloudFront map side-by-side: dot moves smoothly via `IoT Core -> Location -> AppSync`; `Polly` Hindi voice announces *"Agla stop IIT Main Gate, 200m"*.
  - `1:15–2:00`: Cut to teammate waiting at stand scanning the printed QR: *"12 waiting, last auto 9 min ago."* Wait crosses 8 min -> `DynamoDB Streams` matches 3 commuters going to Hiranandani: *"Split ₹120 auto = ₹40 each."*
  - `2:00–2:40`: Real 30 Nov Powai/Kanjurmarg field data chart (measured headway variance, stopwatch queue savings, beacon ETA error in seconds).
  - `2:40–3:00`: AWS `ap-southeast-2` architecture card + honest cold-start/screen-on limits.
- **Demo Day Stage Moment (17 Dec at IIT Bombay):** One teammate literally rides an IITB TumTum / Main Gate auto outside the venue streaming live GPS/IMU over `IoT Core` to the stage projector (`AppSync`), while judges scan the stage Stand QR to trigger a live 3-way split match and hear `Polly` fire the arrival chime!

### 2.7 Honest Harsh Rubric Score — `SawaariPulse`
| Criterion | Score | Brutal Justification |
|---|---:|---|
| **Bharat Impact (30)** | **24 / 30** | Solves a genuine **twice-daily** friction for tens of millions of shared-auto, e-rickshaw & town-shuttle riders; zero hardware barrier; 50+ real queue logs & 15+ rides collectible in 24h. Capped at 24 because cold-start adoption outside seeded stands is unproven and we lack multi-week outcome data. |
| **Working AWS Build (25)** | **22 / 25** | Exemplary Free-Plan orchestration: `IoT Core` WSS + `AppSync` real-time push + `Location Service` + `DynamoDB Streams` + `EventBridge` decay + `Polly` + `Rekognition` + `SAM`. No Paid-Plan or fragile LLM dependencies. |
| **Innovation (25)** | **19 / 25** | The **"Give-to-Get" zero-hardware beacon** (trading spoken stop alerts + plate safety vault for downstream live telemetry) plus wait-vs-split matching is clever and fixes why hardware trackers (`TumTum Tracker`) die, though crowdsourced transit + ride-splitting remain known genres. |
| **Demo & Storytelling (20)** | **18–19 / 20** | Every IITB judge has personally waited in the TumTum/Kanjurmarg auto queue; live real-world vehicle streaming into the auditorium on Demo Day is electric. |
| **TOTAL** | **83–84 / 100** | **Range: 80–86** with full 30 Nov field dataset; drops to **~74** if the map looks empty/simulated. |

---

## 3. Deep-Dive Survivor #2: `SafarSach` (सफ़र सच) — *"Bharat NCAP & Telemetry Witness for Buses & School Vans"*

### 3.1 One-Line Pitch
*India has Bharat NCAP for cars, yet passengers boarding private sleeper buses and school vans have zero visibility into welded emergency exits, missing hammers, or 105 km/h highway overspeeding. `SafarSach` turns any passenger's phone into a 60-second cabin safety audit (`Rekognition`) and live speed/swerve telemetry witness (`Location` + `DeviceMotion`), building a public operator safety scorecard.*

### 3.2 Verified Problem Evidence & Incumbent Gap
- **Urgent 2025–2026 National Crisis (`SEARCH-ONLY`, MoRTH / Rajya Sabha / The Hindu / HT / ETV Bharat):**
  - MoRTH *Road Accidents in India 2024* logged **4,87,707 accidents and 1,77,175 deaths** nationwide.
  - Between Jan 2021 and Dec 2025, MoRTH's eDAR logged **45 major operational bus fires (64 deaths, 145 injuries)** — with **Maharashtra recording the highest number of bus fire incidents (9)** — while **2025–2026 witnessed devastating sleeper-bus infernos**: Jaisalmer (14 Oct 2025: **20 burnt alive**), Kurnool (24 Oct 2025: **20+ dead**), Mathura/Yamuna Expressway (16 Dec 2025: **19 dead**), Dausa (1 Jul 2026: **8 dead**), and Greater Noida double-decker sleeper fire (24 Sep 2026: **9 trapped asleep**). Authorities cited unauthorized sleeper berths blocking exits, electrical tampering, and disabled speed governors (`SEARCH-ONLY`).
- **Incumbent Gap (`SEARCH-ONLY` verified):**
  - **`redBus Primo`:** Curates 4★+ passenger comfort/punctuality reviews and 95% on-time arrival — does **not** audit physical emergency exits, safety hammers, fire extinguishers, or measured speed-governor compliance.
  - **AIS-140 VLTDs:** Mandated for public transport, yet feeds go only to state RTOs/operators (no public consumer scorecard; private vans/aftermarket buses frequently disable or lack working feeds).
  - **`Idi Vandi` (Kerala) / `Traffic Prahari`:** External bystander apps reporting traffic violations to police — not passenger boarding audits or operator safety ratings.
  - Search confirmed **no consumer-facing star safety rating exists for Indian bus operators** (`SEARCH-ONLY`).

### 3.3 How It Works & AWS Free Plan Architecture (`ap-southeast-2`)
1. **60-Second Boarding Safety Audit:** Snap bus registration plate (`Rekognition DetectText`) + emergency exit / safety hammer / extinguisher (`Rekognition DetectLabels` + 4-tap AIS-119 checklist: *Exit unlocked? Unobstructed by berths? Hammer present? Extinguisher visible?*). `Polly` reads out seat-specific exit instructions in Hindi/English.
2. **Foreground Ride Telemetry (`Geolocation` + `DeviceMotion` + `WakeLock`):** Logs GPS speed against the **80 km/h commercial bus / 40 km/h school-van legal limit** (`Location Service` road snapping) and violent braking/swerve G-spikes (`>0.4g` gated by GPS speed >20 km/h to reject pothole/hand-drop noise). Live Guardian Share (`AppSync` + `EventBridge` sustained >90 km/h alert).
3. **Public "Bharat Bus Safety Index" (`DynamoDB Streams` + `S3` JSON):** Aggregates Exit Pass Rate, Overspeed % of Journey, and Sudden-Braking Score per operator/route with strict **`n >= 5` trip suppression** (prevents single-report defamation) + 1-tap `Vahan / MoRTH / Operator` compliance summary PDF.
- **AWS Free Plan Stack:** `S3 + CloudFront`, `API Gateway HTTP API`, `Lambda`, `Amazon Rekognition` (`DetectText` + `DetectLabels`, 5k/mo Free Tier in `ap-southeast-2`), `Amazon Location Service`, `DynamoDB + Streams`, `AWS AppSync`, `EventBridge`, `Amazon Polly`, `CloudWatch`, `AWS SAM`. Zero Paid-Plan services.

### 3.4 29.5-Hour Field Data, Demo & Honest Harsh Score
- **Collectible Field Data Before 30 Nov 18:00:** Team visits Dadar TT / Sion / Borivali / Thane bus depots & rides **12–15 real BEST / MSRTC / private highway buses & school/campus vans**, logging real plate OCR accuracy, real exit/extinguisher photo audits, and real 15–30 min GPS/IMU speed-and-braking traces compared against a reference GPS speedometer. *(Honest disclosure: overnight sleeper-bus sleep-mode requires keeping screen plugged in with `WakeLock`, and 29h yields ~12–15 city/ST bus audits rather than full intercity sleeper-fleet coverage.)*
- **3-Minute Demo:** `0:00–0:25` 2025–2026 Kurnool/Jaisalmer/Greater Noida bus fire headlines + MoRTH 1.77L fatalities; `0:25–1:15` Live photo of blocked/clear bus exit + plate -> `Rekognition` flags *"Exit Blocked / Plate MH-XX"* + `Polly` safety prompt; `1:15–2:00` Real MSRTC/BEST GPS+IMU ride replay + live phone braking G-spike demo + `AppSync` Guardian Alert when simulated speed >90 km/h; `2:00–2:40` Live Operator Safety Index (`n>=5` badge) vs `redBus` comfort stars + 30 Nov field validation table; `2:40–3:00` AWS architecture + honest limits.

| Criterion | Score | Brutal Justification |
|---|---:|---|
| **Bharat Impact (30)** | **22 / 30** | Emotional 2025–2026 bus-fire trigger & genuine gap vs `redBus Primo`; however, intercity buses are occasional trips, discovering a blocked exit after boarding rarely lets passengers switch buses at night, and 29h limits real sleeper data. |
| **Working AWS Build (25)** | **21 / 25** | Solid use of `Rekognition`, `Location`, `AppSync`, `DynamoDB Streams`, `EventBridge`, `Polly` on Free Plan. Slightly lower than `SawaariPulse` because stage telemetry requires shaking/replaying rather than a live moving vehicle. |
| **Innovation (25)** | **20 / 25** | Passenger-crowdsourced **"Bharat NCAP for Buses"** fusing CV cabin audit + IMU/GPS speed-governor audit is genuinely fresh and distinct from `Idi Vandi` and `redBus`. |
| **Demo & Storytelling (20)** | **17 / 20** | Unforgettable headline hook, but live Demo Day stage lacks a speeding bus—must rely on photos, table shake, and recorded highway trace. |
| **TOTAL** | **80 / 100** | **Range: 76–82** |

---

## 4. Final Head-to-Head Verdict & Team Decision Rule

| Candidate | Domain & Hardware | Everyday Practicality | AWS Cloud Depth | Honest Score | Key Risk |
|---|---|---|---|---:|---|
| **`SawaariPulse` (R5 #1)** | Last-mile shared autos, e-rickshaws & shuttles (**Phone only**) | **Highest** (twice-daily commute) | **22/25** (`IoT Core` + `AppSync` + `Location` + `Streams` + `EventBridge` + `Polly` + `Rekognition`) | **83–84** | Cold-start outside seeded corridors; browser sleep if screen locks |
| **`Meter Sach` (R4 Pick)** | Electricity meter LED check (**Phone only**) | Medium (10-min MCB-off check when bill spikes) | **21/25** (browser LED math + `Rekognition` OCR + `Polly` + `EventBridge`) | **82** | Dark/locked meter rooms; wide resistive-load error bands |
| **`Nal Sakshi` (R4 IoT)** | Intermittent water arrival (**Requires ESP32 + ultrasonic**) | High (150M affected) | **22/25** (true hardware `IoT Core`) | **81** *(70 if HW fails)* | Hardware procurement & Wi-Fi/TLS gate tonight |
| **`SafarSach` (R5 #2)** | Bus/van safety audit & speed index (**Phone only**) | Medium (daily buses/vans, occasional sleepers) | **21/25** (`Rekognition` + `Location` + `AppSync` + `Streams` + `Polly`) | **80** | Weak stage theater; browser sleep on overnight sleepers |
| **`Haq Ghadi` (R3 Pick)** | RBI deceased/gold/UPI clocks (**Software only**) | Low-freq acute pain | **22/25** (serverless rules + `EventBridge`) | **80** | Saturated "rights-letter" hackathon pattern |

### Strategic Recommendation
- **Nothing in the physical/commute/phone-sensor lane honestly reaches 90+/100 in 29.5 hours.** Do not pitch inflated scores.
- **If the team wants the highest everyday Indian frequency + strongest AWS cloud architecture (`IoT Core` + `AppSync` + `Location`) + best live IIT Bombay Demo Day moment with ZERO hardware purchase:** build **`SawaariPulse`** — *on one non-negotiable condition*: collect **50+ real queue/headway timings and 15+ real shared-auto/TumTum beacon runs on the IITB Main Gate ↔ Kanjurmarg/Powai corridor before 30 Nov 18:00**, and pass the `IoT Core` Cognito+WSS check by **29 Nov 22:30** (falling back cleanly to API Gateway -> `AppSync` if `iot:AttachPolicy` stalls).
- **If the team prefers zero cold-start risk (single-player utility from User #1):** keep **`Meter Sach`** (`fable_final_pick.md`), which still offers the cleanest single-player physical measurement on a Demo Day kettle rig.

---

## 5. Sources & Verification Ledger
- **Opened Workspace Files (`OPENED`):** `problem_statement.txt`, `ideas/fable_final_pick.md`, `ideas/r3_hunter_1_lived_experience.md`, `ideas/r3_hunter_3_mass_pain.md`, `ideas/r3_hunter_5_winners_contrarian.md`, `ideas/r4_inventor_1_physical.md`, `ideas/r4_inventor_3_participatory.md`, `ideas/final_judgement.md`, `ideas/final_judgement_r4.md`, `ideas/hunter_1_transport_v2.md`.
- **Web Incumbent & Evidence Checks (`SEARCH-ONLY` via `search_web` on 29 Nov 2026):**
  - *Level Crossings:* `GateTrack` (53,000 crossings, crowd + timetable), `Fatak App`, PIB Broad-Gauge UMLC elimination & 14,362+ ROB/RUBs, 10,395+ interlocked gates.
  - *Road Hazards & Traffic:* `Mappls` (speedbreakers/potholes/blackspots), `Google Maps` police blackspots, `IndiaRoad Map` (phone accelerometer/gyro), `Rajmargyatra`, `PTP App` (Pune P1/P2), `MTP` / `MTPtow` (Mumbai), `MCD Park Pro` / `Park+`, `Idi Vandi` (Kerala bus reporting), `Traffic Prahari`.
  - *Transit & Shared Mobility:* `Chalo`, `Tummoc`, `MSRTC Aapli ST`, `UPSRTC Margdarshi`, `redBus` / `redBus Primo`, `Local Auto` (Vijayawada), `O E-Rickshaw`, `Oye Rickshaw`, `Savaar-E`, `SaathChalo`, `Hopr`, `CoRider`, `InstiApp` (active) vs `TumTum Tracker` (defunct/unmaintained hardware); e-rickshaw Vahan >1.81M registrations & 50–80 trips/day.
  - *Safety, Civic, Sensors & Queues:* `My Safetipin`, `112 India`, Pixel Car Crash Detection (absent on budget Redmi/Realme/Samsung M/F phones), `HelpQR` / `CRUIZR`, `SchoolBuswala` / `DVM Techno`, `QuickNG` / `GasView` / `CNG Guide`, `Indore 311` / `PMC CARE` / `PCMC` / `MyBMC MARG`, `Sugamya Bharat` / `Swachhata` / `MyToilet`, `Lookout by Google` / `Seeing AI`, LPG acoustic tap inconsistency (`senso4s` blog).
  - *MoRTH & Bus Fires:* MoRTH *Road Accidents in India 2024* (4,87,707 accidents, 1,77,175 deaths; two-wheelers ~44–46%, pedestrians ~20–21%); Rajya Sabha eDAR bus fire data (45 major fires 2021–Dec 2025, 64 dead, Maharashtra highest count 9); 2025–2026 tragedies (Jaisalmer 20, Kurnool 20+, Mathura 19, Dausa 8, Greater Noida 9); AIS-119 reforms.
  - *AWS Free Plan (`ap-southeast-2`):* `IoT Core` (500k msgs, 2.25M conn-min/mo 12m), `AppSync` (250k queries/updates, 600k conn-min/mo 12m), `Location Service` (3m trial: 500k tiles, 30k requests), `Rekognition` (12m/credit-covered, `DetectText`/`DetectLabels` in Sydney), `EventBridge` (14M scheduled invocations/mo), `Polly` (5M std chars/mo, `hi-IN`/`en-IN`).
