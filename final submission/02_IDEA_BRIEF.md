# KarzSach (कर्ज़ सच): Idea Brief

- **Tagline:** See the true cost of an EMI or loan *before* you tap Accept.
- **Competition:** Techfest IIT Bombay 2026-27 — Campus to Cloud (sponsored by AWS)
- **Techfest Team ID:** `TM-B50F8A77C68`
- **Live AWS Prototype:** https://d23y7993a3seh5.cloudfront.net (`ap-southeast-2`, AWS Free Plan)
- **Public GitHub Repository:** https://github.com/bhavy09112/karzsach
- **AWS Builder Center Alias:** Check your `@alias` on https://community.aws (AWS Project ID: `289981265248`)

---

## 1. The Problem

Every day across India, first-time borrowers and shoppers tap **"0% No-Cost EMI"** at checkout or accept loan Key Facts Statements (KFS) under counter pressure. The advertised rate reads **0%**, while the real cost hides in three places:

1. An **instant cash discount forfeited** by paying via EMI instead of upfront.
2. **Processing fees + 18% GST** added upfront or via billing.
3. **18% GST charged monthly on the interest component**, even when the merchant discounts the headline base interest.

The Reserve Bank of India (RBI) noted back in 2013 that "zero-interest / no-cost EMI" camouflages cost elsewhere (RBI circular dated 17 September 2013, reported by *Business Standard*). Borrowers also struggle to verify whether a digital lending app is linked to an RBI-regulated entity, whether a quoted foreclosure fee violates the January 2026 ban on floating-rate prepayment charges, or whether their KFS includes mandatory disclosures.

**Measured national context (public sources):**
- Roughly **690 million active retail loan accounts** across India (CRIF High Mark *India Lends*, Q3 FY26).
- The RBI Ombudsman received **13.34 lakh complaints in FY2024-25**, with **loans and advances the single largest category at 29.25%** (RBI Ombudsman Annual Report).
- **46% of credit-active consumers** held at least one NBFC loan by June 2026 (TransUnion CIBIL).

---

## 2. Who It Is For

- Students, young earners, and families purchasing smartphones, laptops, or appliances via checkout EMI in stores or online.
- First-time personal/consumer loan borrowers reviewing bank/NBFC Key Facts Statements on mobile phones (`375 px` viewport, English + Hindi).
- Household decision-makers (parents, spouses, trusted friends) asked for a second opinion before committing.

---

## 3. How KarzSach Works

1. **Checkout X-Ray (`/checkout` -> `/result`):**
   - Upload a checkout screenshot (sent directly to S3 via presigned URL, processed by **AWS Step Functions + Amazon Rekognition `DetectText`** and checked by a deterministic conservation gate) or type five numbers.
   - Computes exact reducing-balance XIRR/APR and itemises every rupee of hidden cost.
   - **Verified sample output:** On a ₹79,900 phone over 9 months at ₹8,878/month (15% bank subvention rate, ₹4,000 lost instant discount, ₹299 processing fee), marketed at **0%**, KarzSach reports **17.59% true effective APR** and **₹5,212.01 total hidden cost** (₹4,000 discount lost + ₹352.82 fee incl. GST + ₹859.17 GST on interest).
   - **Verified live Rekognition OCR check:** On a synthetic 750×1000 mobile checkout PNG uploaded to S3 in `ap-southeast-2`, live AWS Step Functions + Rekognition `DetectText` returned `ocr_status: CONSERVATION_OK` (`confidence: 0.98`, `pipeline_source: step_functions_rekognition`).

2. **Browser-Local KFS PDF Audit with Zero-PII Masking (`/kfs`):**
   - KFS PDFs are parsed **inside the user's browser** using `pdf.js`; PAN, Aadhaar, phone numbers, and account numbers are masked locally before any API payload leaves the phone.
   - Checks the **7 RBI KFS disclosures (`RBI/2024-25/18`)** and applies the **January 2026 prepayment charge ban (`RBI/2025-26/64`) accurately to floating-rate loans only** (never misclassifying disclosed fixed-rate fees as illegal).

3. **Lender Verification, Flat-Rate Converter, Cooling-Off & Dispute Kit (`/check`, `/cooling-off`):**
   - Searches a **51-entry curated RBI DLA registry** seeded into **Amazon DynamoDB** and converts *"1.5% per month flat"* quotes into true annual reducing APR.
   - Explicitly avoids false assurance: unlisted apps display an honest *"not in our curated subset is not proof of legality"* notice with a direct link to RBI's official CIMS directory.
   - Generates a downloadable **`.ics` cooling-off exit reminder** (plus optional EventBridge Scheduler + SES alert) and a ready-to-send **grievance letter** citing RBI circulars and the 30-day RBI CMS escalation path.

4. **Bilingual Hindi Voice & Live Second Opinion (`/result`, `/room/:id`):**
   - Speaks the verdict summary in Hindi (`hi-IN` neural voice **Kajal** via **Amazon Polly**, falling back cleanly to device speech synthesis when offline).
   - Creates a shareable co-buyer second-opinion room (`POST /cobuyer-room`, 24-hour TTL in DynamoDB) for family review.

5. **Privacy-Preserving APR Fairness Index (`/index`):**
   - Aggregates real, non-demo audits only (`demo_flag=false`), keeps curated benchmark examples strictly separated, and suppresses any category cell with fewer than `k = 5` real audits.

---

## 4. Impact & Honest Verification Scope

- **Deterministic financial & legal accuracy:** Zero LLMs compute interest, GST, APR, or RBI rule verdicts; Python pure-math logic is cross-checked by 71 backend tests against independent bisection calculations, alongside 32 passing frontend unit tests.
- **Zero-PII architecture:** Server middleware rejects PAN/Aadhaar-shaped inputs with `HTTP 400 PII_DETECTED`; S3 screenshots expire automatically in 24 hours; audit records enforce DynamoDB TTL.
- **Public Fairness Index readiness:** Aggregates only verified non-demo runs (`demo_flag=false`) once a category meets `k >= 5` audits; benchmark examples remain strictly separated.

---

## 5. Differentiation

Unlike desktop-only browser extensions limited to specific e-commerce portals, KarzSach works on **any mobile phone, any retail counter quote, any screenshot, and any lender PDF**, combining local browser PII masking, Hindi voice output, fixed-vs-floating RBI rule precision, second-opinion family review, and a privacy-gated Fairness Index on the AWS Free Plan.

---

## 6. Honest Limitations

- Educational screening tool, not licensed financial or legal advice.
- Curated RBI DLA table covers 51 major entities because RBI's official directory has no public bulk API; users are directed to RBI CIMS for exhaustive lookup, and officer phone/name fields were intentionally removed to prevent stale contact data.
- Real-world blurry/skewed phone photo OCR accuracy depends on screenshot legibility (verified live on clean PNG text via AWS Rekognition `DetectText`, with editable numeric confirmation fields whenever conservation fails).
- `POST /cobuyer-room/{id}/respond` currently has a `Decimal` JSON serialization bug in live AWS Lambda (`CoBuyerFunction`) flagged from live contract testing, while room creation, retrieval, and local SSE mode work.
