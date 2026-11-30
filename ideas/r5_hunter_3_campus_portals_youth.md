# Round 5, Hunter 3: University Campuses, Youth, Competitive Exams, Career & Government Portals

**Date:** 29 Nov 2026 (~18:30 IST) | **Round 1 Deadline:** 30 Nov 2026, 23:59 IST (~29.5 hrs left) | **Demo Day:** 17 Dec 2026, IIT Bombay  
**Official Weights:** Bharat Impact (30%) | Working AWS Build (25%) | Innovation (25%) | Demo & Storytelling (20%)  
**Evidence Tags:** `PRIOR-FILE` = read directly from repo files (`judgement_ideas.md`, `final_judgement_r4.md`, `fable_final_pick.md`, `hunter_2_education_v2.md`); `SEARCH-ONLY` = verified via `search_web` grounding summaries & cited `.gov.in`/`.nic.in`/news URLs in this session (full raw PDFs not downloaded); `UNVERIFIED` = inference or unconfirmed.

---

## 0. Honest Executive Verdict: Can This Vertical Beat Meter Sach (82/100)?

**Yes — ONE concept can genuinely score ~87–88/100 at submission (with an honest ceiling of ~90/100 if tomorrow's 24-hour IIT Bombay + pan-India student audit hits N >= 65 real runs and clean benchmark accuracy), beating Meter Sach (82/100) on Impact, Build depth, Innovation, and Demo reliability.**

* **Rank #1 Pick: `FormKavach` (फ़ॉर्म कवच) — Zero-PII Cross-Document, Crucial-Date & Face-Match Pre-Flight Engine + Live Portal Rejection Radar.**
  * **Score:** **87/100** (Impact **26/30**, Build **22/25**, Innovation **21/25**, Demo **18/20**; ceiling **89–90** with N >= 65 real campus/India runs + 30-case accuracy table by 30 Nov 20:00).
  * **Why it beats Meter Sach (82):**
    1. **Universal Youth & Family Pain (No Hardware, No Mains Hazard):** Every Indian household with a teenager/young adult navigates competitive exams (JEE, NEET, CUET, UPSC, SSC, GATE, RRB — **~4–5+ crore applications/yr**), scholarships (**~1.09 crore** Post-Matric scholarships/yr), or **APAAR ID** (**26.35 crore** IDs). Unlike Meter Sach (where 80%+ meters pass and users must switch off their home MCB in a dark meter box), **FormKavach catches real silent disqualifiers on the spot and auto-fixes assets in 45 seconds**.
    2. **Solves All 3 Flaws That Capped `Scholarship Doctor` (73 COND):** (a) Eliminates Paid-Plan Textract via **client-side `PDF.js`** on DigiLocker/CBSE/e-District PDFs + Free-Plan Rekognition (`DetectFaces`/`CompareFaces`/`DetectText`) on non-PII visual assets; (b) **Zero-PII architecture** — raw Aadhaar/marksheet PDFs never leave the browser; only anonymized boolean error codes hit DynamoDB/AppSync; (c) Anchors rules on **verifiable national exam & central DoPT/UIDAI circulars** rather than opaque state scholarship portals.
    3. **Genuine AWS Depth (100% Free Plan in `ap-southeast-2`):** Uses **Step Functions** (deterministic 5-stage compliance workflow), **Rekognition** (`DetectFaces` 75% face/glare/ears + `CompareFaces` live selfie vs old Aadhaar risk + `DetectText` UPSC Name/DOP & SSC ALL-CAPS signature check), **AppSync** (live anonymized rejection radar), **EventBridge + SES** (April-1 OBC-NCL/EWS renewal & correction-window reminders), **Polly (`hi-IN`)** (spoken Hindi fix guide), and **S3 + CloudFront + API Gateway + Lambda + DynamoDB**.
    4. **Instant 24-Hour Real Data:** Tomorrow on IIT Bombay campus + college/coaching WhatsApp groups across India, 50–80+ real students can audit their actual exam/scholarship bundles in 60 seconds (zero-PII!) to measure **real hidden-defect rate** and **before/after time**.

* **Rank #2 Pick: `KirayaKavach` (किराया कवच) — Student PG/Hostel Deposit Shield, Sub-Meter Tariff Audit & Move-In Visual Ledger.**
  * **Score:** **79/100** (Impact **22/30**, Build **21/25**, Innovation **19/25**, Demo **17/20**).
  * **Why #2 (does NOT beat Meter Sach):** Real acute pain across Kota/Delhi/Bengaluru/Pune/Mumbai (**8–12 million** student bed shortage, **₹1.26 lakh crore** locked in metro deposits, **₹12–15/unit** PG electricity markups), but narrower Bharat reach than nationwide exam/scholarship aspirants, move-in/move-out visual apps exist abroad (`RentCheck`, `Deposit Defender`), and tenancy rules are fragmented by state (Model Tenancy Act is not uniform law).

* **Why Nothing Easily Hits 95+ in 29 Hours (Brutal Honesty):** A true 93–95/100 requires *longitudinal outcome proof* (e.g., tracking 500 aspirants through actual admit-card issuance or recovering deposits over a 30-day cycle) and *official portal API integration* (impossible without institutional MoUs). **87–90/100** with real N >= 65 IITB+India before/after error measurements is the highest *honest* score achievable by 30 Nov 23:59 IST.

---

## 1. Step 1: 10 Raw Concepts & Hard Kill Filters

| # | Concept (2-line pitch) | Verified Incumbent Check (`SEARCH-ONLY`) | Fate & Kill/Survive Rationale |
|---|---|---|---|
| **1** | **FormKavach:** Zero-PII cross-doc identity (`PDF.js`), OBC-NCL/EWS crucial-date & Central-format validator, Rekognition photo/selfie-vs-Aadhaar/sig compliance + browser auto-fix + AppSync live error radar. | `ExamFormTools.in`, `PhotoResizer.in`, `ExamMint.in` only resize/crop/compress images. `StudentSetu.in` only asks manual OBC/EWS income questions. `Surepass`/`IDfy` are B2B enterprise SDKs. `openbharatocr`/`pramana` are raw GitHub libs. **No unified consumer pre-flight + auto-fix + telemetry tool found.** | **SURVIVES -> DEEP-DIVE #1 (87–90/100)**. Massive scale, zero hardware, zero PII, deep Free-Plan AWS, high campus testability in 24h. |
| **2** | **KirayaKavach:** Student PG/hostel move-in vs move-out visual defect ledger (SHA-256 + Rekognition `DetectLabels`), state tenancy/CCPA clause audit, sub-meter slab overcharge check & NCH/e-Jagriti kit + locality index. | `NoBroker` & `RentOk` are landlord/operator-side; `RentenPe` is rent financing; `Deposit Defender`/`Rental InspeKtor`/`RentCheck` are foreign (no Indian state tenancy/sub-meter/NCH-e-Jagriti logic). | **SURVIVES -> DEEP-DIVE #2 (79/100)**. Strong student/youth pain, testable at IITB/Powai/Kota PGs tomorrow, slightly narrower than #1. |
| **3** | **NaamSetu (Standalone):** APAAR ID / NSP / MahaDBT / UP Scholarship name-mismatch & Aadhaar-NPCI DBT unblocker. | NSP VANI chatbot, UIDAI myAadhaar, Buddy4Study guides (`PRIOR-FILE`, `SEARCH-ONLY`). No standalone cross-doc matcher found. | **FOLDED INTO #1 (`FormKavach`)**. Same 3-doc identity graph (10th Marksheet + Aadhaar + Caste/Bank); merging doubles Bharat Impact without splitting focus. |
| **4** | **BondSach / OfferTruth:** Placement employment-bond Sec 27/74 audit, CTC-to-in-hand X-ray, AIPC revoked-offer & NATS/PMIS stipend tracker. | **Crowded:** `TrustScanAI.in` already audits Indian offer letters/CTC/fake HR/seals; `ContractShield.in` specifically audits Indian employment bonds (Sec 27/74); `Switchly` & `6figr` compare CTC/offers. | **KILLED.** Direct incumbents exist (`TrustScanAI`, `ContractShield`); Judge R4 already penalized `Offer Check` (62/100) for narrow English campus audience. |
| **5** | **CoachingWapsi / EMI-Shield:** CCPA 2024 pro-rata coaching refund + NBFC auto-debit NACH revocation + NCH/RBI CMS kit. | NCH 1915, CCPA guidelines, static legal blogs (`nyaykar.in`, `legalrecovery.in`). | **KILLED.** Narrower dropout cohort; structurally repeats the saturated "rights JSON + clock + PDF letter" pattern capped at Innovation 15/25 in Rounds 1–4. |
| **6** | **Vidyalaxmi-Kavach:** Education loan <=₹7.5L illegal-collateral detector & PM-Vidyalaxmi / CSIS subvention audit + RBI Ombudsman kit. | `VidyaLakshmi`/`PM-Vidyalaxmi`, `GyanDhan`, `GradRight`, RBI CMS. | **KILLED.** Only ~20.63 lakh active loan accounts nationwide (small vs 5+ cr exam/scholarship users); saturated grievance-letter pattern. |
| **7** | **CounsellingGuard:** JoSAA / NEET MCC / State CET multi-round seat-forfeiture & ₹10L–₹50L medical rural-bond simulator. | `Formity.ai`, `Allen`, `Shiksha`, `CollegeDekho`, Reddit/Quora sheets. | **KILLED.** **Off-season at Demo Day (17 Dec 2026)** — counselling runs June–Sept (exact kill reason for `RTE Saathi` at 51/100 in R4). |
| **8** | **DegreeClock (UGC 180-Day Tracker):** University delayed marksheet/degree 180-day clock + revaluation/grace-mark ordinance engine. | UGC e-Samadhaan, CPGRAMS. | **KILLED.** Ordinances vary across 1,100+ universities (unverifiable in 24h) + saturated "rights clock" pattern. |
| **9** | **KamaiGuard:** Youth freelancer / student-creator invoice, TDS (194J/194C) & Udyam-to-MSEFC Samadhaan 45-day compound-interest engine. | `RazorpayX`, `Refrens`, `Cleartax`, `Zoho Invoice`. | **KILLED.** Narrow tech/freelance urban youth niche (fails Bharat Impact); crowded fintech invoicing incumbents. |
| **10** | **SahiDegree:** Fake university (UGC 32-list) & illegal EdTech degree-franchise (UGC-DEB) verifier. | UGC official fake-university & DEB lists, `Shiksha`, `CollegeDunia`. | **KILLED.** Thin one-off lookup, trivial AWS complexity, zero retention or measurement depth. |

---

## 2. Deep-Dive #1 (THE PICK): `FormKavach` (फ़ॉर्म कवच)

### 2.1 One-Line Pitch
*Millions of Indian youth lose an exam attempt or a ₹30,000 scholarship over a 10-day photo stamp, a miniature signature, an expired April-1 OBC-NCL/EWS certificate, or a child-photo Aadhaar mismatch. FormKavach runs a **60-second Zero-PII pre-flight audit** locally in your browser + AWS Rekognition, auto-fixes your photo & signature, maps exact Aadhaar-vs-10th fixes in Hindi audio, and powers a live Bharat Portal Error Radar.*

### 2.2 Verified Problem, Rules & Nationwide Scale
* **Massive Recurring Population (`SEARCH-ONLY` verified 2025–2026 figures):**
  * **Competitive Exams:** NEET-UG ~**22.79 lakh** (2026) / 24 lakh (2024–25); JEE Main ~**15.38 lakh unique / 16+ lakh applications** (2026); CUET-UG **15,68,866** registered (2026); UPSC CSE **9,37,876** applied (2025, PIB); SSC major cycles **30–50+ lakh**; RRB national drives **1–1.5+ crore** applications.
  * **Scholarships & Student DPI:** **~1.09 crore** Post-Matric/higher-ed scholarships in FY 2025–26 (PIB: ~48L SC, ~36L OBC/EBC/DNT, ~24L ST); **26.35 crore** verified APAAR IDs generated (PIB/MoE 2026).
  * **Document & Identity Failure Evidence:** Maharashtra UDISE+ reported **2.08 lakh** school students failing Aadhaar validation (`PRIOR-FILE` & `SEARCH-ONLY`, Careers360 / Lok Sabha reply); Prayagraj scrutiny flagged **4,798 UP OBC** scholarship forms rejected; SSC regional portals routinely publish dedicated *"List of rejected candidates due to blurred photograph / miniature signature / without signature"* PDFs (`SEARCH-ONLY`, `ssc.gov.in`).
* **Exact Verified Portal Traps Encoded (`SEARCH-ONLY` from official portals):**
  1. **UPSC (`upsconline.nic.in` / `upsc.gov.in`):** Photo **<= 10 days old**, candidate **Name + Date of Photo (DOP)** printed on strip, **75% (3/4th) face coverage**, both earlobes visible, 350×350 to 1000×1000 px, 20–200/300 KB JPG. **Triple Signature:** sign **3 times vertically** in **black ink** on plain unlined white paper in one file (20–100 KB, ~350–500 px, exact filename `signature.jpg`).
  2. **SSC (`ssc.gov.in`):** Mandatory **live webcam/app photo** (plain background, no cap/glasses/mask); Signature **10–20 KB** JPG (~6.0 × 2.0 cm), **>= 80% bounding-box fill** (anti-miniature rule), sharp dark ink, **no ALL-CAPS/block letters**.
  3. **NTA NEET / JEE / CUET (`nta.ac.in`):** JEE white background, ~80% face+ears, 10–300 KB JPG. **Live photo vs Aadhaar e-KYC matching:** mismatches (e.g., childhood Aadhaar photo vs current adult appearance) require **Annexure-VI** attestation by School Principal / Class-I Gazetted Officer + physical copy at exam center.
  4. **GATE (`iitg.ac.in`):** **60–70% face coverage**, white background, zero lens glare/tinted glasses, 5–600 KB JPG.
  5. **OBC-NCL / EWS Crucial Date & Format (`josaa.nic.in` / DoPT):** Certificate must be issued **on or after April 1** of the target financial year and **on or before the exam's crucial closing date**; must be **Central Government DoPT format** (not State format) & signed by competent revenue authority (Tehsildar / SDO / DM).
  6. **Aadhaar-Marksheet-APAAR-DBT Graph (UIDAI SOP / `scholarships.gov.in`):** Letter-for-letter match across 10th Marksheet ↔ Aadhaar ↔ Caste/Income ↔ Bank Passbook; **UIDAI SOP dictates fixing Aadhaar using the Class 10 board certificate** (faster/permanent) rather than fighting education boards.

### 2.3 Incumbent Audit & Exact Unserved Gap
| Existing Tool / Portal | What It Actually Does (`SEARCH-ONLY`) | What Fails / Unserved Gap |
|---|---|---|
| `ExamFormTools.in`, `PhotoResizer.in`, `ExamMint.in` | Crop/resize single photos & signatures to KB/pixel presets; add Name+DOP; basic client-side photo compare. | Zero cross-document identity check; zero OBC-NCL/EWS April-1 crucial-date or Central-vs-State audit; zero Rekognition `CompareFaces` vs Aadhaar e-KYC risk + Annexure-VI; zero signature 80%-box / ALL-CAPS / UPSC triple-signature verification; zero live error telemetry. |
| `StudentSetu.in` | Manual questionnaire for OBC-NCL/EWS income/asset eligibility. | Does NOT inspect actual issued certificate PDFs for crucial dates, Central DoPT wording, or authority rank; does not check exams/photos/signatures/names. |
| `Surepass` / `IDfy` / `OnGrid` | Paid B2B enterprise KYC APIs for lenders/HR. | Not accessible or free for students/cyber cafes; stores/transmits KYC PII. |
| `openbharatocr` / `pramana` (GitHub) | Raw open-source OCR libraries / SIH code repos. | Not deployed consumer product; server-side OCR leaks PII. |
| Official Portals (NSP VANI, `ssc.gov.in`, `nta.ac.in`) | Reject *after* submission/scrutiny or freeze live capture without explaining the workaround. | Zero cross-portal pre-flight or localized audio fix guidance. |

### 2.4 Technical Core & Innovation (Zero-PII Hybrid Architecture)
1. **Zero-PII Browser Boundary (DPDP-Safe by Construction):**
   * **Digital PDFs (DigiLocker, CBSE/State Marksheets, e-District OBC/EWS/Income, e-Aadhaar):** Parsed **100% locally in-browser via `PDF.js`**. Text extraction, Aadhaar number masking (`XXXX-XXXX-1234`), Verhoeff validation, and Indic transliteration/initial matching (`Md` ↔ `Mohd` ↔ `Mohammad`, `R. K.` ↔ `Rajesh Kumar`, `Sh.`/`Late` stripping, token-order permutation, Levenshtein distance) execute in client JS / stateless memory — **zero raw PDFs, names, or Aadhaar numbers ever reach S3 or DynamoDB**.
   * **Fallback for Paper Certificate Photos:** Client-side `Tesseract.js` OR user-cropped **non-PII date/header strip** (excluding name/ID) sent ephemerally to Rekognition `DetectText`, plus 4-field quick confirm.
2. **AWS Rekognition Visual Compliance Gates (`ap-southeast-2`, Free Plan):**
   * **`DetectFaces` on Exam Photo:** Measures exact face bounding-box area % (validating UPSC 75% / GATE 60–70% / JEE 80%), `Eyeglasses`/`Sunglasses` + eye-region brightness variance (glare trap!), `EyesOpen`, head `Pose` (yaw/pitch/roll), `Quality.Sharpness`, `Quality.Brightness`, and border pixel uniformity (white/light background check).
   * **`DetectText` on Exam Photo & Signature:** Verifies Name + DOP white strip presence & parses DOP date against the **10-day UPSC recency rule**; scans signature crop to reject **ALL-CAPS/block letters** (SSC/IBPS ban!), checks **>= 80% ink bounding-box fill** (SSC anti-miniature rule) and **3-stack vertical ink bands** (UPSC triple-signature rule!).
   * **`CompareFaces` (Strictly Opt-In Ephemeral Selfie vs Old ID Face Crop):** User selects current selfie + cropped face-only square from old Aadhaar on-device (bytes transmitted in RAM to Lambda -> Rekognition `CompareFaces` -> immediately discarded, 0 S3/DB storage). If similarity < threshold (e.g., <80%), flags **NTA/UPSC Live-Capture Mismatch Risk** and outputs **Annexure-VI Attestation Checklist** or **Aadhaar Biometric Photo Update**.
3. **Deterministic 1-Click Browser Auto-Fixer:** Auto-crops around `DetectFaces` bounding box to hit exact 75% face coverage, replaces noisy background edges with clean off-white `#FAFAFA` (labelled "preview check"), renders UPSC Name + DOP footer strip, trims signature margins to >= 80% box fill, and runs binary-search JPEG quality encoding to hit exact byte brackets (e.g., **10–20 KB** SSC sig / **20–50 KB** photo).
4. **Live AppSync "Bharat Portal Error & Crucial-Date Radar":** Every completed check emits ONLY `{portal_id, state_code, error_codes[], pass_bool, duration_ms}` via AppSync GraphQL mutation -> live real-time dashboard showing top active failure modes nationwide (with `n >= 5` suppression per state/portal).

### 2.5 AWS Free Plan Architecture (`ap-southeast-2`, Sydney — Zero Paid-Plan Services)
```
[Student Phone / Cyber Cafe Browser (PWA, <350 KB, EN + Hand-Written HI)]
  │ 1. PDF.js local extract + PII mask + Cross-Doc Transliteration Graph
  │ 2. Canvas face/sig pre-crop + Deterministic JPEG KB/Crop Auto-Fixer
  ▼
[S3 + CloudFront (HTTPS static PWA + Pre-baked Polly HI Audio + Open Error JSON)]
  │
[API Gateway HTTP API (throttled)] ──▶ [AWS Step Functions: PreFlightPipeline (Free 4k transitions/mo)]
                                          ├──▶ [Lambda: Gate-1 Visual CV] ──▶ [Rekognition: DetectFaces, DetectText, CompareFaces (ephemeral RAM, 0 stored PII)]
                                          ├──▶ [Lambda: Gate-2 Portal & Crucial-Date Rules JSON] (UPSC/SSC/NTA/GATE/NSP/APAAR)
                                          ├──▶ [Lambda: Gate-3 Action Kit + Hindi Plan] ──▶ [Polly hi-IN (Aditi) cached MP3 in S3] (+ Bedrock Nova optional, OFF by default)
                                          └──▶ [Lambda: Gate-4 Anonymized Telemetry] ──▶ [DynamoDB (Aggregates + TTL Cases)] ──▶ [AWS AppSync Live Radar]
[EventBridge Daily Rule] ──▶ [Reminder Lambda] ──▶ [SES (Sandbox pre-verified): April-1 OBC/EWS Renewal & Correction-Window Alerts]
[CloudWatch Logs/Alarms + AWS Budgets ($5/$10)] | IaC: AWS SAM
```
* **Why Zero Paid-Plan Risk:** Textract, Transcribe, Translate, SMS, Kinesis are **completely avoided**. Every single service (`S3`, `CloudFront`, `API Gateway`, `Lambda`, `Step Functions`, `Rekognition`, `DynamoDB`, `AppSync`, `EventBridge`, `SES`, `Polly`, `CloudWatch`, `Budgets`) is explicitly on AWS's Free Plan list and verified in `ap-southeast-2`.
* **Fail-Safe Fallbacks:** If Rekognition Free Tier (1,000 calls/mo/group) throttles -> browser Canvas + MediaPipe/OpenCV-lite heuristic runs locally; if AppSync drops -> 3s HTTP polling; Bedrock OFF by default (deterministic hand-written Hindi/English templates always run).

### 2.6 24-Hour Campus-to-Bharat Validation & Build Plan (29 Nov 19:00 -> 30 Nov 23:59 IST)
* **Measured Impact Experiment (Campus + Pan-India WhatsApp Network, Target N >= 60 real students):**
  1. **Real Audit Discovery Rate:** Recruit 60+ IIT Bombay hostel students + coaching/college peers across 8+ states to run their actual GATE/UPSC/CAT/JEE/Scholarship bundles in Zero-PII browser mode. Log anonymized error breakdowns (e.g., *"% with >=1 fatal/warning issue, split by Crucial Date/Format, Name Mismatch, Sig 80%/CAPS, Photo/Glare/DOP, Selfie-vs-Aadhaar risk"*).
  2. **Before/After Stopwatch Test (N = 8 volunteers):** Time to manually verify 1 exam + 1 scholarship rulebook + format photo/sig vs FormKavach end-to-end (target: >18 min -> <90 sec).
  3. **Ground-Truth Benchmark (N = 30 labeled fixtures):** Test engine accuracy against 30 synthetic/specimen documents built directly from official UPSC/SSC/NTA/DoPT guidelines (report exact accuracy & false-alarm rate!).
* **Team Split (4 students, ~15–16h each):**
  * **P1 (Rules + Cross-Doc Engine):** Portals JSON (`UPSC_CSE`, `SSC_CGL`, `NTA_NEET`, `NTA_JEE`, `GATE`, `NSP_APAAR`) with official citations + `PDF.js` local parser + Indic transliteration/initial matcher + 30-case test suite.
  * **P2 (AWS Backend + IaC):** SAM template (`ap-southeast-2`), Step Functions workflow, Rekognition Lambda (`DetectFaces`/`DetectText`/`CompareFaces`), DynamoDB aggregates + AppSync live subscription, EventBridge+SES April-1 reminder, Polly `hi-IN` audio cache, Budgets alert.
  * **P3 (Frontend PWA + Browser Auto-Fixer):** EN/HI UI, live camera/upload capture, Canvas cropper (75% face / white margin / Name+DOP strip / binary-search KB compression), Annexure-VI / Aadhaar-update kit PDF (`jsPDF`), AppSync live radar UI.
  * **P4 (Field Evidence + Video + Deliverables):** Run N >= 60 student audits tonight/tomorrow morning, stopwatch baseline test, 3–5 consented student quotes, Idea Brief, Build Summary, <3:00 demo video (record by 17:00 IST), Google Drive submission by 21:30 IST.

### 2.7 3-Minute Demo Beat-by-Beat (Round 1 Video & 17 Dec IITB Stage)
1. **0:00–0:25 (Hook):** "Every year, 5+ crore Indians apply for NEET, JEE, UPSC, SSC, RRB, and scholarships. Not everyone fails the exam — lakhs lose attempts or ₹30,000 scholarships *before the exam* to invisible portal rules." Cite verified rules & Maharashtra 2.08L / UP 4,798 / SSC rejection notices.
2. **0:25–1:15 (Live Multi-Trap Catch):** Select `UPSC CSE + NSP Scholarship`. Drop a student's real-style bundle (a `PDF.js`-parsed 10th marksheet `R. K. Sharma`, e-Aadhaar `Rajesh Kumar Sharma`, an OBC-NCL PDF dated `12-Feb-2026` *before* April 1, a glasses-glare selfie, and a tiny ALL-CAPS signature). Show **Zero-PII badge** ("Raw PDFs stayed on device"). Watch **AWS Step Functions + Rekognition** light up 5 red flags in 4 seconds: *(1) OBC-NCL pre-April 1 FY invalid; (2) Initials mismatch -> fix Aadhaar via 10th marksheet; (3) Glasses glare + missing Name/DOP strip; (4) Signature fails SSC 80% & UPSC triple-black-ink rules; (5) `CompareFaces` 68% vs old Aadhaar photo -> NTA Annexure-VI warning!*
3. **1:15–1:55 (1-Click Auto-Fix + Hindi Audio):** Tap **Auto-Fix All** -> browser crops face to 75%, adds Name+DOP strip, hits exact KB, exports clean signature/Annexure checklist. Amazon Polly speaks the step-by-step fix in clear Hindi. Tap **Set April-1 Renewal Alert** -> SES reminder fires live.
4. **1:55–2:35 (Live AppSync Radar & Real Campus Data):** Cut to the **Bharat Portal Error Radar** updating in real time via AppSync (`N = 65+` real IITB + pan-India student checks gathered in 20h, showing actual top error %s and before/after stopwatch reduction!).
5. **2:35–3:00 (Honest Limits + Architecture):** 10s AWS Free-Plan diagram. Honest note: *"Zero PII stored; screening aid only — final acceptance rests with exam authorities."* Close: **"Don't fail the form before you write the exam."**

### 2.8 Riskiest Assumptions, Fallbacks, Privacy & Honest Score
* **Risks & Kill-Criteria:**
  1. *Scanned image PDFs fail `PDF.js` text extraction:* Fallback = `Tesseract.js` client-side OR 4-field manual verify + cropped header `DetectText` (never stall on blurry photos).
  2. *Aadhaar `CompareFaces` privacy optic:* Make it **100% opt-in**, crop face-only on device in RAM, 0 S3/DB storage, clear consent banner. Even if disabled, the other 4 gates deliver full value.
  3. *False-assurance legal risk:* Every rule cites official notification URL + "Screening aid only — verify final brochure" banner.
  4. *Kill-criteria:* If Rekognition or Step Functions fails in `ap-southeast-2` by Hour 3 -> verify permissions immediately; browser heuristics + Lambda rules keep 80% of the value as fallback.
* **Harsh Official Rubric Self-Score:**
  * **Bharat Impact: 26/30** — Hits ~5+ crore annual exam/scholarship/APAAR families nationwide (rural + urban), real 24h campus+India error measurements; capped at 26 because final exam-season admit-card outcomes cannot be measured in 29h.
  * **Working AWS Build: 22/25** — 100% Free Plan (`ap-southeast-2`), zero Paid-Plan crutches, meaningful orchestration (Step Functions + Rekognition 3 APIs + AppSync + EventBridge/SES + Polly + DynamoDB + S3/CloudFront).
  * **Innovation: 21/25** — Novel Zero-PII browser-`PDF.js` + AWS CV/Step-Functions architecture unifying cross-document transliteration, April-1 crucial-date rules, live-photo-vs-Aadhaar face risk, deterministic auto-fix, and live portal error telemetry (far beyond `ExamFormTools` resizers or `StudentSetu` calculators).
  * **Demo & Storytelling: 18/20** — Relatable to 100% of judges/audience, zero hardware risk on stage, dramatic 20-second catch-and-fix + live AppSync counter.
  * **TOTAL: 87 / 100** *(honest ceiling **89–90/100** if N >= 65 real audits + 30/30 fixture benchmark land cleanly before freeze).*

---

## 3. Deep-Dive #2 (Runner-Up): `KirayaKavach` (किराया कवच)

### 3.1 One-Line Pitch
*Migrant students and young renters have over ₹1.26 lakh crore locked in rental deposits and face arbitrary move-out deductions and ₹12–15/unit PG electricity markups. KirayaKavach creates a tamper-proof move-in/move-out visual ledger (SHA-256 + Rekognition `DetectLabels`), audits rental/PG clauses against state tenancy & CCPA rules, checks sub-meter bill inflation, and builds a live campus locality Fairness Index.*

### 3.2 Verified Problem & Scale (`SEARCH-ONLY`)
* **Scale:** 4.3–5.3 crore higher-ed enrolment; university hostels house only **18–20%**, leaving an **8–12 million bed deficit** (Knight Frank / Colliers); >**₹1.26 lakh crore** locked in Indian urban rental deposits (IndiaToday/NoBroker).
* **Pain:** PG deposits in hubs like Delhi/Kota/Bengaluru/Pune run **₹10,000–₹30,000+**; private PG operators routinely charge **₹12–₹15/unit** on room sub-meters (New Indian Express / Patriot); students lose deposits to unreceipted "painting/damage" or illegal "no-refund" clauses.
* **Legal Complexity:** Model Tenancy Act (2021) proposes a **2-month deposit cap** and **1-month refund timeline**, *but* housing is a State List subject (UP adopted early; Karnataka/Maharashtra/Delhi differ — must encode state-by-state honestly!). Branded/managed PGs bundling food/laundry fall under Consumer Protection Act 2019 ("deficiency of service") via **NCH-1915** and **e-Jagriti** (₹0 filing fee up to ₹5 lakh).

### 3.3 Incumbents & Gap
* `NoBroker` & `RentOk`: Built for landlords/PG operators, not tenant-owned dispute defense.
* `RentenPe`: Rent financing/credit.
* `Deposit Defender`, `Rental InspeKtor`, `RentCheck`: Foreign apps lacking Indian state tenancy acts, PG sub-meter slab comparison, or NCH/e-Jagriti packs.

### 3.4 Architecture (100% Free Plan `ap-southeast-2`) & MVP
* **Visual Move-In/Move-Out Ledger:** Phone photos hashed client-side (`SHA-256`) + tagged via **Rekognition `DetectLabels`** (wall, AC, fan, bed, switchboard) + stored in private S3 (user-owned delete) with immutable **DynamoDB timestamp**. Side-by-side Move-In vs Move-Out diff highlights pre-existing wear vs new damage.
* **Clause & Sub-Meter Audit:** Local `PDF.js` / text agreement parser -> **Lambda deterministic rules** (5 hub states: MH, KA, DL, RJ, UP + CCPA PG/hostel rules) + DISCOM domestic slab checker (`₹12-15/unit` vs actual domestic slab).
* **Clock & Index:** **Step Functions / EventBridge** 30-day deposit return clock + **SES** itemized demand/NCH/e-Jagriti kit + **AppSync** anonymized locality PG fairness & average ₹/unit map (`n >= 5`, zero landlord names to avoid defamation). **Polly (`hi-IN`)** explains deductions/rights.
* **24h Campus Test:** Audit 30+ real IITB/Powai/Mumbai/Kota PG agreements and sub-meter bills from students tomorrow -> measure % with illegal/unfair clauses or electricity markups.

### 3.5 Honest Score: **79 / 100**
* **Bharat Impact: 22/30** — Strong youth/urban student impact, weaker rural/all-India "majority" fit than #1; cannot prove recovered deposits in 24h.
* **Working AWS Build: 21/25** — Clean Free-Plan serverless + Rekognition `DetectLabels` + AppSync + Step Functions.
* **Innovation: 19/25** — Move-in/out visual inspection exists globally; India-localized tenancy + sub-meter slab + cryptographic ledger + locality index is solid, though the demand-letter/clock half echoes R1–R4 patterns.
* **Demo & Storytelling: 17/20** — Relatable to hostel/PG students, less visceral than an instant exam-rejection rescue.

---

## 4. Head-to-Head Verdict & Immediate Execution Plan

| Criterion | **FormKavach (#1, Round 5)** | **Meter Sach (R4/Fable Pick)** | **KirayaKavach (#2, Round 5)** |
|---|---|---|---|
| **Bharat Impact (/30)** | **26** (5+ cr exam/scholarship/APAAR youth + families; 0 hardware) | **24** (all metered homes; 80%+ meters pass) | **22** (migrant PG/flat students & renters) |
| **Working AWS Build (/25)** | **22** (Step Functions, Rekognition x3, AppSync, EventBridge/SES, Polly, S3/CF) | **21** (browser LED math + Rekognition nameplate + Polly) | **21** (Rekognition `DetectLabels`, Step Functions, AppSync, S3/CF) |
| **Innovation (/25)** | **21** (Zero-PII `PDF.js` + CV/Step-Functions + crucial-date + selfie-Aadhaar + auto-fix + live radar) | **19** (LED camera counters exist abroad; Indian workflow new) | **19** (Foreign inspection apps exist; Indian tenancy+submeter+hash new) |
| **Demo & Storytelling (/20)** | **18** (20s live fail->auto-fix on phone/stage, zero hazard) | **18** (live kettle rig; electrical safety constraints) | **17** (contract + room photo diff; less urgent) |
| **HONEST TOTAL** | **87 / 100** *(ceiling ~90 with N>=65 audits)* | **82 / 100** *(ceiling ~85-86)* | **79 / 100** |

**Recommendation:** **Pivot from Meter Sach to `FormKavach` ONLY if the team commits tonight (29 Nov) to hitting Gate 1 (Rekognition + Step Functions in `ap-southeast-2` + `PDF.js` pipeline) by 09:00 tomorrow AND running >= 50–65 real student bundle checks across IITB + peer WhatsApp groups by 16:00 tomorrow.** With that real dataset and zero electrical/hardware stage risk, **FormKavach** becomes the strongest all-round contender in the pool.

### First-2-Hour Checklist (Tonight, 29 Nov)
1. Confirm AWS account region (`ap-southeast-2`), Budgets alert ($5/$10), SES verified emails, and run 1 smoke test each for **Rekognition (`DetectFaces`, `DetectText`, `CompareFaces`)**, **Step Functions**, **AppSync**, and **Polly (`hi-IN`)**. Leave Bedrock OFF unless needed.
2. Lock the 6-portal rules JSON directly from official pages (`upsc.gov.in`, `ssc.gov.in`, `nta.ac.in`, `iitg.ac.in` GATE, `josaa.nic.in` April-1 OBC/EWS, `scholarships.gov.in` / UIDAI SOP) with clickable source links.
3. Build the 30-case compliance test harness first so every UI/auto-fix tweak stays 30/30 deterministic.
4. Send the Zero-PII beta link to 5 IITB hostel wings & alumni/coaching groups by tomorrow 10:00 IST to collect N >= 65 real anonymized audits before 17:00 video recording!

---

## 5. Sources Verified via Search Grounding (`SEARCH-ONLY`) & Prior Repo Files (`PRIOR-FILE`)
* **Prior repo analyses read:** `problem_statement.txt`, `ideas/hunter_2_education_v2.md`, `ideas/judgement_ideas.md`, `ideas/r4_inventor_3_participatory.md`, `ideas/final_judgement_r4.md`, `ideas/fable_final_pick.md`.
* **Official/Primary & News URLs surfaced in `search_web` grounding (`SEARCH-ONLY`):**
  * `upsconline.nic.in` / `upsc.gov.in` (UPSC photo 75% face, Name+DOP <=10 days, triple black-ink vertical signature 20–100 KB)
  * `ssc.gov.in` (SSC live photo capture, signature 80% box rule, 10–20 KB, regional rejection lists)
  * `nta.ac.in` (JEE 80% face+ears, NEET/NTA live-photo vs Aadhaar mismatch Annexure-VI attestation)
  * `iitg.ac.in` (GATE 60–70% face coverage, glare rules)
  * `josaa.nic.in` / DoPT summaries (April 1 financial-year & crucial-date OBC-NCL/EWS Central format rules)
  * `scholarships.gov.in` / `uidai.gov.in` / `cbse.gov.in` (NSP OTR, Aadhaar name/biometric update SOP, APAAR sync)
  * `pib.gov.in` (UPSC 9,37,876 applicants 2025; ~1.09 crore scholarships FY 2025–26; 26.35 crore APAAR IDs; Model Tenancy Act)
  * `docs.aws.amazon.com` / `aws.amazon.com` (Rekognition `ap-southeast-2` & Free Tier 1,000/mo/group, Step Functions 4,000 free transitions/mo, AppSync Free Tier)
  * Incumbent checks: `examformtools.in`, `photoresizer.in`, `exammint.in`, `studentsetu.in`, `trustscanai.in`, `contractshield.in`, `switchly.in`, `clearround.ai`, `rentok.com`, `nobroker.in`, `rentenpe.com`, `github.com` (`openbharatocr`, `pramana`).
  * PG/Rental & Education reports: Knight Frank / Colliers (8–12M student bed deficit, 18–20% hostel coverage), IndiaToday/NoBroker (₹1.26L Cr deposits), New Indian Express / The Patriot (₹12–15/unit PG electricity), Careers360 / Lok Sabha reply (Maharashtra 2.08L Aadhaar failures), UP Prayagraj 4,798 OBC scholarship rejections.
