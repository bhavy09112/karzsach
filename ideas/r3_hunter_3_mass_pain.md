# Round 3, Hunter 3: Mass daily pain ("the majority of people care")

## Honest headline
I did NOT find a 95-grade idea. Best honest scores: Idea 1 about 77/100, Idea 2 about 74/100. The reason is structural and worth knowing: almost every genuinely mass, weekly pain I tested is either already served by an app (medicines, food labels, scam checks) or has weak prevalence data for the failure itself (electricity errors). The ideas below are the two that survived an incumbent check with a real remaining gap and a deterministic core. Both are buildable in 2 days; neither is a 95.

## Killed this round (evidence-backed, do not revisit)
- **Medicine strip -> cheaper Jan Aushadhi generic.** Real pain (branded Rs 54 vs Jan Aushadhi Rs 11.10 for ciprofloxacin 250 mg x10; PIB/parliament answer, SEARCH-ONLY via eparlib/PIB). But crowded: Jan Aushadhi Sugam (official: kendra finder, generic search, MRP comparison, real-time availability per a 2026 PIB doc, SEARCH-ONLY), Pharma Sahi Daam (NPPA ceiling price + cheaper brands), MedManasa (strip scan), MedsGen (OCR), SameSalt (hackathon: strip scan, 532 brands, 23 sellers, kendras) all found by search. Gap too thin.
- **Packaged-food label decoder** ("India has no warning label yet"). Hot topic (Supreme Court, 3S and Our Health Society v UoI; FSSAI proposed red hexagon HIGH SUGAR/SALT/FAT in Sept 2026, final order not found; OPENED livelaw.in/.../549577). But FactsScan, OpenLabel, BiteSafe, TrueBite, FoodSwitch India already scan labels (SEARCH-ONLY). Killed.
- **LPG delay/black market.** Real, current (LocalCircles 1 Apr 2026, 40,000+ responses, 311 districts: 43% faced delay in the last week, 8% bought black market, OPENED localcircles.com/a/press/page/lpg-shortage-survey) but a supply-side crisis; no consumer tool fixes it. Short-weight evidence is old (2000-2006). Killed.
- **Fake job/scam checkers, heat/AQI, mandi prices:** crowded; not searched further.

---

## IDEA 1 (rank 1): "Bill Ka Sach" - photograph your electricity bill, get the audit and the plain-language reason

### Pitch
Every household with a meter gets a bill it cannot verify. Snap the bill: the app extracts units, readings, load and charges, recomputes the bill from the published slab tariff, flags what does not add up (units vs reading difference, slab arithmetic, estimated/average reading, long billing period, carried arrears), explains the bill line by line in Hindi/English with audio, and drafts the correction request. Result in under 30 seconds: "Your bill is correct, here is why it is high" or "Rs X looks wrong, here is the letter".

### Verified problem evidence and scale
- Frequency: consumer-advice sources list wrong meter reading, faulty meters, average billing and inflated bills among the most common electricity complaints. There is NO national share-of-wrong-bills statistic (I searched; SEARCH-ONLY). This is the idea's biggest evidence hole.
- 2026 salience: Uttar Pradesh prepaid smart-meter row. Protests over high bills, faulty readings; state moved all smart meters to postpaid in May 2026 (SEARCH-ONLY, businesstoday 2026-05-05). More than 5 lakh UP consumers were charged up to Rs 6,016 for meters costing about Rs 2,800; about Rs 200 crore refund via bill adjustment (OPENED freepressjournal.in/india/up-govt-to-refund-200-crore-to-consumers-over-smart-meter-overcharging-row). Rajasthan consumers report 10-15% higher bills after smart meters (anecdotal, SEARCH-ONLY). Vadodara resident billed Rs 9.24 lakh vs normal about Rs 2,000, billing error admitted (SEARCH-ONLY). These are real cases but anecdotes, not rates.
- Mumbai: about 4 lakh consumers with unreadable meters billed on estimated average, followed by complaints (SEARCH-ONLY, single episode).
- Number of households: electricity consumers run to tens of crores (UNVERIFIED; get CEA figure before quoting).
- Slab cliffs make errors expensive: a Pakistani source notes one extra unit can lift a low-unit bill from Rs 2,300 to over Rs 8,000 (SEARCH-ONLY; Pakistan, illustrates mechanism only; do not present as India data).

### Who is affected
Every metered household and small shop, disproportionately low-literacy and elderly users who pay without reading, and the 2026 smart-meter transition cohort. Pain is monthly.

### Incumbents and the exact gap (SEARCH-ONLY, not hands-on tested)
- DISCOM apps (e.g. MSEDCL app: bill view, pay, self meter-reading photo submission) and BBPS payment apps: show and collect the bill; they do not audit it.
- Bajaj Finserv, Shriram Finance, NoBroker etc. "bill calculators": manual unit entry, one state each, no bill photo, no discrepancy detection.
- Citizen guides ("how to dispute"): static text.
- I found no Indian tool that OCRs a bill and audits slab math (SEARCH-ONLY; a fresh dedicated search of GitHub/Play Store should be done day 1). Closest is Pakistan's Power Smart (photo of meter). Remaining gap: read the bill, recompute, explain, draft the dispute.
- Honest caveat: a DISCOM could ship this tomorrow; and many bills are simply correct (then the product is an explainer, less dramatic).

### 3-minute demo, beat by beat
1. 0:00-0:25 Story: "Rs 9.24 lakh bill (Vadodara), 5 lakh UP smart-meter consumers overcharged, 4 lakh Mumbai consumers on guesswork. You pay Rs 1,500-3,000 a month and cannot check it." Majority hook: everyone in the room has a bill.
2. 0:25-1:10 Live: phone photo of a bill (clearly labelled as a SYNTHETIC sample built from real MSEDCL/state layout; plus a judge's own bill if it is a supported DISCOM) -> upload -> 10 s result card.
3. 1:10-1:55 Result: "Units billed 412 vs reading difference 312. Rs 640 extra. Estimated reading flag. Slab maths checked." Polly reads the verdict in Hindi.
4. 1:55-2:30 One tap: dispute letter (to JE/SDO with CGRF escalation route) in English/Hindi, with photo evidence list.
5. 2:30-3:00 Impact: "Before: hours at the office or silent overpayment. After: 30 seconds." Counter of bills checked and Rs flagged in the pilot test.
Metric: (a) time to verify a bill, hours -> under 30 s; (b) in a 20-bill test set (public sample bills plus team families' bills, with 5 seeded errors), detection rate and false-alarm rate, reported honestly; (c) Rs flagged per erroneous bill.

### AWS architecture
- S3 (presigned upload, 24 h lifecycle delete; bills carry name/address) + CloudFront (static PWA). Free Tier.
- API Gateway + Lambda (Python): the audit engine is plain deterministic code over a versioned tariff JSON (2 DISCOMs only, each with tariff-order URL, validity dates, slabs, fixed charge, duty). Free Tier. This is the product, so the demo cannot fail on AI.
- Amazon Textract AnalyzeDocument (Queries + Tables): extracts units, previous/current reading, load, period, total. Paid Plan only (OPENED docs.aws.amazon.com/accounts/latest/reference/supported-services-sign-up-new.md); Textract endpoints exist in ap-south-1 and ap-southeast-2 (OPENED docs.aws.amazon.com/general/latest/gr/textract.html). Textract handles Latin script; the bill's numbers/labels in English are fine, regional-only bills are out of scope. Fallback: 8-field manual form prefilled by Textract so user confirms (also the human-in-loop trust step), plus 3 canned sample bills.
- Amazon Bedrock (Free Tier listed; actual model access in a new India/Sydney account is UNVERIFIED, test day 1): turn audit JSON into a short plain-language explanation. Fallback: template strings per finding (deterministic, translated by the team).
- Amazon Polly (Free Tier listed): Hindi voice (Kajal/Aditi per earlier judges, UNVERIFIED by me; test the region). Fallback: browser speech synthesis.
- DynamoDB: anonymous counters and audit results (no PII), CloudWatch logs.
- Justification summary: Textract = reading messy photos; Lambda = trustworthy maths; Polly = low-literacy access; Bedrock only for wording, never for numbers.

### 2-day MVP scope
In: upload + confirm fields + 2 DISCOM tariffs + 6 checks (units vs readings, slab recompute, fixed charge vs load, duty/surcharge sanity, estimated-reading flag, billing-period length) + Hindi/English explanation + audio + dispute letter + deploy.
Out: payments, accounts/login, solar/ToD advice, other states, regional-language bills, DISCOM integrations, storing bills.
Riskiest part: tariff correctness and per-DISCOM bill layout/FAC (fuel adjustment) and surcharge rules. A false "your bill is wrong" claim is worse than silence. Mitigation: label results "check", show every formula and the tariff-order source, flag only differences above a tolerance, and do not auto-accuse. Kill criteria: if by hour 8 the slab recompute cannot reproduce 3 real bills of one DISCOM to within 1%, drop to the explainer-only product (still shows where each rupee goes) or abandon.

### Why innovative
Turns a document nobody reads into a verifiable, speakable object; auditing rather than payment; deterministic engine plus AI only for reading and wording (judges can see what each part does). Timely with the 2026 smart-meter backlash.

### Harsh self-score
- Bharat Impact: 22/30 (universal and monthly, but wrong-bill prevalence unknown and many bills are correct; two DISCOMs only)
- Working AWS Build: 21/25 (Textract + Lambda + Polly + S3/CloudFront well justified; needs Paid Plan; Bedrock uncertain)
- Innovation: 16/25 (no Indian OCR+audit tool found, but a calculator-plus-OCR is an incremental idea)
- Demo: 18/20 (everyone relates; own-bill moment is strong, but only if the judge's DISCOM is supported)
- **Total about 77/100.** Not 95.

---

## IDEA 2 (rank 2): "Pagar Jaanch" - is the daily wage I was paid legal? (casual workers, Hindi, icon-first)

### Pitch
A casual worker (or an NGO/union volunteer or family member) picks state, work type and skill with large icons or speaks in Hindi, enters days worked, hours, and what was paid. The app computes the legal daily minimum, overtime at double rate, and payment-delay status, says the result aloud in Hindi, and prints a one-page "claim sheet" showing Rs owed with the legal basis, to show a contractor, a union or the labour office.

### Verified problem evidence and scale
- SBI Research report (9 May 2026) on PLFS 2025: about 25% of casual workers earn below the statutory minimum wage; Chhattisgarh about 70%, Odisha 66%, Jharkhand 65%, Punjab about 37%, Maharashtra and West Bengal about 33%; women are 25% of casual workers but 45% of the underpaid (OPENED newsable.asianetnews.com/business/1-in-4-casual-workers-paid-below-minimum-wage-in-india-sbi-report-articleshow-40o61ba; news coverage, not the report itself).
- Scale: PLFS Annual Report 2025: 61.6 crore employed; casual labour about 20.2% of employment (SEARCH-ONLY, mospi.gov.in press note). Implied about 12 crore casual workers and about 3 crore below minimum (MY ARITHMETIC; not a published figure). Casual daily wage average Rs 433 (Apr-Jun 2024, PIB; SEARCH-ONLY): so a shortfall of even Rs 50-100 a day is a 10-25% pay cut.
- Law: Code on Wages 2019 principal provisions in force from 21 Nov 2025 (notification S.O. 5322(E), SEARCH-ONLY); central rules notified 8 May 2026 (SEARCH-ONLY). Overtime at not less than twice the normal rate (s.14); daily-wage workers paid at end of shift; monthly wages by the 7th of the next month (s.17) (SEARCH-ONLY via advocatekhoj/taxmann, sources partly disagree on 7th vs 10th; verify against the Gazette text). National floor wage amount: NOT FOUND, do not quote.
- Labour Ministry detected 81,475 contractor irregularities, mainly payments held up to three months (SEARCH-ONLY, secondary article).

### Who is affected
About 12 crore casual workers (construction, farm, loading, brick kiln, domestic help); women disproportionately. Pain is daily-to-weekly and measured in rupees.

### Incumbents and gap (SEARCH-ONLY)
- Employer/contractor-side ledger apps: PagarBook (reported 7M+ downloads), HajriBook, LabourKhata, WorkPe, Attendance Tracker: record attendance and pay for the payer. None found that checks the worker's pay against the legal minimum and prints a claim.
- WageIndicator India minimum-wage tables and Petpooja/nexutils calculators: web tables/calculators, own disclaimer that data may be outdated; Petpooja and nexutils disagree on Delhi unskilled; not worker-facing, not voice-first.
- Official: Shram Suvidha/e-Shram/labour office complaint routes exist; they do not compute your shortfall.
- Gap: worker-side, voice/icon-first legal check plus evidence sheet. Honest: a union or Jan Sahas-type NGO may already use spreadsheets (not searched).

### 3-minute demo
1. Story (0:00-0:30): "1 in 4 daily-wage workers is paid below the legal minimum. In Chhattisgarh it is 7 in 10. Women are 45% of the underpaid."
2. Live (0:30-1:30): Hindi voice (or icons): "Raipur, mason helper, 26 days, Rs 450 a day, 3 hours overtime a week" -> verdict: legal minimum Rs X, shortfall Rs Y/day, Rs Z for the month, overtime owed Rs W.
3. Hindi audio verdict by Polly (1:30-2:00); one-tap claim sheet with law and tariff reference (2:00-2:30).
4. Close (2:30-3:00): "Before: no way to know. After: 20 seconds and a printed claim." Pilot with 10 real workers/volunteers if reachable.
Metric: Rs/month shortfall surfaced per case; time to verdict; accuracy of the engine against 10 hand-checked state notifications.

### AWS architecture
- S3 + CloudFront static PWA; API Gateway + Lambda wage engine over a versioned JSON of minimum wages (3 states + central sphere, each with notification link, effective date and zone/skill); DynamoDB for anonymous ledger by "khata code" (no phone numbers).
- Polly Hindi for verdict audio (Free Tier). Amazon Transcribe for Hindi speech input: Paid Plan only (OPENED supported-services page); Hindi support is from my AWS knowledge, UNVERIFIED; fallback is large-icon taps and a typed form so the demo cannot fail.
- Bedrock optional, only to word the explanation; deterministic templates by default.
- Claim sheet: HTML-to-print or a Lambda-generated PDF stored in S3 with presigned URL.

### 2-day MVP scope
In: 3 states, unskilled/semi-skilled/skilled categories, daily/monthly wage, overtime at 2x, payment-delay rule, voice or icons, Hindi/English, claim sheet, deploy.
Out: filing complaints, WhatsApp bot, employer side, bonus/PF/ESI, all other states, gig platform pay.
Riskiest part: minimum wage data. Rates are per state, per scheduled employment, per skill, per zone, revised twice a year; aggregator sites disagree, so only official notifications will do, and wrong data would wrongly accuse an employer. Kill criteria: if I cannot get 3 states' current notifications into the JSON with links by hour 6, cut to the central-sphere rate only (Cleartax cites Rs 783/day unskilled, UNVERIFIED) or abandon. Second risk: real behaviour change. A worker fears losing the job; the claim sheet is more useful in the hands of unions/NGOs and family.

### Why innovative
Flips the ledger-app model to the payee; legal arithmetic made speakable; timely with the new labour codes. Not technically novel.

### Harsh self-score
- Bharat Impact: 25/30 (verified scale and equity angle, strong; weakened by the action gap and data fragility)
- Working AWS Build: 18/25 (simple stack; Transcribe uncertain; little AWS depth)
- Innovation: 14/25 (calculators exist; worker-side voice and claim sheet is a modest differentiator)
- Demo: 17/20
- **Total about 74/100.** Not 95.

---

## Best pick
**Idea 1 (Bill Ka Sach)** for the "majority should care" test: every household, monthly, the strongest AWS usage (Textract + Lambda + Polly), and the most relatable live demo. Be honest in the video that the wrong-bill rate is unmeasured and pitch the audit/explain value, not a fraud claim. Idea 2 has the better verified pain statistic (1 in 4) but weaker AWS depth and data fragility. If the team insists on Bharat Impact over everything, pick Idea 2. Neither exceeds about 77; none is a 95.

## Sources and tags
OPENED: localcircles.com LPG survey; freepressjournal UP smart-meter refund; newsable SBI casual wage report; livelaw FSSAI revised stand; docs.aws.amazon.com supported-services-sign-up-new; docs.aws.amazon.com Textract endpoints; citizenmatters Bengaluru LPG (no rules found, used only to confirm no regulated price).
SEARCH-ONLY: PLFS 2025, Code on Wages dates and sections, Jan Aushadhi price examples and app features, Pharma Sahi Daam/SameSalt/MedManasa, food label apps, electricity complaint sources, bill calculators, contractor-side wage apps, UP/Rajasthan/Vadodara/Mumbai bill cases, NHA out-of-pocket health spending 39.4% (2021-22) and 43.4% (2022-23).
UNVERIFIED: Hindi on Transcribe; Bedrock model access on a new India account; Polly Hindi voice in the account's region; any state's current tariff or minimum wage figures; national floor wage; count of electricity consumers.
