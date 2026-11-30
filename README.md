# KarzSach (कर्ज़ सच)

See the true cost of an EMI or loan **before** you tap Accept. Built for Techfest IIT Bombay 2026-27,
*Campus to Cloud* (AWS). Runs on the **AWS Free Plan** (`ap-southeast-2`), with no paid-only services.

> Educational screening aid, not licensed financial or legal advice. Check final figures against your
> signed sanction letter and RBI circulars.

## What it does

- **Checkout X-Ray:** advertised rate vs **true effective APR** and the itemised rupee cost of a
  "0% No-Cost EMI" (lost discount, processing fee + GST, GST on interest).
- **Loan KFS check:** reads a KFS PDF **in the browser**, masks personal numbers locally, checks the 7 RBI
  disclosures (RBI/2024-25/18), and applies the Jan 2026 prepayment rule (RBI/2025-26/64) to
  **floating-rate loans only**.
- **Lender check, flat-rate converter, cooling-off reminder (.ics), dispute letter** citing the rule and
  the escalation path (lender, 30 days, then RBI's complaint portal).
- **Second opinion:** send the verdict to a parent/friend's phone, who replies live.
- **Hindi voice** (Amazon Polly) and a **public, privacy-safe APR Fairness Index** (a cell appears only
  with at least 5 real audits; sample runs are never counted).

## Repository layout

```
backend/    Pure-Python forensics core (forensics/), thin Lambda adapters (lambdas/), FastAPI local mirror
frontend/   Vite + React + TypeScript + Tailwind PWA (HashRouter; pdf.js loaded only for PDFs)
infra/      AWS SAM template, Step Functions definition, Athena SQL, Polly pre-generation, deploy guide
docs/       API contract (openapi.yaml), architecture contract, data-collection protocol, submission docs
```

## Run it locally (about 2 minutes)

```bash
# 1. Backend (Python 3.12) from the repository root
pip install -r backend/requirements-dev.txt
python -m pytest backend/tests -q                         # 63 tests
python -m uvicorn backend.local_server:app --port 8000

# 2. Frontend (Node 20+), in another terminal
cd frontend && cp .env.example .env && npm ci
npm test && npm run dev                                   # http://localhost:5173
```

In local mode there is no OCR (screenshots return "please confirm", and you type or confirm the
numbers), and the Hindi voice uses `edge-tts` or the device voice. Both are real on AWS.

## Deploy to AWS (Free Plan)

See [`infra/README_DEPLOY.md`](infra/README_DEPLOY.md). Build on **Linux** (AWS CloudShell recommended,
because Lambda needs the Linux `pydantic_core`), run the hour-1 smoke tests, `sam deploy`, then upload
the built frontend to the PWA bucket. No access keys are ever committed; copy `.env.example` files only.

## Honesty notes

- The engine is deterministic and independently checked (see `backend/tests`); no AI model computes money
  or legal verdicts.
- The lender list (`backend/data/dla_registry.json`) is a **curated subset** of RBI-published apps
  (RBI's directory has no public API). Officer names and phone numbers were removed because they go
  stale; confirm contacts on the lender's own page.
- `backend/data/empirical_offers.json` contains benchmark examples only, **not** measured user data.
  Real audits enter the index only through the app with `demo_flag=false`.
- Verified offline: tests, `cfn-lint`, builds, 375 px rendering. **Not yet verified in a live AWS
  account:** Step Functions, AppSync, Rekognition, Polly `hi-IN` and SES. See `docs/submission/BUILD_SUMMARY.md`.

## Licence and attribution

MIT License (see [`LICENSE`](LICENSE)). Third-party: React, Vite, Tailwind CSS, pdf.js (Apache-2.0), FastAPI, Pydantic. Regulatory text © Reserve Bank of India, cited by reference only.
