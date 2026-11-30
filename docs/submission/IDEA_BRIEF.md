# KarzSach (कर्ज़ सच): Idea Brief

**Tagline:** See the true cost of an EMI or loan *before* you tap Accept.
**Competition:** Techfest IIT Bombay 2026-27, Campus to Cloud (AWS). **Team Builder Center alias:** `[FILL]`

> Items in `[FILL: ...]` must be replaced with the team's real numbers from the data collection
> (see `docs/DATA_COLLECTION_PROTOCOL.md`). Do not submit a placeholder or an invented figure.

## 1. The problem

Every day, millions of Indians tap **"0% No-Cost EMI"** at a checkout or sign a loan sheet they cannot
read. The advertised rate is 0%, but the real cost sits elsewhere: an **instant discount you lose** by
not paying in full, a **processing fee**, and **18% GST on the interest** that the merchant "pays". RBI
itself said in 2013 that "no-cost EMI" does not really exist, because the interest is camouflaged
elsewhere (circular of 17 Sep 2013, as reported by Business Standard). Borrowers also cannot easily tell
whether a lending app is RBI-listed, whether a quoted prepayment charge is lawful, or whether a loan's
Key Facts Statement (KFS) is complete.

Scale (all from public sources):
- About **690 million active retail loan accounts** in India (CRIF High Mark *India Lends*, Q3 FY26).
- The RBI Ombudsman received **13.34 lakh complaints in FY2024-25**; **loans and advances were the
  largest category at 29.25%** and credit cards the second largest (RBI Ombudsman annual report).
- **46% of credit-active consumers held an NBFC loan** by June 2026 (TransUnion CIBIL), so small-ticket
  digital credit is now ordinary household behaviour.

## 2. Who it is for

First-time borrowers, students and young earners buying phones and laptops on EMI, families deciding on
a loan together, and small shopkeepers taking quick credit. They are often at a retail counter, on a
phone, short of time, and sometimes reading in Hindi rather than English.

## 3. How it works

1. **Checkout X-Ray.** Upload a checkout screenshot or type five numbers. KarzSach returns the
   advertised rate against the **true effective APR** and the **rupee cost, itemised**. Example (real
   engine output, independently re-derived): a ₹79,900 phone, 9 months, 15% bank rate, ₹4,000 instant
   discount lost, ₹299 fee, advertised 0% → **true APR 17.59%, hidden cost ₹5,212.01** (₹4,000 lost
   discount + ₹352.82 fee with GST + ₹859.17 GST on interest).
2. **Loan KFS check.** A KFS PDF is read **inside the phone's browser**; PAN, Aadhaar, phone and account
   numbers are masked before anything is sent. The app checks the seven KFS disclosures (RBI/2024-25/18)
   and applies the January 2026 prepayment rule (RBI/2025-26/64) **correctly**: it bans foreclosure
   charges on floating-rate loans only, so fixed-rate loans are never wrongly called illegal.
3. **Lender and app check.** Looks the lender up in a curated list of RBI-published digital lending apps,
   converts "1.5% per month flat" to a real annual rate, and always links to RBI's own directory, because
   absence from our list never proves an app is illegal.
4. **Ask someone you trust.** One tap sends the verdict to a parent or friend's phone, who answers
   *Wait / Proceed carefully / Reject* live.
5. **Hindi voice, cooling-off reminder, dispute letter.** The verdict is spoken in Hindi (Amazon Polly);
   a calendar reminder is set for the RBI cooling-off exit window; a ready letter to the lender's
   grievance officer cites the exact RBI rule and the escalation path (lender first, then a 30-day wait,
   then RBI's complaint portal).
6. **Public APR Fairness Index.** Real, anonymous audits roll up into a public index. A cell is hidden
   until it has at least 5 real audits, and sample runs are never counted.

**Design rules we keep:** all money math is deterministic Python (no AI does arithmetic or legal
verdicts); zero personal data is stored; every compliance flag cites the circular; every audio, OCR and
live path degrades to a working fallback.

## 4. Impact and how we measure it

- **What a user gains:** the true cost in seconds, the rupees at stake, and a clear next step.
- **Measured, not claimed:** we audited **`[FILL: N]` real offers** (median advertised 0%, median true
  APR `[FILL]`%, median extra cost ₹`[FILL]`), and in a **`[FILL: n]`-person before/after trial**,
  `[FILL: X]` of `[FILL: n]` identified the true cost with the app versus `[FILL: Y]` without; median time
  to the answer `[FILL: A]` s without versus `[FILL: B]` s with.
- **Sample size and limits:** small convenience sample of students and families; not representative of
  India. We report raw counts.

## 5. What is new

Existing tools (for example the pFinTools browser extension) compute No-Cost EMI cost on **Amazon and
Flipkart on a desktop**. KarzSach adds a **mobile-first** flow that also works from a screenshot (any
merchant, any app, an in-store quote), **in-browser KFS PDF checking with local PII scrubbing**,
**rule-cited RBI compliance** (including the fixed-versus-floating distinction), an **RBI app lookup**, a
**live second-opinion loop**, **Hindi voice**, and a **public, privacy-safe index** built from real
audits. We do not claim to be the first at any one of these.

## 6. Honest limits

KarzSach is an educational screening aid, not financial or legal advice. Our lender list is a curated
subset (RBI's directory has no public API); contact details change, so users must confirm them on the
lender's page. The app screens disclosures; it does not decide whether a lender acted unlawfully.
Real-screenshot OCR depends on Amazon Rekognition and has `[FILL: tested / not tested]` accuracy
on our sample.
