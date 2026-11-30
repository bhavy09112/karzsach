# Judgement: Campus to Cloud idea selection (16 candidates)

Judge date: 28 Nov 2026. Deadline: 30 Nov 2026 23:59 IST. Scoring uses the official weights: Bharat Impact /30, Working AWS Build /25, Innovation /25, Demo & Storytelling /20. The "Build" score already includes the hard feasibility gate (4 students, about 2 days, AWS Free Tier, end-to-end demo).

Evidence tags used here: [CONFIRMED] = I opened the page myself; [HUNTER-ONLY] = taken from a hunter file, not re-checked; [REFUTED] / [UNSUPPORTED] = a hunter claim I found wrong or not backed.

---

## 0. The most important finding: the AWS plan the hunters assumed is not what a new Indian student account gets

All four hunters planned around Textract, Transcribe, Translate, Bedrock and Polly, mostly in ap-south-1. Official AWS docs say otherwise for the "new" sign-up experience (the Free Plan with credits that the brief points students to).

1. **Textract, Transcribe and Translate are Paid-Plan-only services** in the new sign-up experience. Bedrock, Polly, Rekognition, Lambda, API Gateway, DynamoDB, S3, CloudFront, Amplify, EventBridge, SES, SNS, Cognito and Location are in the Free Tier list. [CONFIRMED] https://docs.aws.amazon.com/accounts/latest/reference/supported-services-sign-up-new.md  
   A community post on AWS Builder Center says the same (Textract, Transcribe ineligible). https://builder.aws.com/content/2zmBcwokU8Y0C1zacGmXsRDpXP6/aws-free-tier-unlock-dollar200-in-free-credits-for-new-users  
   You can upgrade to a Paid Plan and remaining credits still apply, but you cannot go back to the Free Plan, and the Free Plan itself ends at 6 months or when credits run out (account is then suspended). [CONFIRMED] https://aws.amazon.com/free/faqs/  
   Consequence: a project whose critical path needs Textract/Transcribe/Translate forces an upgrade to Paid Plan on day 1 of a 2-day build. That is workable but is a risk against "built on the AWS Free Tier" and against a surprise bill. Prefer ideas whose core works on Free-Tier-Plan services only.
2. **The new-experience account is placed in ap-southeast-2 (Sydney) for India contact addresses, not Mumbai.** [CONFIRMED] https://docs.aws.amazon.com/accounts/latest/reference/project-regions.md  
   That page also says "multi-Region or cross-Region features are not supported for any services" in this experience, but also that Bedrock APIs that do not create resources can be used in other enabled regions. Whether a Free-Plan account can actually call Claude/Nova inference profiles is therefore uncertain. Forum threads show new/free accounts hitting "access to Bedrock models is not allowed for this account" or zero quotas. [SEARCH-ONLY, unofficial] https://repost.aws/questions/QUds-ksyBsTkqiLcBEq-NQJQ/error-002-access-to-bedrock-models-is-not-allowed-for-this-account  
   The hunters' "ap-south-1" assumption is [UNSUPPORTED] for this account type. The "advanced" sign-up lets you pick a region, but I could not confirm which path the hackathon's link uses.
3. **Bedrock in Mumbai is cross-region only.** The Bedrock regional table shows no in-region Claude/Nova (original) in ap-south-1; Claude Haiku is via global cross-region inference, Nova Lite/Pro via geo cross-region (AWS also documents Nova 2 Lite in-region in Mumbai). [CONFIRMED, partly truncated] https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html and https://aws.amazon.com/blogs/machine-learning/access-anthropic-claude-models-in-india-on-amazon-bedrock-with-global-cross-region-inference
4. **Language facts (confirmed from AWS docs):**
   - Textract: Hindi is supported for DetectDocumentText, Tables, Layout and Signatures (printed). Queries, AnalyzeExpense and AnalyzeID are English only. No other Indian language. [CONFIRMED] https://docs.aws.amazon.com/textract/latest/dg/supported-languages.html  
     Hunter 3 ("could not confirm Devanagari") and Hunter 4 ("treat as English only") understated this. Hunter 2 was right.
   - Polly: Hindi (hi-IN) voices are Aditi (standard), Kajal (neural + generative), Arjun and Kiara (generative, bilingual en-IN/hi-IN). No Tamil, Telugu, Marathi, Bengali voice. Generative voices are available in Sydney. [CONFIRMED] https://docs.aws.amazon.com/polly/latest/dg/available-voices.html and https://docs.aws.amazon.com/polly/latest/dg/generative-voices.html
   - Translate: Hindi, Bengali, Gujarati, Kannada, Malayalam, Marathi, Punjabi, Tamil, Telugu, Urdu are supported. **Odia and Assamese are not in the list.** [CONFIRMED] https://docs.aws.amazon.com/translate/latest/dg/what-is-languages.html  
     Hunter 3's demo line "speak in Hindi/Odia/Tamil" can take Odia voice input via Transcribe, but cannot give machine-translated Odia output.
   - Transcribe language list (hi-IN etc.) was confirmed by hunters 2 and 3 [HUNTER-ONLY]; I could not confirm which of those languages are served in Sydney.

Design rule I am imposing on the winner: **the deterministic core and all Hindi/English text must work with zero Textract/Transcribe/Translate/Bedrock calls.** Hand-write Hindi strings (a legal-accuracy plus, since machine translation of legal text is a liability), speak them with Polly, treat Bedrock/Textract/Transcribe as optional enhancements with a visible fallback.

---

## 1. Scores for all 16 ideas

Gate column: PASS = a 4-student team can plausibly finish and demo end-to-end in 2 days on Free-Plan services; COND = passes only if a named fragile piece is cut or de-risked; FAIL = I would not attempt it in 2 days.

| Rank | Idea (hunter) | Impact /30 | Build /25 | Innov /25 | Demo /20 | Total /100 | Gate | Riskiest component |
|---|---|---|---|---|---|---|---|---|
| 1 | **Virasat Saathi** (H3) deceased-customer bank claim kit + 15-day clock | 23 | 20 | 19 | 16 | **78** | PASS | Faithfulness of rules/forms to the RBI Directions (single public source, which I verified) |
| 2 | **Scholarship Doctor** (H2) pre-submission document mismatch check + rejection decoder (merge in H3 "Kyon Ruka" name-matcher) | 25 | 16 | 17 | 15 | **73** | COND | OCR of phone photos of heterogeneous Indian certificates (Textract = Paid Plan; Hindi printed only); Aadhaar privacy |
| 3 | **1930 in 60 Seconds** (H4) golden-hour cyber-fraud first responder | 24 | 17 | 14 | 15 | **70** | PASS | Screenshot extraction across UPI apps; refund-rights content ages (RBI 2017 framework replaced for transactions from 1 Jan 2027) |
| 4 | **Driver Dhan Meter** (H1) net Rs/hour for app drivers | 19 | 16 | 18 | 15 | **68** | PASS (manual-form fallback) | Screenshot parsing; "is it just a calculator?" |
| 5 | **Bima Kavach** (H4) health-insurance rejection decoder + appeal letter | 22 | 16 | 13 | 14 | **65** | COND | Rule library correctness (IRDAI texts); incumbent exists (fairClaims by Policygaido) |
| 6 | **Kyon Ruka?** (H3) why was my PM-Kisan/ration/scholarship stopped | 24 | 12 | 15 | 12 | **63** | COND | Curated KB breadth across 3 schemes and state portal variants; Aadhaar images |
| 7 | **RailRefund Saathi** (H1) refund rights + fake-helpline shield | 19 | 17 | 13 | 14 | **63** | PASS | Refund rule currency (sources secondary and conflicting) |
| 8 | **Offer Check** (H2) fake internship/offer shield + campus registry | 15 | 19 | 13 | 15 | **62** | PASS | Cold-start registry; crowded "scam checker" category |
| 9 | **Bol-Hazri** (H2) voice-note to school-teacher records | 17 | 13 | 15 | 13 | **58** | COND | Hindi/Marathi ASR on numbers; unmeasured benefit; Transcribe = Paid Plan |
| 10 | **Hadsa Saathi** (H1) road-accident aftermath navigator | 22 | 11 | 13 | 10 | **56** | FAIL | Legal-accuracy risk that cannot be bounded in 2 days |
| 11 | **Dawa Dost** (H4) prescription/strip to Jan Aushadhi price | 17 | 13 | 10 | 16 | **56** | COND | Handwriting OCR and brand-to-salt mapping; medical-safety liability; official app exists |
| 12 | **Challan Kavach** (H1) transport-scam checker | 16 | 19 | 8 | 12 | **55** | PASS | Rotating scam domains; generic scam detector |
| 13 | **Appeal Autopilot** (H3) RTI/appeal drafter + clock | 15 | 16 | 11 | 11 | **53** | PASS | State RTI variants; cannot file for the user |
| 14 | **RTE Saathi** (H2) RTE 25% admission guide | 17 | 13 | 10 | 11 | **51** | COND | Off-season (applications Feb-Apr); state rules |
| 15 | **Fasal 72** (H4) PMFBY 72-hour first responder | 15 | 13 | 10 | 11 | **49** | COND | Official Crop Insurance app already does geotagged intimation; weakest evidence |
| 16 | **Sarkari Chitthi** (H3) notice/SMS explainer | 11 | 18 | 6 | 10 | **45** | PASS | Commodity (any LLM does this) |

Notes on how I deviated from the hunters' own rankings:
- H1 ranked Driver Dhan Meter first; I rank it 4th. The same problem was explicitly rejected by Hunter 4 ("mostly pay and policy, not information the worker lacks"), and drivers already roughly know their margins. The 5,308-driver PAIGAM/IFAT survey is real [CONFIRMED, advocacy-group source] but the tool changes no incentive, and screenshot parsing is fragile. Its freshness is real though (I found no India-specific multi-app net-per-hour calculator).
- H2 ranked Scholarship Doctor first; I keep it high on Impact but cap Build because OCR of state certificates is the riskiest thing anyone proposed and is Paid-Plan-only on AWS.
- H4 ranked Bima Kavach first; I demote it because an incumbent does nearly the same thing (see section 2) and rule-library correctness is dense IRDAI text.
- H3 ranked Virasat Saathi first; I agree, for reasons independent of the hunter (section 3).

---

## 2. Spot-check findings (with URLs)

### Top-ranked ideas

**Virasat Saathi**
- RBI Directions confirmed on the primary source: issued 26 Sep 2025 (RBI/2025-26/82); banks to implement "as expeditiously as possible but not later than 31 Mar 2026" (para 5); applies to "all commercial banks and co-operative banks" (para 6(a)); nominee case needs only claim form (Annex I-A), death certificate and nominee OVD, no succession certificate/indemnity bond regardless of amount (para 9); simplified no-nominee route up to Rs 15 lakh (Rs 5 lakh co-operative banks), banks may set a higher limit (para 7(h)); deposit claims settled within 15 calendar days of complete documents (para 31); delay compensation not less than Bank Rate + 4% p.a. (para 33); lockers Rs 5,000 per day (para 34). [CONFIRMED] https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12901&Mode=0  
  Caveats: Regional Rural Banks are not named in the text I could read; whether they count as "commercial banks" here should be checked (the hunter's own hero case involved Odisha Grameen Bank, an RRB). A secondary source (Moneylife) says "effective 1 Jan 2026", which conflicts with the 31 Mar 2026 outer date; use RBI's wording.
- Odisha skeleton story: real, but it is April 2026 (not older), the sum was about Rs 20,000, the bank says it only asked for valid papers (including a death certificate, which the Directions allow), police said he did not know the procedure and had not applied for a death certificate or legal-heir certificate, and the CM ordered an inquiry. [CONFIRMED via search] https://scroll.in/latest/1092439/odisha-adivasi-man-brings-skeletal-remains-to-rural-bank-to-prove-sisters-death-withdraw-savings , https://scroll.in/latest/1092458/odisha-cm-orders-inquiry-after-row-over-adivasi-man-brings-sisters-skeletal-remains-to-bank , https://www.onmanorama.com/news/india/2026/04/28/odisha-man-brings-sister-s-skeleton-to-withdraw-money-bank-says-only-papers-sought.html  
  [UNSUPPORTED] Hunter 3's framing that branches "improvise document demands" is not what this case shows. The honest framing is a process-knowledge gap (what papers, how to get a death certificate and legal-heir certificate). Use it that way, one neutral sentence, and do not blame the bank.
- Scale: Rs 2.2 lakh crore unclaimed financial assets, bank deposits Rs 97,545 crore [HUNTER-ONLY, Business Today]. The hunter itself notes much of it is forgotten accounts, not deceased customers. Quote it as context, not as "stranded because of claim friction".
- Incumbent check: my search for any "deceased-claim navigator / claim form generator" tool found only RBI text, news and legal blogs. [SEARCH-ONLY, absence of evidence] https://www.moneylife.in/article/banks-may-face-penalties-for-delays-in-settling-claims-of-deceased-customers-from-january-2026/77917.html  
  So the novelty claim holds as far as I can tell, partly because the rules are only about 2 months into the mandatory window.

**Scholarship Doctor / Kyon Ruka**
- 89 lakh drop in SC/ST/OBC scholarship beneficiaries (2020-21 to 2024-25): confirmed, Careers360, 25 Aug 2025. But the article **does not mention rejections**; it attributes the fall to experts' views on mandatory Aadhaar from 2019-20, tech glitches, delays and weak scrutiny. [CONFIRMED] https://news.careers360.com/89-lakh-drop-sc-st-obc-scholarship-students-aadhaar-card-link-pre-post-matric-pms-yasasvi-shreshta-nsp-ssp-portal-delays-nep  
  [UNSUPPORTED] Hunter 2's "a large share of failures are paperwork failures" has no national number behind it. Aadhaar-linked mismatch is the cited cause, which is on-theme for the tool, but the proportion is unknown.
- SC Post-Matric 36.07 lakh vs 76.55 lakh target (2025-26): confirmed, but the target was raised, and the article's only stated cause is late disbursement timing, not student errors. [CONFIRMED] https://theprint.in/india/education/sc-scholarship-scheme-achieved-just-half-its-target-this-year-fellowship-cap-unchanged-since-2005/2875998 Do not use it as evidence for this tool.
- Aadhaar validation failures list name/spelling/DOB mismatch as reasons (Lok Sabha reply 28 Jul 2025; Maharashtra 2.08 lakh failed). [CONFIRMED via search] https://eparlib.sansad.in/bitstream/123456789/2997908/1/AU1333_dD7Vt0.pdf  and https://news.careers360.com/over-2-lakh-students-in-maharashtra-fail-aadhaar-card-validation-no-denial-of-samagra-shiksha-pm-poshan-schemes-scholarships-govt . That is the best official support for the name-mismatch angle (school students, UDISE+, not NSP rejections).
- Incumbent check: no official or third-party AI pre-submission cross-document checker found; only blog checklists. [SEARCH-ONLY]
- Local numbers (UP OBC 4,798 forms rejected, Prayagraj, 5 Nov 2026) [HUNTER-ONLY].

**1930 in 60 Seconds**
- Complaint scale (24 lakh complaints, Rs 22,495 crore, Rs 8,189 crore saved in 2025) [HUNTER-ONLY, Free Press Journal]. Golden-hour advice is real but the window quoted varies from 30 minutes to 4 hours across sources, and some guides overclaim that a 1930 call "freezes" money. [SEARCH-ONLY] https://moneylife.in/article/fraud-alert-use-golden-hour-to-report-scam-and-increase-your-chances-to-get-money-back/74091.html  
  The 70-80% success figure is self-reported by officials; do not put it in the brief.
- I found no consumer "1930 helper" app that prepares the call script and complaint text. [SEARCH-ONLY]. Plenty of guides exist.
- RBI zero-liability text applies to unauthorised transactions; most UPI scams are victim-authorised. Hunter flagged this correctly. A 2026 RBI amendment replaces the 2017 framework for transactions from 1 Jan 2027 [UNVERIFIED by me].

**Driver Dhan Meter**
- PAIGAM/IFAT survey (5,308 cab drivers; 43% earn under Rs 500/day after fuel and food; 72% say earnings do not cover monthly expenses; one in three cite 31-40% commission; released 11 Mar 2024): [CONFIRMED] https://www.thequint.com/news/india/gig-workers-cab-drivers-delivery-persons-working-conditions-survey-aggregators-apps . Advocacy survey, self-reported.
- Incumbent check: no India-specific multi-app net-per-hour calculator found; only US calculators and old Uber claims. [SEARCH-ONLY] Absence of evidence; check the Play Store before saying "first".

**Bima Kavach**
- LocalCircles percentages (25% full, 6% after back-and-forth, 33% partial with "invalid reasons", 36% rejected with "invalid reasons") confirmed, nationwide online poll of policyholders who claimed in the last three years; the article does not explicitly tie the 30,366 sample to this breakdown. [CONFIRMED] https://www.businesstoday.in/amp/personal-finance/insurance/story/insurance-claims-over-50-health-cover-claims-faced-rejection-or-partial-approval-says-survey-459394-2025-01-02
- [REFUTED] Hunter 4: "I did not find an AI tool that reads a user's rejection letter." **fairClaims by Policygaido** is an India-focused product whose listing says it analyses a rejection or short settlement, finds what is recoverable and generates ready-to-send grievance letters (vendor claims, unverified). [SEARCH-ONLY] https://www.producthunt.com/posts/1128685 This drops Innovation and makes the "fresh" claim hard to defend in Q&A.

**Other claims checked**
- RailRefund: "more than 3 h late from boarding station, no one travels, file TDR before train actually departs" is repeated across secondary sources and traces to the 2015 refund rules clause, but I found no current primary IRCTC/Railway Board text, and Republic reports April 2026 changes to general cancellation slabs (unconfirmed officially). [SEARCH-ONLY] https://righttoinformation.wiki/train-ticket-refund-irctc-tdr-india , https://www.republicworld.com/india/general-news/missed-your-train-when-irctc-gives-full-refund-and-when-it-doesnt-new-cancellation-rules-2026-explained . The hunter's own warning stands.
- Dawa Dost: [PARTLY REFUTED] the hunter guessed gaps in the official Janaushadhi Sugam app. It exists, is free on Android/iOS, compares generic vs branded MRP with rupee and percent savings, searches by name/category and shows kendra stock; it has no prescription photo or voice. It has about 3.25 lakh users and a very thin iOS rating. [SEARCH-ONLY] https://www.goodreturns.in/classroom/what-is-janaushadhi-sugam-app-how-to-use-it-to-find-affordable-medicines-and-big-discounts-1483007.html , https://apps.apple.com/us/app/id1476574620  
  The differentiation is real but narrow and medical-safety liability is high.

---

## 3. Why Virasat Saathi wins, and how it looks to judges among hundreds of entries

What most entries will be: scholarship finders, scam detectors (very common), RTI/chatbot wrappers, "ChatGPT for farmers", crop-price apps. A scam checker or generic "explain this document" LLM wrapper will be the modal submission. Judges from AWS will also be tired of "Bedrock chatbot over PDFs".

Virasat Saathi differs on all four criteria:
- **Bharat Impact (30):** Everyone has a relative who has died; the people who bear the cost are widows, elderly parents, Jan Dhan/RRB account families. The harm is concrete (money stuck, repeated branch visits). Caveats I will keep: evidence of systemic harassment is anecdotal; direct users are often older, so the realistic channel is a family member, CSC operator or NGO.
- **Innovation (25):** It turns a brand-new regulation (in force by 31 Mar 2026) into a user-side enforcement tool: a rights card, the right documents, a clock that runs against the bank, and an auto-drafted delay/interest letter citing the paragraph. No incumbent found. The "LLM does not decide legal rights, a rules engine on a single public source does" design is easy to defend to judges.
- **Working AWS Build (25):** The core needs only Free-Plan services: Amplify or S3+CloudFront, API Gateway, Lambda, DynamoDB (with TTL for privacy), EventBridge Scheduler (one-time schedules for day-15/16), SES, Polly Hindi. That is the cleanest answer to the Free Tier gate in the whole pool. Bedrock/Transcribe are optional garnish.
- **Demo (20):** One crisp story, a visible artefact (the PDF kit), a ticking 15-day clock with a hidden "advance 16 days" button that flips the screen to a delay letter claiming Bank Rate + 4% interest, and a Hindi voice readout. Emotionally strong, no live-OCR failure risk.

Weaknesses a sharp judge will find: (1) a PDF does not compel a branch manager; (2) users are older/assisted; (3) heavy topic; (4) applies to banks only (insurance/EPF/MF out of scope). Answer: position as "knowing the rule is the product; we remove the information asymmetry and give the family a dated paper trail"; explicitly list insurance/EPF/MF as link-outs.

### Merge analysis

A shared "rights engine" is real: Virasat Saathi, Kyon Ruka, Scholarship Doctor, Bima Kavach, 1930 in 60 Seconds, RailRefund, Appeal Autopilot, Hadsa Saathi are all the same pattern: intake, deterministic rules JSON, kit (letter/PDF), deadline clock, Hindi voice. I recommend:

1. **Build the engine config-driven** (rules JSON + letter templates + clock), but **ship one playbook** (Virasat Saathi). Do not present a "platform". Depth in one story beats breadth for a 3-minute demo and a 2-minute Q&A.
2. **Optional stretch (only if the Virasat playbook is complete and tested by end of day 1):** a second playbook screen, "Stuck scholarship", shown for 20 seconds in the demo to prove the engine is generic. Cost is small because it is just another JSON file. Skip if behind.
3. **Merge that does make sense: Scholarship Doctor + Kyon Ruka.** Same user, same cause (name/DOB/bank seeding mismatches), and Kyon Ruka's transliteration-aware name matcher is the engineering heart of Scholarship Doctor. If the team chooses the #2 pick, this is the merged product, scoped to "name check + stuck decoder" without the OCR critical path (type the names or paste the status text; OCR is optional).
4. **Do not merge** the scam ideas (1930, Challan Kavach, Offer Check, Sarkari Chitthi) into anything; they dilute focus and add the crowded-category penalty. Challan Kavach is best used as a single "support safety" panel inside RailRefund, or not at all.

---

## 4. Final recommendation

### Top 3

1. **#1 Virasat Saathi** (score 78). Build this.
2. **#2 Scholarship Doctor merged with Kyon Ruka's name-matcher and "why was my payment stopped" decoder** (score 73, conditional). Fallback if the team strongly prefers a student-facing story or has a member who can verify scholarship rules; must cut OCR from the critical path.
3. **#3 1930 in 60 Seconds** (score 70). Fallback if the team wants a "live clock, panic-moment" demo; mitigate that the scam space is crowded by staying strictly post-incident.

Honourable mention: Driver Dhan Meter (68) is the freshest angle but has the weakest evidence that the tool changes behaviour.

### Why #1 beats the others
- It is the only top idea whose entire legal logic comes from one primary document I verified paragraph by paragraph, so correctness risk is bounded and checkable in an afternoon (Scholarship Doctor depends on dozens of state-specific rules I could not verify; Bima Kavach on dense IRDAI text; 1930 on content that ages).
- It is the only top idea whose core is fully inside Free-Plan AWS services, so the Textract/Transcribe/Translate/Bedrock-access risk does not touch the critical path.
- It has no found incumbent (Bima Kavach and Dawa Dost do; Scholarship Doctor's category is common).
- Its demo does not depend on a live OCR of a messy photo.

### Exact MVP scope (about 2 days)

**In**
1. Wizard (6 questions, English + Hindi toggle, hand-written Hindi strings): relationship to deceased; account type (savings/FD/other); bank type (commercial / co-operative); nominee registered yes/no; approximate balance bucket (up to Rs 15 lakh / Rs 5 lakh for co-op / above); will or dispute among heirs yes/no; locker yes/no.
2. Rules engine (Lambda, plain code, rules in a versioned JSON citing RBI paragraph numbers): outputs (a) documents the bank may ask for, (b) documents it may not insist on (succession certificate, probate, indemnity bond where a nominee exists), (c) which route applies, (d) the 15-day clock, (e) interest rule text (Bank Rate + 4% p.a.; locker Rs 5,000/day), (f) "when this tool cannot help" (above-threshold, will, disputed claim: see a lawyer / DLSA).
3. Claim kit as a downloadable PDF (reportlab): cover letter citing paragraphs, document checklist, a data sheet pre-filled with the family's details, and a pointer to the bank's own claim form. Replicating the exact Annex I-A/I-B/I-C/I-D/I-E layouts only if someone has time to transcribe them from the RBI PDF; otherwise link to the bank's forms.
4. Deadline clock: user taps "documents submitted on <date>"; EventBridge Scheduler one-time schedule at day 15 and 16; SES email to a verified address (SES sandbox: verify demo recipients in advance). A visible "advance clock" demo switch that generates the delay/interest letter and next-step escalation (bank grievance officer, then RBI complaint route; confirm the current escalation name before demo).
5. Polly Hindi voice readout of the "what the bank can ask for" card (Kajal neural or a generative voice; test the chosen voice in Sydney on day 1).
6. Privacy: no Aadhaar/ID numbers collected; DynamoDB TTL 30 days; one-line consent and "not legal advice" banner; "rules last verified on <date>" in the UI.
7. Live URL on Amplify or S3+CloudFront, public repo, 3-minute video.

**Out (explicitly)**: OCR of death certificates/passbooks; Textract; Transcribe/voice-in (stretch only); Translate and any languages beyond English + Hindi; SMS (DLT); insurance, EPF, mutual funds, shares (link-outs to UDGAM, Bima Bharosa, EPFO, MF Central, IEPF only); legal-heir-certificate application workflows; stamp-paper values (say "the bank will tell you"); filing anything with the bank or RBI; user accounts/login; Bedrock on the critical path.

### Minimal AWS architecture
- Hosting: AWS Amplify Hosting (or S3 + CloudFront).
- API: API Gateway (HTTP API) + one Lambda (Python) for rules + PDF generation; PDF stored in S3 with presigned download and lifecycle delete.
- State: DynamoDB (case id, answers, submitted date, TTL).
- Clock: EventBridge Scheduler one-time schedule per case, target Lambda that emails via SES.
- Voice: Polly (hi-IN) called from Lambda; cache the generated MP3 in S3.
- Optional garnish (only after the core works): Bedrock to rephrase the explanation, behind a flag, with a pure-rules fallback. If it is not provisioned, do not mention it.
- Observability: CloudWatch Logs, AWS Budgets alert.

### Single biggest risk and mitigation
**Risk:** a wrong legal statement (a mis-cited paragraph, a wrong threshold, a wrong route for co-operative or rural banks) shown in front of AWS/IIT judges, and the tool then losing credibility on Impact and Innovation. Secondary: judges asking "does this actually change what the bank does?"
**Mitigation:** (1) every output line carries the RBI paragraph number and a link to the RBI PDF; (2) one team member reads paras 5-10 and 31-34 and Annexes I-A to I-E end to end on day 1 and signs off the JSON; ideally a law-student or CA friend does a 20-minute review; (3) never promise outcomes; "what the bank may ask" and "what to do if late"; (4) answer the "so what" with: the Directions make the clock and the interest enforceable by the customer, and a dated letter is the evidence trail for the grievance officer and the RBI complaint route; (5) pre-empt the older-user objection by presenting it as assisted-use for CSC operators, NGOs and grandchildren.

### Still to decide or verify before building (first 2 hours)
1. Open the AWS console and check (a) the project region (settings.aws.com) and (b) whether Polly Hindi works there. If you cannot get Polly Hindi, ship text only and say so. Do not assume Mumbai.
2. Decide whether to upgrade to a Paid Plan at all. For Virasat Saathi the answer should be no. Set an AWS Budgets alert regardless.
3. Run one Bedrock test call (Nova or Claude Haiku via an inference profile). If it errors, drop Bedrock from the plan; nothing in the MVP depends on it.
4. Read the full RBI Directions and Annexures; confirm whether RRBs and small finance banks are covered, whether the interest benchmark is stated exactly as "Bank Rate", and look up the current Bank Rate before showing any worked interest example (or show the formula only).
5. Confirm the current RBI/Banking Ombudsman escalation route and portal name for the day-16 letter.
6. Talk to one person who has settled a deceased relative's account, or a CSC operator, and put one real line in the brief. Hunters flagged that all harassment evidence is anecdotal; a real quote is worth more than a statistic.
7. Fix the demo recipients for SES sandbox (verified emails) before recording the video.
8. Align the hero story: use the Odisha case as "a man did not know what papers the bank needed and carried his sister's remains", not as "the bank harassed him".

---

## 5. Kill-reasons for the rejected ideas

- **Hadsa Saathi:** legal accuracy cannot be bounded in 2 days (Sarla Verma multiplier, Pranay Sethi future prospects were recalled from memory by the hunter; hit-and-run fund rules, cashless scheme limits only partly verified). A wrong compensation estimate shown to AWS judges is worse than no estimator; emotionally heavy demo; no usage-based impact.
- **Sarkari Chitthi:** commodity; any LLM explains a notice; no verified scale; overlaps scam checkers.
- **Fasal 72:** the official Crop Insurance app already gives geotagged, time-stamped intimation; the late-intimation-to-rejection link is quoted by insurers but never quantified; users hard to reach; cannot submit for the farmer.
- **RTE Saathi:** applications run roughly Feb-Apr, so the live demo on 17 Dec is off-season; state rules change yearly; mostly rule lookup (lowest innovation of H2).
- **Appeal Autopilot:** RTI drafters already exist; the official RTI rejection rate is only 3.26% (the hunter's own source), so the problem is delay and next-step knowledge, which is weaker; cannot file for the user, so the loop breaks.
- **Challan Kavach:** generic scam detector; rotating domains age the blocklist; lowest innovation of H1. Use as a side panel at most.
- **Dawa Dost:** the official Janaushadhi Sugam app already does generic vs brand MRP comparison; handwriting OCR will fail on stage; medicine-switch safety liability; hunter's own words: "least defensible on innovation".
- **Bol-Hazri:** the portal re-keying the teacher actually hates is not removed (no portal integration allowed), evidence is anecdotal and from teachers who asked for pseudonyms, Hindi/Marathi ASR on spoken numbers is unproven, and Transcribe is Paid-Plan-only on the new account type.
- **Offer Check:** safe and easy but crowded category, cold-start registry, English-literate smartphone audience (least "Bharat"); no scale data.
- **RailRefund Saathi:** good scope but the refund rule text is not confirmed against a primary source; Innovation capped (ConfirmTkt-type apps could add it in a week); a given user hits it a few times a year.
- **Kyon Ruka (standalone):** strong problem (PM-Kisan 48 lakh pending e-KYC per The Wire; Maharashtra 2.08 lakh Aadhaar validation failures) but the knowledge base needs 3 schemes of correct, current guidance and handles Aadhaar images; fold the name matcher into Scholarship Doctor instead.
- **Bima Kavach:** incumbent exists (fairClaims by Policygaido); heavy regulatory text; real letters hard to get; some rejections are valid so the demo is less triumphant.
- **Driver Dhan Meter:** not killed, only ranked 4th: the information problem is weaker than the pay problem, screenshot formats change, and judges will ask if real drivers used it.
- **Scholarship Doctor (as originally scoped):** OCR of phone photos of Aadhaar/income/caste certificates is the riskiest piece in the pool and Textract is Paid-Plan-only; Aadhaar handling invites privacy questions; state rule variation (income certificate validity) is unverified.

---

## 6. Source list (opened or searched by me)
- https://docs.aws.amazon.com/accounts/latest/reference/supported-services-sign-up-new.md
- https://docs.aws.amazon.com/accounts/latest/reference/project-regions.md
- https://aws.amazon.com/free/faqs/
- https://builder.aws.com/content/2zmBcwokU8Y0C1zacGmXsRDpXP6/aws-free-tier-unlock-dollar200-in-free-credits-for-new-users
- https://docs.aws.amazon.com/textract/latest/dg/supported-languages.html
- https://docs.aws.amazon.com/polly/latest/dg/available-voices.html
- https://docs.aws.amazon.com/polly/latest/dg/generative-voices.html
- https://docs.aws.amazon.com/translate/latest/dg/what-is-languages.html
- https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html
- https://aws.amazon.com/blogs/machine-learning/access-anthropic-claude-models-in-india-on-amazon-bedrock-with-global-cross-region-inference
- https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12901&Mode=0
- https://scroll.in/latest/1092439/odisha-adivasi-man-brings-skeletal-remains-to-rural-bank-to-prove-sisters-death-withdraw-savings
- https://scroll.in/latest/1092458/odisha-cm-orders-inquiry-after-row-over-adivasi-man-brings-sisters-skeletal-remains-to-bank
- https://news.careers360.com/89-lakh-drop-sc-st-obc-scholarship-students-aadhaar-card-link-pre-post-matric-pms-yasasvi-shreshta-nsp-ssp-portal-delays-nep
- https://theprint.in/india/education/sc-scholarship-scheme-achieved-just-half-its-target-this-year-fellowship-cap-unchanged-since-2005/2875998
- https://eparlib.sansad.in/bitstream/123456789/2997908/1/AU1333_dD7Vt0.pdf
- https://www.thequint.com/news/india/gig-workers-cab-drivers-delivery-persons-working-conditions-survey-aggregators-apps
- https://www.businesstoday.in/amp/personal-finance/insurance/story/insurance-claims-over-50-health-cover-claims-faced-rejection-or-partial-approval-says-survey-459394-2025-01-02
- https://www.producthunt.com/posts/1128685 (fairClaims by Policygaido)
- https://www.goodreturns.in/classroom/what-is-janaushadhi-sugam-app-how-to-use-it-to-find-affordable-medicines-and-big-discounts-1483007.html
- https://righttoinformation.wiki/train-ticket-refund-irctc-tdr-india
- https://www.republicworld.com/india/general-news/missed-your-train-when-irctc-gives-full-refund-and-when-it-doesnt-new-cancellation-rules-2026-explained
- https://moneylife.in/article/fraud-alert-use-golden-hour-to-report-scam-and-increase-your-chances-to-get-money-back/74091.html
