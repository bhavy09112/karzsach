# KarzSach (कर्ज़ सच): Build Summary (AWS Services & Why)

- **Techfest Team ID:** `TM-B50F8A77C68`
- **Public GitHub Repository:** https://github.com/bhavy09112/karzsach
- **Selected Region:** `ap-southeast-2` (Sydney)
- **Plan:** AWS Free Plan (`accountPlanType: "FREE"`, Verified `$0.00` spend; Paid-Plan-only services such as Textract, Transcribe, Translate, Kinesis, and End User Messaging SMS are strictly excluded)
- **Live CloudFront PWA URL:** https://d23y7993a3seh5.cloudfront.net
- **Live HTTP API Endpoint:** https://vbcje1y656.execute-api.ap-southeast-2.amazonaws.com
- **Live AppSync Endpoint:** https://escjvs4hrra4tkwyt6ry63uk3q.appsync-api.ap-southeast-2.amazonaws.com/graphql

---

## 1. Architecture Overview

A mobile-first React 18 TypeScript Vite PWA (`~71 KB` gzipped initial bundle; `pdf.js` lazy-loaded only on KFS PDF inspection) is hosted on **Amazon S3** behind **Amazon CloudFront** (Origin Access Control). Client requests hit an **Amazon API Gateway HTTP API** backed by **seven Python 3.12 AWS Lambda functions** packaged with Linux `x86_64` `pydantic_core` wheels sharing one deterministic financial & RBI forensics core (`backend/forensics/`). Persistent state uses **Amazon DynamoDB** (`DlaRegistryTable`, `AuditsTable` with 24h TTL, `CoBuyerRoomsTable` with 24h TTL), screenshots flow through **S3 presigned PUT URLs** (virtual-hosted addressing, 24h expiry) into **AWS Step Functions (Express)** + **Amazon Rekognition `DetectText`**, Hindi voice uses **Amazon Polly**, cooling-off reminders combine **EventBridge Scheduler + Amazon SES + `.ics` files**, analytics schemas provision **AWS Glue + Amazon Athena**, and operational guardrails run on **CloudWatch Alarms + SNS + AWS Budgets ($5 / $10)**.

---

## 2. AWS Services Deployed in `karzsach-v2` & Rationale

| AWS Service | Resource / Function | Why Used & Verified Behaviour | Graceful Fallback |
|---|---|---|---|
| **Amazon S3 + CloudFront (OAC)** | `PwaBucket`, `PwaDistribution`, `ScreenshotBucket`, `DataLakeBucket` | Serves the offline-capable PWA over HTTPS (`200 OK`, `.mjs` MIME fixed as `text/javascript`) and routes `/audio/*` from `DataLakeBucket`; stores temporary screenshots with 24h lifecycle expiry | Browser service worker caches static assets locally |
| **API Gateway HTTP API + AWS Lambda (Python 3.12)** | `KarzSachHttpApi` + 7 Lambdas (`Audit`, `Screenshot`, `Dla`, `Tts`, `CoBuyer`, `CoolingOff`, `IndexAggregator`) | Low-overhead Pay-per-request serverless endpoints executing deterministic XIRR/APR, GST, and RBI circular rules in pure Python | Local FastAPI mirror (`local_server.py`) for offline dev |
| **Amazon DynamoDB** | `DlaRegistryTable` (51 seeded RBI entries + `ByNormalizedName` GSI), `AuditsTable` (TTL), `CoBuyerRoomsTable` (TTL + Stream) | Single-digit ms lookup for lender verification, anonymous k-anonymized audit stats, and second-opinion room state | Bundled curated JSON if DynamoDB table env var is absent |
| **AWS Step Functions (Express) + Amazon Rekognition** | `ScreenshotOcrStateMachine` -> `RekognitionDetectText` -> `DeterministicConservationGate` | Extracts numeric lines from uploaded checkout PNGs via `DetectText` (`CONSERVATION_OK`, `0.98` confidence tested live in `ap-southeast-2`) without Paid-Plan Textract | Editable numeric form fields on `NEEDS_CONFIRM` |
| **Amazon Bedrock (Nova Lite, optional)** | `BedrockNovaLiteFallback` stage (`EnableNovaFallback=true`) | Secondary schema extraction helper *only* if deterministic OCR fails cash-flow conservation; never runs arithmetic or compliance verdicts | AWS Free Plan currently throttles new-project Bedrock (`ThrottlingException`); Lambda catches it cleanly and falls back to `deterministic_ocr` |
| **Amazon Polly** | `TtsFunction` + 6 pre-generated MP3s in `DataLakeBucket/audio/` | Speaks Indian-accented Hindi (`hi-IN`, neural `Kajal`) verdict summaries live via `POST /tts/hindi` | Client falls back to Web `speechSynthesis` when offline or <4 KB response |
| **Amazon EventBridge Scheduler + Amazon SES** | `CoolingOffFunction` + `SchedulerExecutionRole` | Schedules a one-time cooling-off reminder email (`verify-email-identity` initiated) and returns a standard `.ics` calendar file | `.ics` download always works locally with no email required |
| **AWS AppSync** | `CoBuyerAppSyncApi` + schema + DynamoDB data source | Provisioned GraphQL/subscription backend in `ap-southeast-2` for second-opinion updates | Web client polls `GET /cobuyer-room/{id}` every 1.5s on AWS |
| **AWS Glue + Amazon Athena** | `KarzSachGlueDatabase`, `KarzSachGlueAuditsTable`, `KarzSachAthenaWorkGroup` | Partitioned analytics metadata over `DataLakeBucket` for SQL queries on anonymized aggregate metrics | `IndexAggregatorFunction` queries `AuditsTable` directly |
| **Amazon CloudWatch + SNS + AWS Budgets** | 5xx/latency alarms, `AlertSnsTopic`, `$5` & `$10` monthly budgets | Continuous error monitoring and hard spend alerts (`CalculatedSpend.ActualSpend: 0.0 USD`, `HEALTHY`) | n/a |

---

## 3. Verification Results (Actual Run Outputs)

### Verified Passing
- **Backend unit & handler suite (`pytest backend/tests -v`):** **71 passed** (APR/XIRR bisection check, GST breakdown, RBI floating-vs-fixed rule matrix, zero-PII enforcement, k-anonymity gate, demo exclusion, Step Functions ASL contract, Lambda handlers).
- **CloudFormation lint (`cfn-lint infra/template.yaml`):** **0 errors** (exit 0).
- **Frontend unit suite (`npm test`):** **32 passed**.
- **Production build (`npm run build`):** `tsc --noEmit && vite build` clean (`index-1jTvcgeF.js` 207 KB raw / 71.03 KB gzipped).
- **Live AWS CloudFront & Polly audio smoke tests:** Root PWA, `manifest.webmanifest`, `.mjs` PDF worker, `icon-512.png`, and `audio/trap_summary_hi.mp3` all return `HTTP 200` from `https://d23y7993a3seh5.cloudfront.net`.
- **Live AWS Step Functions + Rekognition OCR smoke test:** `POST /upload-url` -> `S3 PUT (200)` -> `POST /audit-screenshot` returned `CONSERVATION_OK` (`pipeline_source: step_functions_rekognition`, `confidence: 0.98`).
- **Live Vitest contract suite against AWS (`npm run test:live`):** **12 / 14 tests passed** (`GET /health`, 4x `POST /audit-kfs` modes, 422 & PII validation rejections, `POST /upload-url -> S3 PUT -> POST /audit-screenshot`, `GET /dla/search`, `POST /cooling-off`, `GET /index`, `POST /tts/hindi`).

### Open Live Findings Reported Honestly
1. **`CoBuyerFunction` `Decimal` Serialization Bug (`POST /cobuyer-room/{id}/respond`):** Live test failed with `500 Co-buyer operation failed` due to `TypeError: Object of type Decimal is not JSON serializable` in CloudWatch Logs when serializing a DynamoDB-returned item. `POST /cobuyer-room` and `GET /cobuyer-room/{id}` work live; patching `Decimal -> float/int` in `cobuyer_handler.py` is queued to finish live round-trip before Demo Day.
2. **`contract.live.test.ts` Test #8 (`PUT` of non-image to S3 presigned URL):** Raw S3 presigned `PUT` with `Content-Type: image/png` accepts arbitrary bytes at S3 upload time (`HTTP 200`), and non-image validation is enforced on the subsequent `POST /audit-screenshot` call / AWS Rekognition step rather than during S3 `PUT`.
3. **Bedrock Nova Lite Free Plan Quota:** Direct `amazon.nova-lite-v1:0` calls in the new `ap-southeast-2` project currently return `ThrottlingException (Too many tokens per day)`; `ScreenshotFunction` catches this cleanly and uses deterministic Rekognition + user confirmation fields.

---

## 4. Current Project Spend
- Checked via `aws budgets describe-budgets` (`karzsach-v2-5usd-early-warning`, `karzsach-v2-10usd-ceiling-alert`): **`$0.00 USD`** actual spend (`HEALTHY`).
