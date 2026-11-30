# KarzSach: Real-Data Collection Protocol (30 Nov)

Why this matters: the judges give the most weight (30%) to *Bharat Impact*, and the code cannot supply
that. Only real offers and real people can. This protocol makes the evidence honest and defensible.

## The one rule

**Never fabricate, adjust or "round into shape" a data point.** A small, honest dataset beats a large
suspicious one. If we find that most offers are fair, we report that. The index already refuses to
show any cell with fewer than 5 real audits, and it excludes every sample/demo run.

## What to collect (targets, not promises: report whatever we actually get)

| Dataset | Target | Where it goes |
|---|---|---|
| Real "No-Cost EMI" checkout offers (screenshots or typed numbers) | 30-50 | The live app, with **Contribute anonymously** ticked (`demo_flag=false`) |
| Public loan KFS/sanction sheets people choose to share | 5-15 | The live app, after the in-browser PII scrub |
| Lending apps checked against the curated list | 25 | Log sheet only (these are lookups, not audits) |
| Before/after comprehension trial | 20 people | `templates/comprehension_trial.csv` |

## Sourcing and consent

1. Use only offers people **actively choose to share** (friends, family, classmates, your own purchases,
   public merchant pages). Say clearly: "this is for a student hackathon; I will not store your name,
   phone, PAN or Aadhaar".
2. Enter **only the offer numbers**: price, discount lost, fee, tenure, EMI, bank rate, lender.
   Never type a name, phone, account number, PAN or Aadhaar. The server rejects PAN/Aadhaar-shaped
   text, and the PDF scrubber removes them in the browser, but do not rely on the safety net.
3. Do not pay, apply or sign anything to "collect" an offer. Looking at a checkout page is enough.
4. Public merchant pages are fine to read manually. Do **not** scrape, bypass a CAPTCHA, or use anyone's
   account without permission.

## Logging each offer (`templates/offer_log.csv`)

Every audit also gets one row in the log: a unique id, date, source type (`own purchase`,
`consented friend`, `public merchant page`), category, lender tier, the audit id shown in the app, and a
one-line honest note (for example "screenshot was blurry, numbers typed by hand"). The log is the paper
trail for the claim "N real offers audited"; keep it with the repo (without any personal details).

## The 20-person comprehension trial

Goal: a *measured* before/after number for the demo (for example "X of 20 correctly identified the true
cost; the median time to the answer dropped from A s to B s").

1. Pick one real No-Cost EMI offer and show it to each person as the merchant shows it. Ask: "What is
   the real yearly interest rate, and how many rupees extra will you pay compared with paying cash?"
   Record their answer and the time taken. This is the **before** (use a stopwatch, no hints).
2. Show the same offer in KarzSach. Ask the same two questions. This is the **after**.
3. Record whether each answer was within 1 percentage point and Rs 200 of the app's figure.
4. Report the raw counts. Do **not** drop participants who "did badly" or re-run until it looks good.
   State plainly that n=20 is a small, convenience sample of students.

## What we can and cannot claim

- We **can** say: "N real offers audited; median advertised rate 0%; median true APR X%; median extra
  cost Rs Y; A of B people understood the cost faster with the app" (with the real numbers).
- We **cannot** say: that any offer was illegal (the engine screens disclosures, it is not legal advice),
  that numbers represent all of India, or that any lender acted wrongly. Fixed-rate loans are outside the
  January 2026 prepayment rule (RBI/2025-26/64), and the app says so.
- If fewer than 5 real audits exist for a category, the public index correctly shows nothing for it.
  Say so rather than lowering the threshold.

## Hour-by-hour (suggested)

1. After the live URL works: split the team and collect in parallel (about 3 hours).
2. Run the comprehension trial (about 1 hour, ideally with people who have not seen the app).
3. Freeze data at least 3 hours before the deadline; take the numbers for the video from the live index.
