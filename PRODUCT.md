# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Stack

Vite + React + TypeScript + Tailwind CSS + pdfjs-dist (user confirmed; zero-PII client-side PDF parsing and interactive PWA hosted on AWS S3 + CloudFront, paired with AWS Lambda / FastAPI local dev backend).

## Users

Everyday Indian borrowers, students, families, and small business owners encountering:
- "0% No-Cost EMI" retail/online checkouts (smartphones, laptops, appliances, courses).
- Retail, personal, two-wheeler, gold, education, or BNPL loan offers and Key Facts Statements (KFS).
- Existing loans where a lender quotes a prepayment or foreclosure charge.
- Mobile lending apps of uncertain RBI authorization, plus a co-buyer/parent/family helper on a second phone.

## Product Purpose

KarzSach (कर्ज़ सच) exposes the true effective APR and hidden rupee cost of Indian EMIs and loans in seconds before the user taps "Accept", audits disclosures against RBI circulars, verifies lending apps against curated RBI Digital Lending App records, lets a user push a live Second-Opinion card to a parent or co-buyer, speaks the verdict in plain Hindi, and sets cooling-off exit reminders.

## Positioning

Unlike desktop-only card calculators (such as pFinTools for Amazon/Flipkart) or bank-side KFS generators (Digio, Leegality), KarzSach combines zero-PII client-side PDF.js KFS inspection, `<100`-word screenshot OCR with deterministic numeric conservation checks, Newton-Raphson cashflow XIRR math, Jan 1, 2026 floating-vs-fixed prepayment legality checks, curated RBI Digital Lending App lookups, live co-buyer push, and an anonymized public APR Fairness Index.

## Operating Context

- Used on mobile browsers (375px viewports, often indoors at retail counters or shared at home with parents) and desktop browsers during Round 1/Finals demos.
- Bilingual English + Hindi (`hi-IN`) UI and spoken audio verdict (`Amazon Polly` / local `edge-tts` fallback).
- Designed for Techfest IIT Bombay 2026-27 Campus to Cloud (AWS Free Plan `ap-southeast-2` Sydney).

## Capabilities and Constraints

- Deterministic Python financial math (`xirr_apr.py`) and RBI rules (`RBI/2024-25/18`, `RBI/2025-26/36`, `RBI/2025-26/64`); LLMs never compute financial numbers or legal verdicts.
- Zero PII stored: client-side `PDF.js` scrubs PAN, Aadhaar, account numbers, and phone numbers locally and handles bank `PasswordException` prompts; uploaded offer screenshots expire in 24h.
- AWS Free Plan only: zero Paid-Plan `Textract`, `Transcribe`, `Translate`, `Kinesis`, or `End User Messaging SMS`.
- Curated RBI DLA directory uses explicitly verified entries plus a direct official `rbi.org.in` check link (no CAPTCHA bypass or unverified scraping).
- Screening and educational financial math aid only — never licensed financial or legal advice.

## Brand Commitments

- Name: **KarzSach (कर्ज़ सच)** — calm, authoritative, forensic clarity rather than hype or scare tactics.
- Explicit separation between verified real data and clearly labeled demo/synthetic sample runs (`demo_flag = true`).

## Evidence on Hand

- Regulatory anchors verified from RBI circulars (`RBI/2024-25/18`, `RBI/2025-26/36`, `RBI/2025-26/64`).
- Empirical offer samples and DLA entries currently being collected via verified browser checks (not fabricated).
- No multi-week Ombudsman outcome data or live RBI DLA API exists; all missing capabilities are surfaced honestly.

## Product Principles

1. **Numbers first, no LLM arithmetic:** Show exact advertised vs. true effective APR and hidden rupee breakdown immediately.
2. **Privacy by construction:** Raw KFS PDFs and sensitive IDs stay in the browser; never upload unmasked Aadhaar/PAN.
3. **Rule-cited transparency:** Every compliance flag cites the exact RBI circular, effective date, and applicability scope (including fixed-rate exemptions).
4. **Two-person safety loop:** Support both individual checking and `<1s` live Co-Buyer/Parent second-opinion sharing.
5. **Graceful fallbacks everywhere:** Every OCR, PDF, audio, and live-sync path degrades smoothly to editable numeric chips and text/ICS fallbacks.

## Accessibility & Inclusion

- WCAG 2.1 AA contrast (`>= 4.5:1`), 44x44px mobile touch targets, full keyboard focus visibility, reduced-motion support, and plain-language English + Hindi UI with spoken Hindi audio verdicts.
