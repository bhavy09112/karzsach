# Frontend notes: contract issues, workarounds, known gaps

## Contract issues found (backend and docs were left unchanged)

1. **TTS on AWS (updated 29 Nov):** the backend now has `lambdas/tts_handler.py` (Amazon Polly neural `Kajal`, hi-IN) wired to `POST /tts/hindi` in `infra/template.yaml`, so the AWS deployment speaks the verdict with Polly. It is unit-tested with a fake Polly client but **not yet run against a live AWS account**. The local server still uses edge-tts and returns a ~1.6 KB silent MP3 when offline.
   *Workaround kept:* the client tries POST `/tts/hindi`; if that fails or the response is under 4 KB it uses the browser's `speechSynthesis` (`hi-IN`). Text is truncated to 480 characters at a sentence boundary.
2. **No SSE route in AWS.** `/co-buyer/room/{id}/stream` exists only in the local server, and the AppSync subscription has no client wiring yet.
   *Workaround:* when EventSource errors, or no event arrives within 4 s, the client polls `GET /co-buyer/room/{id}` every 1.5 s. The UI shows "Checking every 2 s" in that mode.
3. **The openapi `OfferAuditInput` marks `emi_amount` as required with `exclusiveMinimum: 0`,** but the backend accepts 0 or an omitted value for flat or reducing bases. The flat-rate converter omits `emi_amount`, and the server derives the EMI. The openapi file should be relaxed.
4. **`ScreenshotOverrides` has no `bank_subvention_interest_rate_pct`.** After OCR, the confirmed numbers, including the checkout's "Interest @ x% p.a.", are therefore audited through `POST /audit-kfs` rather than `/audit-screenshot`. Screenshot calls send `store_anonymized=false`, so a confirmed offer is contributed at most once, via `/audit-kfs`.
5. **`/audit-screenshot` in local mode has no OCR.** It reads a `.txt` sidecar file, which uploaded images do not have, so a real upload always returns `NEEDS_CONFIRM` with `cash_price`, `emi_amount` and `tenure_months` flagged. The UI highlights those fields for manual entry, as designed. Real OCR needs the AWS Rekognition / Step Functions path, which I could not test.
6. **`break_even_note`, `escalation_note` and `warning_*` exist in English only, or as server-written text.** They are shown as received. The verdict labels around them are localised.
7. **Hidden-cost itemisation follows the coordinator's update.** The displayed lines are `foregone_instant_discount + processing_fee_incl_gst + emi_excess_over_price + gst_on_emi_interest + bundled_insurance + upfront_other_charges`. The total shown is the API's `hidden_rupee_cost`. `emi_interest_component` appears only as an informational note, and only in No-Cost EMI mode. The live test checks the ₹1 identity, e.g. the sample 79,900 / 9 months / 15% gives ₹5,212.01. Lines under ₹0.50 (rounding noise) are hidden.
8. **The KFS processing fee is often printed including GST,** but the API always adds `fee_gst_pct=18`. The user can edit the field. A future `fee_includes_gst` flag would fix this properly.

## Known gaps

- KFS detection is regex/keyword-based and English-only. Hindi-language KFS PDFs will fall back to manual entry. All fields are always editable.
- Name scrubbing catches only *obvious* names: labelled names, honorifics (Mr, Smt, Shri…), S/o, D/o and W/o, and "Dear …". Unlabelled names inside free text can survive in the masked preview. The preview never leaves the device, and only numbers plus a scrubbed lender name are sent.
- There is no dark mode, and the offline shell is basic: no offline audits.
- Lender-name matching for the DLA check is done by the server. The client sends the user-typed name after scrubbing it.
- Fonts (Mukta and Tiro Devanagari Hindi) load from Google Fonts. On first load without a network connection the app falls back to system fonts.

## What was verified (29 Nov)

- `npx tsc --noEmit` and `npm run build` are clean. Initial JS is about 71 KB gz. pdf.js is split out.
- `npm test`: 32 unit tests pass, covering the scrubber, the KFS detector, formatters and payload builders.
- `npm run test:live` against `uvicorn backend.local_server:app`: 14 tests pass. They cover every endpoint (health, upload-url → PUT → audit-screenshot, the audit-kfs checkout/KFS/fixed/flat samples, DLA hit and miss, room create/get/respond, the SSE `room_updated` push, cooling-off, index, TTS) and 422/PII errors converted to readable messages. All responses were checked at runtime against the TS types.
- Headless Chrome (playwright-core with the system Chrome) at 375 px across Home EN/HI, Checkout, the sample Result, the Hindi Result, a two-browser co-buyer flow (the sender saw the reply about 145 ms after Send), the KFS sample, DLA/flat, Index (honest empty state), cooling-off, and the validation error state. There were no console errors and no horizontal overflow.

## Not verified

- AWS deployment: S3 presigned PUT CORS, the Rekognition path, polling against API Gateway, SES.
- iOS Safari and Android Chrome on real devices, including `speechSynthesis` Hindi voice availability.
- Real bank KFS PDFs. A *generated* AES-256 password-protected KFS was verified in headless Chrome: the wrong-password message appears, unlocking works, 1 PAN, 1 phone number and 1 name were masked locally, all figures were detected, and the captured POST body contained no name, PAN or phone. Real bank layouts will vary.
- A screen-reader pass.
