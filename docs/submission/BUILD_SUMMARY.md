# KarzSach: Build Summary (AWS services and why)

**Region:** `ap-southeast-2` (Sydney); India-created accounts are placed here. **Plan:** AWS Free Plan only.
We deliberately use **none** of the Paid-Plan-only services (Textract, Transcribe, Translate, Kinesis,
SMS).

## Architecture in one paragraph

A static React PWA is served from **S3 + CloudFront**. It calls an **API Gateway HTTP API** backed by
**Python 3.12 Lambdas** that share one pure-Python forensics core (APR/XIRR, GST, RBI rules, OCR
conservation check, fairness index). State lives in **DynamoDB** (24-hour TTL for co-buyer rooms and
anonymous audits). Screenshots go to **S3** by presigned URL and auto-delete in 24 hours.

## Services, and why each one is there

| Service | What it does here | Fallback if it fails |
|---|---|---|
| S3 + CloudFront | Hosts the PWA and Hindi audio; stores 24 h screenshots | n/a |
| API Gateway (HTTP API) + Lambda | The seven endpoints; deterministic financial and RBI engine | n/a |
| DynamoDB (+TTL) | Curated lender list, anonymous audits, co-buyer rooms | Bundled JSON for the lender list |
| Rekognition `DetectText` | Reads numbers off a checkout screenshot | Editable number fields |
| Step Functions (Express) | Orchestrates OCR → numeric conservation check → optional model fallback | Single-Lambda path |
| Bedrock Nova Lite (optional) | Last-resort field extraction when OCR fails the conservation check | Disabled by a template flag; user confirms numbers |
| Polly (`hi-IN`, neural Kajal) | Speaks the Hindi verdict (`POST /tts/hindi`) | Device Hindi voice |
| EventBridge Scheduler + SES | Cooling-off reminder email | Downloadable `.ics` calendar file |
| AppSync | Provisioned for second-opinion subscriptions | The web app polls every 1.5 s (see below) |
| Athena + Glue | SQL over anonymous audits for the public index | Lambda aggregate JSON |
| CloudWatch + Budgets | 5xx and latency alarms; $5 / $10 spend alerts | n/a |
| SAM | The whole stack as code (`infra/template.yaml`) | n/a |

## Key design decisions

- **No AI does arithmetic or legal verdicts.** Models are optional helpers for OCR only; every number
  and rule citation comes from deterministic, unit-tested code.
- **Zero PII by construction.** KFS PDFs are parsed in the browser; PAN/Aadhaar/phone/account numbers
  are masked locally; the API rejects PAN/Aadhaar-shaped text with a 400; the index suppresses cells with
  fewer than 5 audits and excludes sample runs.
- **Honest rules.** The January 2026 prepayment ban (RBI/2025-26/64) is applied to floating-rate loans
  only; fixed-rate loans are reported as "allowed if disclosed".

## What is verified, and what is not

**Verified (offline, repeatable):** 63 backend tests pass (engine math checked against independent
bisection calculations, API contract, zero-PII rejection, k-anonymity, demo-run exclusion, Polly Lambda
with a fake client); the CloudFormation template passes `cfn-lint`; every Lambda imports in the
deployed layout; the frontend type-checks, builds (about 71 KB gzipped initial JS), passes 32 unit
tests and 14 live tests against the local API, and renders at 375 px with no console errors.

**Not yet verified in a live AWS account (do this first):** Step Functions, AppSync and Rekognition
free-plan access; the Rekognition screenshot path on real screenshots; Polly `hi-IN` neural in
`ap-southeast-2`; SES email delivery (sandbox: verified addresses only). The deploy guide
(`infra/README_DEPLOY.md`) lists the smoke tests.

**Known differences between local and AWS:** the live co-buyer update is a push stream locally and a
1.5-second poll on AWS (the AppSync subscription is provisioned but not wired into the web client).

## Cost

Everything is within Free Plan limits for a demo. Budgets alert at $5 and $10. `[FILL: actual spend]`
