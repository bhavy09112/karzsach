# Hunter 3: Government services, welfare schemes and everyday paperwork

Date of research: 28 Nov 2026. Submission deadline is 30 Nov 2026, so the "2 days" are real. Pick fast.

Verification legend used below:
- [OPENED] = I fetched and read the page in this session.
- [SNIPPET] = only seen in a web-search result summary, not opened. Treat as unverified until you click it.
- [KNOWLEDGE] = from my own background knowledge, not checked in this session. Verify before putting in the Idea Brief.

## Ranking at a glance

| Rank | Idea | Why it ranks here |
|---|---|---|
| 1 | **Virasat Saathi** - "a family member died, here is exactly what the bank may and may not ask, and a pre-filled claim kit with a 15-day clock" | Crisp, verifiable legal rules (RBI directions) -> deterministic, low AI risk, vivid demo, strong "rights" innovation |
| 2 | **Kyon Ruka?** - "why was my PM-Kisan / ration / scholarship stopped, and the exact fix, in my language" | Biggest and most Bharat-flavoured problem, but fuzzier to build and some root causes (worn fingerprints) cannot be fixed by software |
| 3 | **Appeal Autopilot** - speak a grievance, get an RTI / complaint drafted and an escalation clock that files the *next* step for you | Real data, but RTI drafters already exist and state rules vary |
| 4 | **Sarkari Chitthi** - photo of a notice/SMS -> "is it genuine, what do I owe, by when" in regional language | Easiest to build, weakest on novelty (general LLMs already do the explaining) |

Considered and dropped: plain scheme-eligibility chatbot (MyScheme exists, done to death); land records (28+ state systems, no clean input); eCourts case status (captcha-protected, scraping is fragile and ToS-risky); automating UDGAM / PM-Kisan portal lookups (login + OTP, would need private access).

Cross-cutting AWS facts I checked [OPENED]:
- Amazon Transcribe supports hi-IN, ta-IN, te-IN, mr-IN, bn-IN, gu-IN, kn-IN, ml-IN, pa-IN, or-IN and en-IN in batch (https://docs.aws.amazon.com/transcribe/latest/dg/supported-languages.html). Good for voice input.
- Amazon Polly has Hindi (hi-IN: Aditi, Kajal, Arjun, Kiara) and Indian English only; no Tamil/Telugu/Marathi/Bengali voices (https://docs.aws.amazon.com/polly/latest/dg/available-voices.html). So "read aloud" works in Hindi/English; other languages are text + Transcribe voice-in only. Be honest about this in the demo.
- Textract Core detects printed text/handwriting/forms; the page I opened does not list supported languages, and I could not confirm Devanagari support (https://docs.aws.amazon.com/textract/latest/dg/what-is.html). Plan to use a Bedrock multimodal model for Hindi-script OCR, Textract only for English documents.
- Free-tier caveat [KNOWLEDGE]: Bedrock is pay-per-use, not an always-free service; the brief says you get up to $200 credits on a new account, so budget Bedrock out of credits and set a billing alarm. Lambda, API Gateway, DynamoDB, S3, CloudFront, SNS, EventBridge have usable free tiers. Check Transcribe/Polly/Translate/Textract free-tier allowances in your own console.

---

## IDEA 1: Virasat Saathi (death-in-the-family bank-claim navigator)

### (1) Pitch
When someone dies, the family gets a rights-aware claim kit: answer 5 questions (or speak them in Hindi/Odia/Tamil), and get the exact documents the bank is allowed to ask for under RBI's 2025 rules, pre-filled claim forms, a 15-day deadline timer, and an auto-drafted "you owe me interest" escalation letter if the bank is late.

### (2) The problem and evidence
- Bank deposits of dead relatives are hard to claim, and branches often improvise document demands. The RBI itself had to issue new "Settlement of Claims in respect of Deceased Customers of Banks Directions, 2025" (issued 26 Sep 2025; banks must implement by 31 Mar 2026). [OPENED] https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12901&Mode=0
- What the rules now say [OPENED, same RBI page]:
  - Nominee registered: only claim form (Annex I-A), death certificate, nominee's ID. No succession certificate, probate or indemnity bond "regardless of amount".
  - No nominee: simplified route below Rs 15 lakh (Rs 5 lakh for co-operative banks): claim form I-B, death certificate, ID, indemnity bond I-C, no-objection letters from other heirs (I-D), and a legal-heir certificate OR a declaration by a well-known independent person (I-E). No third-party surety.
  - Banks must settle deposit claims within 15 calendar days of receiving complete documents; if the bank is at fault it pays interest at no less than Bank Rate + 4% p.a.; for lockers it is Rs 5,000 per day of delay. Banks must publish the forms at branches and on websites.
- The knowledge gap is the problem: the directions exist, but a grieving family does not know paragraph 9 from paragraph 10. Anecdote that went global: a 52-year-old man in Odisha carried his dead sister's skeleton to a bank to prove she had died; he said he could not get the death certificate, the bank denied wrongdoing and said other legal heirs had come forward. [OPENED] https://www.ynetnews.com/article/rkaqbjzrze (BBC-sourced report, a single anecdote, disputed by the bank, not a statistic).
- Scale of money stranded: about Rs 2.2 lakh crore of unclaimed financial assets as of Dec 2025: bank deposits Rs 97,545 cr, shares/dividends Rs 89,004 cr, insurance Rs 20,062 cr, EPF Rs 10,915 cr, mutual funds Rs 3,452 cr. The article lists "missing nominations, unreported deaths, low awareness among heirs, no unified registry" as reasons. [OPENED] https://www.businesstoday.in/personal-finance/news/story/rs-22-lakh-crore-unclaimed-funds-lie-idle-across-banks-epf-insurance-stocks-mfs-524958-2026-04-10 (note: not all of this is "deceased customer" money, a lot is forgotten accounts).
- Other figures seen only in search snippets [SNIPPET]: unclaimed bank deposits Rs 67,003 cr as of 30 Jun 2025; UDGAM had 18.86 lakh registered users as of 1 Mar 2026; RBI "Your Money, Your Right" campaign. Not opened.
- Not found: any systematic survey of how often families are harassed or how many claims are delayed. All evidence for harassment is anecdotal/commentary. Say so in the brief.

### (3) Who is affected
Anyone with a deceased relative who held a bank account or locker, which is most families at some point. Most acute: widows, elderly parents, rural and low-income families (Jan Dhan / RRB accounts), and people without a death certificate or legal-heir paperwork. I do not have a verified count of "deceased-customer claims per year"; do not invent one. Use the Rs 97,545 cr unclaimed-deposits figure and the Rs 2.2 lakh cr total as the scale.

### (4) What exists and why it falls short
- UDGAM (RBI) finds forgotten deposits across ~30 banks (login/OTP; [SNIPPET]). It is a *search* tool, it does not tell you how to claim.
- Bima Bharosa (insurance), MITRA/MF Central (mutual funds), EPFO, IEPF are separate portals [OPENED via Business Today]; no unified registry and no unified how-to.
- Banks publish the forms on their sites but in English, buried, and branch staff vary. Legal-heir blogs (e.g. LegalRaasta [SNIPPET]) are generic and many pre-date the Nov 2025/Mar 2026 directions.
- A general chatbot may quote outdated rules (the directions are only ~1 year old) and cannot fill the RBI annexure forms or run your deadline clock.

### (5) Solution and 3-minute demo
Solution: a guided wizard + rules engine + document generator + deadline tracker.
1. Input by voice or buttons: relationship, does the deceased have a nominee on the account, bank type (commercial / co-operative), approximate balance, locker yes/no, any dispute among heirs, any missing person angle. Voice-in via Transcribe in a regional language; an LLM only maps the speech to these 6 fields.
2. Rules engine (plain code, not LLM) maps to RBI paragraphs 9 / 10 / 15 / 18 and outputs "Documents the bank may ask: 3. Documents it may NOT insist on: succession certificate, probate, indemnity bond".
3. Generate a pre-filled PDF of the claim form (Annex I-A or I-B) and, if needed, I-C, I-D, I-E drafts; plus a covering letter citing the paragraph numbers.
4. Start a 15-day timer when the user taps "I submitted all documents on <date>". EventBridge Scheduler + SNS/SES sends reminders; on day 16 the app drafts a delay letter claiming Bank Rate + 4% interest and the next-step escalation (bank grievance officer, then RBI complaint portal; RBI Ombudsman route is [KNOWLEDGE], verify the current RB-IOS steps).
5. Side panel "other money to chase": checklist linking UDGAM, Bima Bharosa, EPFO, MF Central, IEPF.

Demo story (3 min): Open with the Odisha skeleton headline (15 sec). Meet "Kamla", 62, whose husband died; her husband's RRB passbook shows a nominee. She speaks in Hindi into the phone. App shows: "Bank can ask for 3 things only", generates the filled claim form PDF in seconds, and shows the countdown. Fast-forward the timer in the demo (a hidden "advance 16 days" button) and the app generates the interest-claim letter. Close with Rs 97,545 crore sitting unclaimed and the one-line impact: "every family walks into the branch knowing the rule".

### (6) AWS architecture, data, legal
- S3 + CloudFront (static React/Vite front end) or Amplify Hosting.
- API Gateway + Lambda (Python): rules engine, PDF generation (reportlab), letter templates.
- Amazon Transcribe (batch or streaming, hi-IN/ta-IN/te-IN/mr-IN/bn-IN/or-IN): voice answers.
- Amazon Bedrock (Claude or Nova Lite): turn transcript into structured fields; plain-language explanation in user's language. Amazon Translate as a cheaper path for static text.
- Amazon Polly (Hindi voice): read the "what you need" summary aloud. English/Hindi only.
- DynamoDB: case record (no Aadhaar numbers, minimal PII, TTL auto-delete in 30 days).
- EventBridge Scheduler + SNS/SES: day-15/16 reminders. SES sandbox needs verified recipient addresses; SNS SMS to Indian numbers has DLT registration requirements [KNOWLEDGE], so use email/WhatsApp-style link or in-app for the demo.
- Optional: Textract on a photographed death certificate/passbook (English) to pre-fill names/dates.
- Data sources: RBI directions text and annexure forms (public regulator document). Legal risk: low-medium. Not legal advice; add disclaimers; do not assert guaranteed outcomes; verify paragraph numbers against the final RBI text; insurance and EPF rules are NOT verified here, so keep them as link-outs unless you read IRDAI/EPFO rules yourselves. Indemnity bonds may need stamp paper (state specific) [KNOWLEDGE], say "bank will tell you the stamp value".

### (7) Feasibility (4 students, ~2 days)
- Day 1: rules engine (one afternoon, it is a decision tree), PDF templates for I-A/I-B, front end wizard, deploy on S3/CloudFront + Lambda. Day 2: voice input, timer + email reminders, polish, demo video.
- Riskiest part: faithfully reproducing the RBI annexure forms and getting the legal logic right (read the real PDF annexures carefully; have one person act as "legal reviewer"). Second risk: SMS reminders (DLT) so use email.
- Fallback: drop voice and Textract; ship wizard + PDF + timer in English/Hindi only. That alone is a complete product.

### (8) Why innovative
It converts a fresh regulatory change into a user-side tool: "know your rights + generate the paperwork + enforce the clock". Most "Indian govt AI" demos explain; this one produces compliance artefacts and tracks the *institution's* obligation. The deterministic rules engine plus LLM only for intake is also a defensible design choice for judges ("we do not let the LLM decide legal rights").

### (9) Weaknesses (honest)
- A PDF does not force a branch manager to comply; the real behaviour change depends on the family printing it and pushing. The interest-claim letter may not be effective in practice.
- Evidence of widespread harassment is anecdotal; the Odisha case was disputed by the bank.
- Applies to banks (verified). Insurance/EPF/MF rules are different and unverified here.
- Target users may be older/low-digital; an assisted use model (a CSC operator, a grandchild, or an NGO) is more realistic than direct use. Say so.
- Rules could change or have bank-specific variants (co-operative banks: Rs 5 lakh threshold, banks may set higher limits).
- Not an explicit "welfare scheme", but it is paperwork pain with Indian-specific law; check that the team is comfortable with that framing.

---

## IDEA 2: Kyon Ruka? (why was my benefit stopped, and the exact fix)

### (1) Pitch
Upload a screenshot or photo of a stuck PM-Kisan / ration card / scholarship status (or speak the problem). Get the likely reason in your language, a step-by-step fix with the right office, and a ready letter, plus a "name mismatch" check across Aadhaar, bank passbook and school/land records before the next payment fails.

### (2) The problem and evidence
- Payments now stop first and explanation comes later. The Wire (7 Jan 2026): 48+ lakh PM-KISAN farmers (about 5% of 10.64 crore registered) had not completed eKYC as of 11 Jul 2025 so their Rs 6,000/year was withheld; 1.12 crore farmers were marked ineligible; in a field study of 300 Adivasi farmers in Andhra Pradesh marked ineligible, about 40% were actually eligible (small sample, advocacy authors). Quote: "Payments stop first, while explanation and correction remain uncertain and delayed." [OPENED] https://m.thewire.in/article_pdf/government/ekyc-failures-leave-millions-of-farmers-cut-off-from-pm-kisan-payments
- Ration/PDS: national e-KYC completion was 75.69% as of 25 Mar 2025 (Karnataka 98.2%, Delhi 6.6%); Odisha suspended rice for over 20 lakh eligible people for non-compliance; unclear information on procedures, deadlines and consequences is listed as a failure cause. [OPENED] https://idronline.org/article/rights/infrastructures-of-exclusion-how-e-kyc-impacts-access-to-food/ . DownToEarth (28 Nov 2024): worn fingerprints led to cards being deleted for elderly/labourers; iris scan and a dealer-signed "bypass" exist but dealers are often unaware. [OPENED] https://www.downtoearth.org.in/food/weathered-hands-worn-rights-biometric-failures-block-access-to-rations-for-seniors-labourers-under-e-kyc
- Name/DOB mismatches: Lok Sabha reply 28 Jul 2025: 2.08 lakh school students in Maharashtra failed Aadhaar validation, 6.80 lakh not yet validated; reasons listed: mismatch in name/spelling/date of birth, Aadhaar not updated, DOB missing, SARAL registration errors, gender discrepancies. [OPENED] https://news.careers360.com/over-2-lakh-students-in-maharashtra-fail-aadhaar-card-validation-no-denial-of-samagra-shiksha-pm-poshan-schemes-scholarships-govt
- Scholarships: about 89 lakh fewer SC/ST/OBC scholarship beneficiaries across nine schemes between 2020-21 and 2024-25 (Rajya Sabha data via Careers360); a CAG report on Odisha said coverage dropped due to mandatory Aadhaar from 2019-20, and Aadhaar address mismatches persist. [OPENED] https://news.careers360.com/89-lakh-drop-sc-st-obc-scholarship-students-aadhaar-card-link-pre-post-matric-pms-yasasvi-shreshta-nsp-ssp-portal-delays-nep (the drop has several causes, do not attribute it all to Aadhaar/name mismatch).
- Not found: an official national count of PM-Kisan/NSP rejections broken down by reason for 2025-26 (the search I ran said it could not find one).
- Pension awareness (older data): in a survey published Jan 2021 about 30% of BPL seniors received IGNOAPS; 54% of the elderly had not heard of the widow pension scheme. [OPENED] https://www.downtoearth.org.in/economy/less-than-a-third-bpl-senior-citizens-benefit-from-old-age-pension-scheme-health-ministry-survey-74962 (data from 2017-18, dated).

### (3) Who is affected
Small and marginal farmers (PM-Kisan: 9.8+ crore families receive it [OPENED, Wire]), ration-card holders (806 million people covered under NFSA, 204 million cards [OPENED, DTE]), and scholarship students (SC/ST/OBC, tens of lakhs). Directly stuck today: tens of lakhs (48 lakh+ PM-Kisan eKYC pending is the best verified number; ration numbers are state-level and unreconciled).

### (4) What exists and why it falls short
- PM-Kisan portal "Know your status" and NSP status pages show terse codes (e.g. "Aadhaar not seeded", "Rejected by Bank" [SNIPPET from explainer sites]) with no personalised fix.
- MyScheme (https://www.myscheme.gov.in/about [OPENED]) is discovery and eligibility; the page does not mention application-status tracking or rejection diagnosis; language list not stated.
- CSCs (5 lakh+ deployed for eKYC drive per The Wire) do the actual fixing, but staff and quality vary. Explainer articles from fintech sites are generic and English-heavy.
- Gap: nobody turns "my money stopped" into "do these 3 things, here is the letter, here is the office".

### (5) Solution and 3-minute demo
- Intake: upload a screenshot/photo of the status page or SMS, or describe by voice (Transcribe). A multimodal LLM extracts scheme, status text, dates.
- Diagnosis: a curated knowledge base (hand-written by the team from official portals/FAQs, 3 schemes only: PM-Kisan, NSP scholarships, ration e-KYC) maps status strings and symptoms to causes and fixes. Retrieval + LLM explains in the user's language; the fix steps themselves come from the curated KB, not from model memory.
- "Pre-flight name check": user photographs Aadhaar (number masked by user) and passbook, or just types the names; code normalises/transliterates and fuzzy-matches (Aadhaar in Devanagari vs passbook in English, initials, missing surname), flags the mismatch and says which document to correct first.
- Output: plain-language cause, fix checklist with alternatives (e.g. for failed fingerprints: iris, OTP, face e-KYC app, bypass form; from DTE), a letter to bank/BDO/dealer, and a grievance text.
Demo: Ramesh, a farmer, shows "installment not received". App says "your eKYC is pending and your passbook name differs from Aadhaar by a spelling; do (1) face eKYC on the PM-Kisan app or CSC, (2) bank name correction letter (generated)". Show Hindi voice reply via Polly. Show scholarship student version in 20 seconds.

### (6) AWS architecture, data, legal
- S3 + CloudFront; API Gateway + Lambda; Bedrock multimodal (Claude/Nova) for reading screenshots and Hindi text; Bedrock Knowledge Bases or a simple DynamoDB/S3 JSON KB with embeddings (keep it simple: JSON KB + keyword/LLM routing is enough for 3 schemes); Transcribe for voice-in; Translate/Polly for output; DynamoDB for session state; S3 with 24-hour lifecycle for uploaded images.
- Data: official portal FAQs, PIB releases, parliament answers (public). No scraping, no portal login.
- Legal/privacy risk: medium-high. Aadhaar images are sensitive; Aadhaar Act restricts collection/storage of Aadhaar numbers [KNOWLEDGE]. Design: ask user to cover first 8 digits, never store numbers, delete uploads in 24h, process names only, show a privacy notice. Medical-advice-style disclaimer: "guidance, not an official decision".

### (7) Feasibility
- Day 1: KB for 3 schemes (5-8 causes each) + name-matcher + intake + deploy. Day 2: letters, Hindi voice, polish.
- Riskiest part: correctness of the KB (wrong advice about a Rs 6,000 payment is costly) and keeping up with changing eKYC rules; also screenshot variance across state portals.
- Fallback: text-only symptom picker ("what does your status say?" dropdown) + name checker, one scheme (PM-Kisan) done well.

### (8) Why innovative
Most govt-AI projects help you *find* a scheme; this helps you *keep* it. "Rejection decoding + document name consistency check" is a distinct, testable function, and the transliteration-aware name matcher is a real, demoable piece of engineering.

### (9) Weaknesses (honest)
- Many root causes are physical/administrative (worn fingerprints, no Aadhaar-linked phone, dealer refusal); software cannot fix them, only inform. The best-evidenced figures are advocacy/press analyses.
- Status text variety across states and portals could break the diagnosis; KB must stay small.
- Needs a Hindi/regional-literate UI and voice to reach the actual users, but those users mostly go via CSCs or relatives; direct adoption is uncertain.
- Privacy handling of Aadhaar images can draw judge questions.

---

## IDEA 3: Appeal Autopilot (speak a grievance, never miss the next legal step)

### (1) Pitch
Say your problem in your language; the app picks the right forum (RTI, CPGRAMS, consumer helpline, bank grievance), drafts the application, then tracks the statutory clock and auto-drafts the *next* step (RTI first appeal, second appeal, escalation) when the deadline lapses.

### (2) The problem and evidence
- RTI volume and failure modes: CHRI study of the CIC 2024-25 annual report (reported June 2026): 13.81 lakh replies; about 57,985 rejections; first appeals are about 2.5 times the rejections; nearly 40% of first appeals were still pending at year-end; pending applications up 3%. [OPENED] https://www.counterview.in/2026/06/rti-at-21-study-flags-data-gaps-rising.html
- Official rejection rate fell to 3.26% in 2024-25 from 7.21% in 2013-14 (Rajya Sabha reply, 23 Mar 2026). [OPENED] https://theprint.in/india/rejection-rate-of-rti-applications-came-down-to-3-26-per-cent-in-2024-25-centre-in-rajya-sabha/2886538 . So the *rejection* rate is not high; the problem is delays, appeals and unclear next steps. Do not oversell "RTIs get rejected".
- Rules a layperson misses [OPENED, practitioner wiki, not an official source]: fee Rs 10 non-refundable; officer must reply in 30 days else deemed refusal; first appeal within 30 days; second appeal within 90 days; common mistakes: asking "why" instead of for records, vague scope, wrong authority. https://righttoinformation.wiki/why-rti-gets-rejected
- CPGRAMS (central grievances) and NCH: CPGRAMS Jan-Nov 2025: 7,49,980 receipts, 7,69,828 disposed, 1,65,930 pending; NCH logged about 14.26 lakh grievances up to Oct 2025; e-Jagriti consumer commission: 1,62,474 cases filed in 2025. [SNIPPET, from PIB/Lok Sabha-sourced search results, not opened] Good scale indicators but verify before citing.
- A claim that "60% of Delhi RTI appeals are rejected over technicalities" appeared in an opinion piece with no primary source [SNIPPET]: do not use.

### (3) Who is affected
Anyone who needs a government record or redress (residents with a pending pension, ration, land, utility or police issue). Millions of filings a year (CPGRAMS about 7.5 lakh per 11 months; RTI replies 13.8 lakh per year at the Union level only; state RTIs additional and unquantified here).

### (4) What exists and why it falls short
- rtionline.gov.in for Union departments, CPGRAMS (pgportal), NCH 1915 (17 languages per a search snippet), e-Jagriti [SNIPPET/KNOWLEDGE; not opened]. They are filing portals, English-first, with no "what next if no reply" guidance.
- RTI-drafting websites and NGOs exist [KNOWLEDGE], so "draft an RTI" is not new.
- Lawyers and touts fill the gap for money.

### (5) Solution and 3-minute demo
Voice/text in -> forum selector -> RTI or complaint draft in English (official language of the filing) with a plain-language mirror in the user's language -> "clock" in DynamoDB -> EventBridge schedules reminders at day 25 and day 31 -> app drafts first appeal automatically, then second appeal. Demo: a pensioner's pension not credited; voice in Hindi; app drafts RTI to the right PIO type (user supplies the department), shows the 30/30/90 timeline, then jumps ahead on screen and produces the first-appeal letter.

### (6) AWS architecture, data, legal
Transcribe, Bedrock (drafting with strict templates), Translate, Polly (Hindi), DynamoDB, EventBridge Scheduler, SES/SNS, S3, Lambda, API Gateway, CloudFront. Data: RTI Act text (public), templates. Legal risk: low-medium; this is document drafting, not representation. State RTI rules (fees, formats, forms) differ [KNOWLEDGE], so restrict the demo to the central RTI Act.

### (7) Feasibility
- 2 days is fine: templates + clock + reminders + voice-in. Riskiest: legal accuracy of state variants and choosing the correct PIO/authority (users must supply the department; we cannot scrape directories). Fallback: RTI-only, central only, English/Hindi.

### (8) Why innovative
"Deadline-aware appeal automation" (the app watches a statutory clock and acts) rather than a one-shot drafter. Moderate novelty.

### (9) Weaknesses (honest)
- Cannot file on the user's behalf (RTI Online needs payment/login); the user still has to submit, which breaks the loop.
- RTI drafters already exist, so judges may see it as templated; weaker evidence of unmet need than ideas 1-2 (official rejection rate is only 3.26%).
- We cannot know whether the reply arrived unless the user tells us.

---

## IDEA 4: Sarkari Chitthi (is this notice real, and what do I owe by when?)

### (1) Pitch
Photograph a "government" notice, SMS or letter (e-challan, income-tax intimation, utility/bank notice); get a verdict on whether it looks genuine, a plain-language explanation in your language read aloud, the amount and deadline, and a reminder.

### (2) The problem and evidence
- Fake e-challan SMS scams: the I4C/MHA warned of a surge in phishing via fake e-challan SMS; Sanchar Saathi guidance says Traffic Police never send payment links by SMS/WhatsApp/email; real challans are checked on mParivahan; fraud domains are often .in rather than gov.in. [SNIPPET: search summary of several news pages and the Sanchar Saathi PDF https://sancharsaathi.gov.in/SancharSaathiDocuments/FakeTrafficChallan/FakeTrafficChallan.pdf; none opened.] I found no official complaint-count figure.
- Income-tax 143(1) intimations: explainer sites say many taxpayers mistake an automated intimation for a notice or assessment; a 2023 Business Standard item cites about 22,000 taxpayers getting mismatch intimations [SNIPPET; commercial explainer sites, low quality evidence].
- Language/legalese barrier is real but I have no quantified Indian figure for it; the Supreme Court has translated roughly 36,000 judgments into Hindi and 47,000 into other languages via SUVAS per an India Legal Live article [SNIPPET, not opened], which shows the system itself acknowledges the language gap for court documents.

### (3) Who is affected
Smartphone owners across India who receive official-looking messages/letters, first-generation digital users, senior citizens. No reliable count of people who misread notices; fraud exposure is the quantifiable angle (find the I4C/NCRP figure yourself before the brief).

### (4) What exists and why it falls short
Sanchar Saathi / cybercrime.gov.in / 1930 handle reporting; banks run awareness campaigns; any LLM (ChatGPT/Gemini/Claude) can explain a pasted notice. Gap: a purpose-built, regional, voice-first flow with deterministic scam-pattern checks and a deadline reminder.

### (5) Solution and 3-minute demo
Upload a photo/screenshot or paste SMS -> Bedrock multimodal extracts sender, link domain, amount, deadline -> rule checks (domain not gov.in, payment link in a challan SMS, urgency language) + LLM explanation -> verdict card (red/amber/green) + Hindi voice via Polly + "remind me" via EventBridge/SNS -> "report" deep links to 1930 / cybercrime.gov.in. Demo: fake challan SMS flagged; a genuine IT intimation explained as "no demand, nothing to pay".

### (6) AWS architecture, data, legal
S3 + CloudFront, API Gateway + Lambda, Bedrock multimodal, Textract (English printed notices), Translate, Polly (Hindi), DynamoDB, EventBridge + SNS. Low legal risk; avoid asserting "this is definitely a scam" (use probabilities and disclaimers).

### (7) Feasibility
Easiest of the four: 1 day for MVP. Riskiest: false negatives/positives on the genuine-vs-fake verdict; keep rules transparent. Fallback: pure explainer + deadline reminder.

### (8) Why innovative
Combining "comprehension" and "authenticity" in one regional voice-first flow is a useful framing, but the underlying capability is commodity.

### (9) Weaknesses (honest)
- Weakest novelty: a general LLM does the explanation already; weakest evidence on scale of "notice confusion".
- Overlaps with scam-detection projects that other teams (and other hunters) may pick.
- Verdict accuracy and liability if the app says "safe" and it is not.

---

## Recommendation

Build Idea 1 (Virasat Saathi). It has the cleanest 2-day scope, verifiable legal rules, a demo with a visible "wow" (filled form and countdown), and it avoids the "LLM chatbot wrapper" trap. If the team wants the broader Bharat-impact story (farmers, ration, students), Idea 2 is the stronger *problem* but needs tighter scoping to a single scheme (PM-Kisan) to be safe. Ideas 3 and 4 are better treated as add-on features (the deadline clock and voice flow can be reused inside Ideas 1 or 2).

Items to verify before writing the Idea Brief: the [SNIPPET] numbers (CPGRAMS/NCH/e-Jagriti, UDGAM, I4C), whether Odisha Grameen Bank-type RRBs are covered by the RBI directions as "banks" (the page I read says commercial and co-operative banks), the current RBI complaint escalation steps, and free-tier limits for Transcribe/Polly/Translate/Textract in your account.
