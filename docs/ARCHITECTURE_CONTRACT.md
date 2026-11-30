# KarzSach v2 — Shared Architecture & API Contract

**Target Competition:** Techfest IIT Bombay 2026-27 — Campus to Cloud (AWS Free Plan, `ap-southeast-2` Sydney)
**Round 1 Deadline:** 30 Nov 2026, 23:59 IST

---

## 1. Repository Layout (Clean Modular Boundaries)

```text
campus_to_cloud/
├── docs/
│   ├── ARCHITECTURE_CONTRACT.md      # This shared contract
│   └── openapi.yaml                  # OpenAPI 3.1 interface contract (Authoritative API spec)
├── postman/
│   └── karzsach_v2.postman_collection.json
├── backend/
│   ├── requirements.txt
│   ├── data/
│   │   ├── rbi_rules_2026.json       # Cited RBI/2024-25/18, RBI/2025-26/36, RBI/2025-26/64
│   │   ├── dla_registry.json         # Curated RBI-verified Digital Lending Apps + source metadata
│   │   └── empirical_offers.json     # Real verified Indian EMI/KFS offers collected via live checks
│   ├── forensics/                    # Pure Python domain core (zero boto3 coupling)
│   │   ├── __init__.py
│   │   ├── models.py
│   │   ├── xirr_apr.py
│   │   ├── rbi_rules.py
│   │   ├── ocr_conservation.py
│   │   ├── dla_lookup.py
│   │   └── fairness_index.py
│   ├── lambdas/                      # Thin AWS Lambda adapters (SAM deployment)
│   │   ├── common.py
│   │   ├── audit_handler.py
│   │   ├── screenshot_handler.py
│   │   ├── dla_handler.py
│   │   ├── cobuyer_handler.py
│   │   ├── cooling_off_handler.py
│   │   └── index_aggregator.py
│   ├── local_server.py               # FastAPI local dev server mirroring AWS endpoints on :8000
│   └── tests/
│       ├── test_xirr_apr.py
│       ├── test_rbi_rules.py
│       ├── test_ocr_conservation.py
│       └── test_api_contract.py
├── infra/
│   ├── template.yaml                 # 100% Free-Plan AWS SAM template (ap-southeast-2)
│   ├── appsync_schema.graphql        # Live Co-Buyer Second-Opinion subscriptions
│   ├── step_functions_ocr.asl.json   # Numeric-conservation OCR pipeline
│   ├── athena_queries.sql            # Bharat APR Fairness Lake DDL & aggregation SQL
│   ├── pregen_polly.py               # Pre-generates hi-IN / en-IN audio clips into S3
│   └── README_DEPLOY.md              # Step-by-step AWS Free Plan deployment & Hour-1 checks
└── frontend/                         # Zero-PII PWA (built after stack & impeccable direction lock)
```

---

## 2. Authoritative API Contract (`/api/v1` or HTTP API root)

### `GET /health`
Returns `{ "status": "ok", "region": "ap-southeast-2", "mode": "aws|local", "version": "2.0.0" }`.

### `POST /upload-url`
Creates a 24h-TTL presigned S3 PUT URL for `<100`-word mobile EMI/loan offer screenshots (local server returns a local upload token).
- Request: `{ "filename": "emi.png", "content_type": "image/png" }`
- Response `200`: `{ "upload_id": "uuid", "upload_url": "https://...", "object_key": "screenshots/uuid.png", "expires_in_sec": 300 }`

### `POST /audit-screenshot`
Runs Step Functions numeric-conservation pipeline: `Rekognition DetectText` -> deterministic price/EMI parser -> conservation check (`EMI * tenure + upfront >= principal` and `0 <= APR <= 250`) -> optional `Bedrock Nova Lite` fallback -> editable numeric chips + instant audit if valid.
- Request: `{ "object_key": "screenshots/...", "raw_ocr_text": "optional for local/test", "overrides": { "cash_price": null, ... } }`
- Response `200`: `{ "ocr_status": "CONSERVATION_OK|NEEDS_CONFIRM", "confidence": 0.92, "extracted": { "cash_price": 69999, "instant_discount_lost": 3000, "emi_amount": 8112, "tenure_months": 9, "processing_fee": 299, "fee_gst_pct": 18, "emi_interest_gst_pct": 18, "advertised_rate_pct": 0.0, "bundled_insurance": 0, "lender_name": "Bajaj Finserv" }, "warnings": [...], "audit": <FullAuditResponse or null> }`

### `POST /audit-kfs`
Runs deterministic Newton-Raphson XIRR/APR math + RBI KFS (`RBI/2024-25/18`) + Jan 2026 Prepayment (`RBI/2025-26/64`) + DLA check.
**Zero-PII Rule:** Client MUST scrub Aadhaar, PAN, phone, account numbers, and personal names locally before calling this endpoint.
- Request (`OfferAuditInput`):
  ```json
  {
    "audit_mode": "no_cost_emi | personal_loan | kfs_pdf | flat_rate_check | foreclosure_check",
    "lender_name": "HDFC Bank",
    "lender_tier": "major_commercial_bank | nbfc_ul | sfb | rrb | nbfc_ml | coop_bank | unknown",
    "borrower_purpose": "individual_non_business | individual_business | mse",
    "rate_type": "floating | fixed | unknown",
    "sanction_or_renewal_date": "2026-02-15",
    "principal_or_cash_price": 79900,
    "instant_discount_lost": 4000,
    "processing_fee": 499,
    "fee_gst_pct": 18.0,
    "bundled_insurance": 0,
    "upfront_other_charges": 0,
    "tenure_months": 9,
    "emi_amount": 9200,
    "advertised_rate_pct": 0.0,
    "advertised_rate_basis": "no_cost_emi | flat_monthly | flat_annual | reducing_annual",
    "emi_interest_gst_pct": 18.0,
    "remaining_principal": 0,
    "foreclosure_fee_pct": 0,
    "kfs_flags": {
      "apr_disclosed": true,
      "amortization_schedule_present": true,
      "cooling_off_days": 3,
      "kfs_validity_working_days": 3,
      "non_compounding_penal_charges": true,
      "gro_contact_present": true,
      "prepayment_clause_disclosed": true,
      "unlisted_fee_claimed": false
    },
    "store_anonymized": true,
    "demo_flag": false,
    "category": "ecommerce_nce"
  }
  ```
- Response `200` (`FullAuditResponse`):
  ```json
  {
    "audit_id": "ks-...",
    "verdict_level": "HIGH_TRAP | CAUTION | FAIR_DISCLOSED",
    "headline_en": "...",
    "headline_hi": "...",
    "math": {
      "net_disbursed_effective": 75311.18,
      "total_paid_with_gst": 83847.20,
      "advertised_rate_pct": 0.0,
      "true_effective_apr_pct": 30.12,
      "apr_gap_pct": 30.12,
      "hidden_rupee_cost": 8536.02,
      "cost_breakdown": {
        "foregone_instant_discount": 4000.0,
        "processing_fee_incl_gst": 588.82,
        "emi_interest_component": 2900.0,
        "gst_on_emi_interest": 522.0,
        "bundled_insurance": 0.0,
        "upfront_other_charges": 0.0
      }
    },
    "rbi_compliance": {
      "kfs_score": "6/7",
      "violations": [ { "code": "...", "severity": "HIGH|WARN", "rule_cite": "RBI/2024-25/18 ...", "summary_en": "...", "summary_hi": "..." } ],
      "prepayment_verdict": {
        "status": "ILLEGAL_TO_CHARGE | ALLOWED_IF_DISCLOSED | VERIFY_LOAN_DATE",
        "rule_cite": "RBI/2025-26/64",
        "explanation_en": "...",
        "break_even_note": "..."
      }
    },
    "dla_check": {
      "status": "VERIFIED_IN_CURATED_RBI_LIST | NOT_FOUND_IN_CURATED_TOP150",
      "matched_app": { ... },
      "rbi_direct_check_url": "https://www.rbi.org.in/commonman/English/Scripts/DigitalLendingApps.aspx"
    },
    "voice_script_hi": "...",
    "dispute_kit": {
      "nodal_letter_en": "...",
      "rbi_cms_url": "https://cms.rbi.org.in",
      "escalation_note": "..."
    }
  }
  ```

### `GET /dla/search?q=<query>`
Searches curated verified RBI DLA entries in DynamoDB/JSON. Never guesses unlisted entries as approved; always includes `rbi_direct_check_url`.

### `POST /co-buyer/room` & `GET /co-buyer/room/{room_id}` & `POST /co-buyer/room/{room_id}/respond`
24h-TTL Co-Buyer / Parent Second-Opinion room (pushed via AWS AppSync in cloud, or SSE/polling locally).
- `POST /co-buyer/room`: `{ "audit_id": "...", "summary": { ... }, "sender_label": "Ravi" }` -> `{ "room_id": "6-char", "share_path": "/room/...", "expires_at": "..." }`
- `POST /co-buyer/room/{room_id}/respond`: `{ "decision": "PAUSE_WAIT | PROCEED_CAREFUL | REJECT_TRAP", "note": "..." }`

### `POST /cooling-off`
Schedules an EventBridge one-time SES reminder (or returns `.ics` calendar file download + countdown metadata) 12h before the mandatory `RBI/2025-26/36` cooling-off look-up period ends.
- Request: `{ "audit_id": "...", "lender_name": "...", "disbursed_at": "2026-11-29", "cooling_off_days": 3, "email": "optional verified address" }`
- Response `200`: `{ "deadline_iso": "...", "reminder_iso": "...", "ses_scheduled": false, "ics_content": "BEGIN:VCALENDAR..." }`

### `GET /index`
Returns the **KarzSach Bharat APR Fairness Index** (aggregated strictly from `demo_flag == false` records, suppressing any category/lender cell with `n < 5`, plus the empirical offer dataset summary).

---

## 3. Non-Negotiable Engineering & Safety Guardrails
1. **Zero LLM Math:** All APR/XIRR, GST, discount, and foreclosure break-even math runs in pure deterministic Python (`backend/forensics/`).
2. **AWS Free Plan Only (`ap-southeast-2`):** Strictly no `Textract`, `Transcribe`, `Translate`, `Kinesis`, or `End User Messaging SMS`.
3. **Zero PII Stored:** No Aadhaar, PAN, phone, or bank account numbers persisted in DynamoDB or S3. Screenshots auto-delete in 24h (`S3 Lifecycle`).
4. **Honest Disclaimers:** Always label as a financial math & RBI disclosure screening aid, not licensed financial or legal advice.
