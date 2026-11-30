# KarzSach: 3-minute demo script (video under 3:00; same flow for Demo Day)

Record on a real phone at 375 px width (screen record), with the live CloudFront URL visible once.
Rehearse twice. Use **real** numbers only; replace every `[FILL]` from your real data.

| Time | On screen | Say (short, plain, calm) |
|---|---|---|
| 0:00-0:20 | A real "0% No-Cost EMI" checkout (a phone you or a friend actually saw). Freeze on "₹8,878 × 9, Interest ₹0". | "Every day, millions of Indians tap zero percent EMI. About 690 million retail loan accounts exist in India, and loans are the biggest source of RBI Ombudsman complaints. The advertised rate is zero. What does it really cost?" |
| 0:20-1:00 | KarzSach home → **Checkout**: upload the screenshot (or tap *Try a sample*, which is labelled a sample). The result appears. Zoom on **Advertised 0% / True APR 17.59%** and **₹5,212.01 hidden cost**, then the three lines. | "KarzSach reads the numbers and computes the true yearly rate: 17.59 percent, not zero. That is ₹5,212 more than paying cash: ₹4,000 discount lost, ₹353 fee with GST, and ₹859 GST on the interest the merchant 'pays'." |
| 1:00-1:25 | Tap **Hear it in Hindi** (Polly). Then **Ask someone**: on a second phone, the parent's screen shows the verdict and taps *Wait*. The first phone updates. | "It speaks the verdict in Hindi. And before you accept, one tap shows a parent or friend the same card. They reply, and you see it within a couple of seconds." |
| 1:25-2:00 | **Loan KFS**: drop a real sample KFS PDF; show "read inside your phone" and the masked preview (PAN/phone masked). Show the 7/7 disclosures and the prepayment verdict. | "For a loan sheet, the PDF never leaves your phone; personal numbers are masked first. It checks the seven RBI disclosures and applies the January 2026 prepayment rule correctly: it bans foreclosure charges on floating-rate loans only, so we never call a fixed-rate loan illegal." |
| 2:00-2:25 | **Is this loan app legal?**: search a known app; show *found in our verified list* and the RBI link; search an unknown name; show the honest "not in our list is not proof" message. Show the **dispute letter** and the cooling-off **.ics** reminder. | "It checks the lender against a curated RBI list, and tells you honestly what it can't know. If something is wrong, you get a ready letter that cites the rule and the path: lender first, then RBI's complaint portal." |
| 2:25-2:50 | **Fairness Index**: show real numbers `[FILL: N real offers, median true APR, median extra cost]` and the trial result `[FILL: X of n vs Y of n; A s → B s]`. If a cell is hidden, say so. | "We audited `[N]` real offers. The median true cost was `[..]`. In a `[n]`-person trial, `[X]` people understood the real cost with KarzSach, versus `[Y]` without. Small sample, honestly reported." |
| 2:50-3:00 | The architecture diagram (S3 + CloudFront, API Gateway, Lambda, DynamoDB, Rekognition, Polly, EventBridge, Athena); the disclaimer. | "Built on the AWS Free Plan in Sydney, with no paid services. Educational screening aid, not financial advice. KarzSach: see the true cost before you tap Accept." |

## Do and don't

- **Do** show the live URL, one real offer, and the Hindi voice. **Don't** show any real person's name,
  phone, PAN or Aadhaar. Blur the screen if a real checkout shows personal data.
- **Don't** say "first in the world", "illegal" about any named lender, or quote any number you did not
  measure. If you collected fewer than 5 real audits in a category, say the index is still empty there.
- **Demo Day:** keep a laptop and two phones; have the sample, one real offer and the KFS PDF ready;
  say the limitations out loud (curated lender list, small sample, OCR depends on screenshot quality).
- **Backup:** if audio fails, the device Hindi voice speaks instead; if the network drops, show the
  pre-recorded video.
