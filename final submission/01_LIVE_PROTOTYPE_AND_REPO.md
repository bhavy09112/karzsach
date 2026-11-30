# KarzSach (कर्ज़ सच) — Live Prototype & Public Code Repository

> **AWS Region:** `ap-southeast-2` (Sydney) | **Plan:** AWS Free Plan (`FREE`)

## 1. Live Working Prototype (AWS CloudFront + API Gateway)

- **Live Web App (PWA):** https://d23y7993a3seh5.cloudfront.net
- **Live HTTP API Base:** https://vbcje1y656.execute-api.ap-southeast-2.amazonaws.com
- **Live AppSync GraphQL Endpoint:** https://escjvs4hrra4tkwyt6ry63uk3q.appsync-api.ap-southeast-2.amazonaws.com/graphql
- **Stack Name:** `karzsach-v2` (AWS SAM / CloudFormation in `ap-southeast-2`)
- **Techfest Team ID:** `TM-B50F8A77C68`
- **AWS Builder Center Alias:** Check your profile handle (`@alias`) at https://community.aws before submitting on Techfest (AWS Project ID: `289981265248`)

### Quick Live Verification Summary

Verified against the deployed AWS resources in `ap-southeast-2`:

- `GET /health` -> `200 OK` (`{"status": "ok", "region": "ap-southeast-2", "mode": "aws", "version": "2.0.0"}`)
- `GET https://d23y7993a3seh5.cloudfront.net/` -> `200 OK` (`text/html; charset=utf-8`), `pdf.worker.min-*.mjs` -> `200 OK` (`text/javascript`), `/icon-512.png` -> `200 OK`, `/manifest.webmanifest` -> `200 OK`, `/audio/trap_summary_hi.mp3` -> `200 OK` (`audio/mpeg`)
- `POST /upload-url -> S3 presigned PUT -> POST /audit-screenshot` -> live AWS Step Functions Express + Amazon Rekognition `DetectText` returned `CONSERVATION_OK` (`confidence: 0.98`, `pipeline_source: step_functions_rekognition`)
- `GET /dla/search` -> backed by 51 seeded items in DynamoDB (`karzsach-v2-DlaRegistryTable-1378R5LHLS04E`)
- `POST /tts/hindi` -> live Amazon Polly (`Kajal` neural `hi-IN`) audio synthesis (`19 KB–84 KB` MP3 clips)
- `POST /audit-kfs`, `POST /cooling-off`, `GET /index` -> all passing live against API Gateway + Lambda + DynamoDB
- **Open live note observed during testing:** `POST /cobuyer-room` and `GET /cobuyer-room/{id}` work live, whereas `POST /cobuyer-room/{id}/respond` currently fails on AWS (`TypeError: Object of type Decimal is not JSON serializable` in `CoBuyerFunction` when serializing DynamoDB numbers). Patching `Decimal` handling in `CoBuyerFunction` is flagged for redeployment before Demo Day.

---

## 2. Public Code Repository

- **Public Repository URL:** https://github.com/bhavy09112/karzsach
- **Branch:** `main` (pushed with zero secrets; `frontend/.env`, `.local_data/`, `node_modules/`, and build artifacts excluded via `.gitignore`)
