# KarzSach v2 — AWS Free Plan Deployment Guide (`ap-southeast-2` Sydney)

This guide covers Hour-1 AWS Free Plan smoke tests, building and deploying `infra/template.yaml` via AWS SAM, seeding DynamoDB `DLA_Registry`, pre-generating Amazon Polly `hi-IN`/`en-IN` audio clips, and running post-deploy smoke checks.

> **Free-Plan Guardrail:** Strictly uses Free-Plan eligible services in `ap-southeast-2`: S3, CloudFront, API Gateway HTTP API, Lambda (Python 3.12), DynamoDB + Streams, Rekognition `DetectText` (1,000 free images/mo), Step Functions Express, AppSync, EventBridge Scheduler + SES, Polly, Athena/Glue, CloudWatch, and AWS Budgets. **NEVER enables Textract, Transcribe, Translate, Kinesis, or SMS.**

---

## 1. Prerequisites & Region Lock (`ap-southeast-2`)

```bash
export AWS_REGION=ap-southeast-2
aws configure set region ap-southeast-2
aws sts get-caller-identity
```

Verify SES demo email identities before testing `/cooling-off` email reminders (SES accounts start in Sandbox mode):

```bash
aws ses verify-email-identity --email-address your-alert-email@example.com --region ap-southeast-2
aws ses get-identity-verification-attributes --identities your-alert-email@example.com --region ap-southeast-2
```

---

## 2. Hour-1 Mandatory Free-Plan Smoke Tests (Before Full Build)

Run these quick CLI checks in `ap-southeast-2` to verify zero account-level blocks:

```bash
# 1. Confirm Rekognition DetectText works on a small sample (<100 words)
aws rekognition detect-text \
  --image '{"S3Object":{"Bucket":"YOUR_TEST_BUCKET","Name":"sample_nce.png"}}' \
  --region ap-southeast-2

# 2. Confirm Amazon Polly hi-IN Kajal/Aditi synthesis
aws polly synthesize-speech \
  --output-format mp3 \
  --voice-id Kajal \
  --engine neural \
  --language-code hi-IN \
  --text "नमस्ते, यह कर्ज़ सच का परीक्षण है।" \
  /tmp/polly_smoke.mp3 \
  --region ap-southeast-2

# 3. Confirm Bedrock Nova Lite Converse API (NOT Anthropic Marketplace)
# If your AISPL India account returns AccessDenied/INVALID_PAYMENT_INSTRUMENT,
# deploy SAM with EnableNovaFallback=false so deterministic fallback takes 100% load.
aws bedrock-runtime converse \
  --model-id amazon.nova-lite-v1:0 \
  --messages '[{"role":"user","content":[{"text":"Reply with OK"}]}]' \
  --region ap-southeast-2

# 4. Confirm Step Functions & AppSync API creation quotas
aws stepfunctions list-state-machines --region ap-southeast-2
aws appsync list-graphql-apis --region ap-southeast-2
```

---

## 3. Build & Deploy with AWS SAM

> **Build on Linux, not Windows.** The Lambdas need the Linux build of `pydantic_core`. Running
> `sam build` on a Windows laptop installs Windows wheels that crash on Lambda
> (`No module named pydantic_core._pydantic_core`). Use one of these:
>
> **Option A (recommended): AWS CloudShell.** Open CloudShell in the AWS console (region
> `ap-southeast-2`; free, Linux x86_64, already signed in, so **no access keys ever touch your
> laptop**). Then:
> ```bash
> git clone <your-public-repo-url> karzsach && cd karzsach/campus_to_cloud   # or upload a zip
> pip3 install --user aws-sam-cli                                           # if `sam` is missing
> export PATH="$HOME/.local/bin:$PATH"
> ```
> **Option B: Docker Desktop on your laptop.** Use `sam build --use-container` and configure
> credentials with `aws configure sso` (prefer SSO or a short-lived key; never commit keys).
>
> The template has already passed `cfn-lint` offline; `sam validate` below is the real check.

```bash
cd infra
sam validate --template template.yaml --region ap-southeast-2
sam build --template template.yaml        # add --use-container if building on a laptop (Option B)

sam deploy \
  --stack-name karzsach-v2 \
  --region ap-southeast-2 \
  --capabilities CAPABILITY_IAM \
  --resolve-s3 \
  --parameter-overrides \
    EnvironmentName=prod \
    AlertEmail=your-alert-email@example.com \
    SesFromEmail=your-alert-email@example.com \
    EnableNovaFallback=true
```

After deployment finishes, inspect stack outputs:

```bash
aws cloudformation describe-stacks \
  --stack-name karzsach-v2 \
  --region ap-southeast-2 \
  --query "Stacks[0].Outputs" \
  --output table
```

---

## 4. Seed DynamoDB `DLA_Registry`, Pre-Generate Polly Clips & Athena DDL

```bash
# Export outputs from stack
export DATA_BUCKET=$(aws cloudformation describe-stacks --stack-name karzsach-v2 --region ap-southeast-2 --query "Stacks[0].Outputs[?OutputKey=='DataLakeBucketName'].OutputValue" --output text)
export DLA_TABLE=$(aws cloudformation describe-stacks --stack-name karzsach-v2 --region ap-southeast-2 --query "Stacks[0].Outputs[?OutputKey=='DlaRegistryTableName'].OutputValue" --output text)
export API_URL=$(aws cloudformation describe-stacks --stack-name karzsach-v2 --region ap-southeast-2 --query "Stacks[0].Outputs[?OutputKey=='HttpApiEndpoint'].OutputValue" --output text)

# 1. Pre-generate Polly hi-IN & en-IN audio clips into S3 (/audio/* served via CloudFront)
python infra/pregen_polly.py --bucket "$DATA_BUCKET" --region ap-southeast-2

# 2. Seed curated RBI DLA entries into DynamoDB DLA_Registry
python -c "
import json, boto3
ddb = boto3.resource('dynamodb', region_name='ap-southeast-2').Table('$DLA_TABLE')
rows = json.load(open('backend/data/dla_registry.json', encoding='utf-8'))
items = rows if isinstance(rows, list) else rows.get('entries', [])
with ddb.batch_writer() as batch:
    for idx, row in enumerate(items):
        name = row.get('app_name', f'app-{idx}')
        row.setdefault('app_id', f'dla-{idx:04d}')
        row['normalized_name'] = name.strip().lower()
        batch.put_item(Item=row)
print(f'Seeded {len(items)} DLA records into $DLA_TABLE')
"
```

---

## 4b. Build and publish the frontend (PWA) to S3 + CloudFront

Build the frontend where Node.js is available (your laptop is fine, since the output is plain static
files), pointing it at the deployed API:

```bash
cd frontend
cp .env.example .env            # then set VITE_API_BASE to the HttpApiEndpoint stack output
npm ci && npm run build         # produces frontend/dist
```

Upload `dist/` to the PWA bucket (from CloudShell: upload a zip of `dist` via Actions > Upload
file, unzip, then sync):

```bash
export PWA_BUCKET=$(aws cloudformation describe-stacks --stack-name karzsach-v2 --region ap-southeast-2 --query "Stacks[0].Outputs[?OutputKey=='PwaBucketName'].OutputValue" --output text)
export CF_URL=$(aws cloudformation describe-stacks --stack-name karzsach-v2 --region ap-southeast-2 --query "Stacks[0].Outputs[?OutputKey=='CloudFrontUrl'].OutputValue" --output text)
export DIST_ID=$(aws cloudfront list-distributions --query "DistributionList.Items[?DomainName=='${CF_URL#https://}'].Id | [0]" --output text)

# 1. Hashed assets (excluding entry files & ES-module .mjs workers): long immutable cache
aws s3 sync dist/ "s3://$PWA_BUCKET/" --delete --region ap-southeast-2 \
  --exclude "index.html" --exclude "sw.js" --exclude "manifest.webmanifest" --exclude "assets/*.mjs" \
  --cache-control "public,max-age=31536000,immutable"

# 2. pdf.js worker (.mjs): MUST be served as text/javascript so browsers allow module execution
aws s3 cp dist/assets/ "s3://$PWA_BUCKET/assets/" --recursive --region ap-southeast-2 \
  --exclude "*" --include "*.mjs" --content-type "text/javascript" --cache-control "public,max-age=31536000,immutable"

# 3. Entry files: no-cache + explicit content types
aws s3 cp dist/index.html "s3://$PWA_BUCKET/index.html" --region ap-southeast-2 --cache-control "no-cache" --content-type "text/html; charset=utf-8"
aws s3 cp dist/sw.js "s3://$PWA_BUCKET/sw.js" --region ap-southeast-2 --cache-control "no-cache" --content-type "text/javascript"
aws s3 cp dist/manifest.webmanifest "s3://$PWA_BUCKET/manifest.webmanifest" --region ap-southeast-2 --cache-control "no-cache" --content-type "application/manifest+json"

aws cloudfront create-invalidation --distribution-id "$DIST_ID" --paths "/index.html" "/sw.js" "/manifest.webmanifest"
echo "Live PWA URL: $CF_URL"
```

Open `$CF_URL` on a phone and run one sample audit. Re-run the upload block after any frontend change.

---

## 5. Post-Deploy Smoke Checks

```bash
# 1. Health endpoint
curl -sS "$API_URL/health" | jq .

# 2. Deterministic KFS & No-Cost EMI XIRR audit
curl -sS -X POST "$API_URL/audit-kfs" \
  -H "Content-Type: application/json" \
  -d '{
    "audit_mode": "no_cost_emi",
    "lender_name": "HDFC Bank",
    "lender_tier": "major_commercial_bank",
    "borrower_purpose": "individual_non_business",
    "rate_type": "fixed",
    "sanction_or_renewal_date": "2026-02-15",
    "principal_or_cash_price": 79900,
    "instant_discount_lost": 4000,
    "processing_fee": 499,
    "fee_gst_pct": 18.0,
    "tenure_months": 9,
    "emi_amount": 9200,
    "advertised_rate_pct": 0.0,
    "advertised_rate_basis": "no_cost_emi",
    "demo_flag": true,
    "store_anonymized": false
  }' | jq '{audit_id, verdict_level, true_apr: .math.true_effective_apr_pct}'

# 3. DLA search
curl -sS "$API_URL/dla/search?q=Bajaj" | jq .

# 4. Fairness Index (verify demo_flag=true exclusion and n>=5 suppression)
curl -sS "$API_URL/index" | jq .
```
