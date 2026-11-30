# KarzSach frontend (कर्ज़ सच)

Mobile-first PWA: Vite + React 18 + TypeScript + Tailwind CSS 3 + pdf.js. It talks to the API in `docs/openapi.yaml`. Money figures come from the API. The client only formats them (Indian digit grouping) and never does arithmetic on money.

## Setup and run

```bash
cd frontend
npm install
cp .env.example .env            # optional; default API is http://localhost:8000
npm run dev                     # http://localhost:5173 (allowed by the local server's CORS)
```

Backend, from the repo root: `python -m uvicorn backend.local_server:app --port 8000`

| Script | What it does |
|---|---|
| `npm run dev` | Vite dev server on port 5173 |
| `npm run build` | `tsc --noEmit` followed by a production build into `dist/` |
| `npm run preview` | Serves `dist/` on port 4173, which the local CORS also allows |
| `npm run typecheck` | Type-checks only |
| `npm test` | Unit tests: PII scrubber, KFS detector, formatters, payload builders |
| `npm run test:live` | Live contract test against a running backend (set `VITE_API_BASE`). It calls every endpoint with the UI's own payload builders. |

## Environment variables

| Name | Default | Notes |
|---|---|---|
| `VITE_API_BASE` | `http://localhost:8000` | API root with no trailing slash, e.g. `https://<apiId>.execute-api.ap-southeast-2.amazonaws.com`. Its value is fixed into the bundle at build time. |

The bundle contains no secrets and needs none.

## Routing

The app uses `HashRouter` (`/#/room/ABC123`), so deep links work on S3 or CloudFront with no rewrite rules. The build uses `base: './'`, so it also works from a sub-path.

## Deploy to S3 + CloudFront

```bash
VITE_API_BASE=https://<apiId>.execute-api.ap-southeast-2.amazonaws.com npm run build
# hashed assets: long cache
aws s3 sync dist/ s3://<PwaBucket>/ --delete --exclude index.html --exclude sw.js --exclude manifest.webmanifest \
  --cache-control "public,max-age=31536000,immutable"
# pdf.js worker is an ES module: S3 must serve .mjs as JavaScript
aws s3 cp dist/assets/ s3://<PwaBucket>/assets/ --recursive --exclude "*" --include "*.mjs" \
  --content-type "text/javascript" --cache-control "public,max-age=31536000,immutable"
# entry files: no cache
aws s3 cp dist/index.html s3://<PwaBucket>/index.html --cache-control "no-cache"
aws s3 cp dist/sw.js s3://<PwaBucket>/sw.js --cache-control "no-cache" --content-type "text/javascript"
aws s3 cp dist/manifest.webmanifest s3://<PwaBucket>/manifest.webmanifest --cache-control "no-cache" --content-type "application/manifest+json"
aws cloudfront create-invalidation --distribution-id <DistId> --paths "/index.html" "/sw.js" "/manifest.webmanifest"
```

The API's CORS must allow the CloudFront origin. `infra/template.yaml` already lists `https://${PwaDistribution.DomainName}`. For the local server, set `ALLOWED_ORIGIN`.

## Structure

- `src/api`: typed client (`client.ts`), contract types (`types.ts`), conversion of API errors into readable messages (`errors.ts`), and the live contract test.
- `src/lib/scrub.ts`: **local PII scrubber**. It masks PAN, Aadhaar, card and account numbers, phone numbers, email, DOB, address and labelled names. Tests are in `scrub.test.ts`. Every POST also passes a local PAN/Aadhaar guard that mirrors the server's guard.
- `src/lib/kfsParse.ts`: deterministic regex/keyword detection of KFS figures and disclosure flags. It runs on text that has already been scrubbed.
- `src/lib/pdfText.ts`: pdf.js extraction, with a `PasswordException` prompt. It is code-split.
- `src/lib/payloads.ts`: pure request builders. Sample runs always send `demo_flag=true, store_anonymized=false`. Real offers send `store_anonymized` only when the user ticks "Contribute anonymously".
- `src/lib/useRoomLive.ts`: co-buyer live updates. It uses SSE and falls back to polling every 2.5 s.
- `src/i18n/strings.ts`: a typed EN + HI dictionary. The `hi` dictionary must define every key.
- `src/screens/*`: Home, Checkout (mode A), Kfs (mode B), LegalCheck (mode C), Result, Room, CoolingOff, FairnessIndex.
- `public/sw.js`: minimal offline app-shell service worker. It never caches API calls.

Initial load is about 71 KB of JS gzipped plus 5 KB of CSS. pdf.js (about 121 KB gz, plus the worker) loads only when a PDF is opened.
