# Hunter 2 (round 2): Education, campus life and scholarships

Written 29 Nov 2026 (deadline 30 Nov 2026 23:59 IST). Tags: OPENED(url) = I fetched and read it this session. SEARCH-ONLY = seen only in search snippets. UNVERIFIED = could not trace.

## Honest verdict up front

Only ONE idea clears my strict bar: **Fee Wapsi** (UGC student-rights clock: fee refund, withheld original certificates, delayed scholarship, with a grievance clock). IDEA 2 (Naam Milan, scholarship name-matcher and stuck-decoder) is a conditional, weaker idea that works best as a second "playbook" inside Idea 1, not as a standalone entry. I am NOT proposing a third; I could not find another education idea with a primary-source rule base, no incumbent and a Free-Plan-safe core.

**Does it beat the judge's top pick (Virasat Saathi, 78)?** No, not clearly. Fee Wapsi is a sibling of Virasat Saathi (same pattern: one primary document, rules engine, dated clock, letter kit, Hindi voice). I score it about 71. Its advantages: the user (a student) is smartphone-literate and reachable, and it fits the campus lens. Its disadvantages: no verified scale number, and its refund schedule text is only secondary-sourced so far (see kill-criteria). A team should build either Virasat Saathi or Fee Wapsi on the shared engine, not both. If the team prefers a student-facing story, Fee Wapsi is a credible alternative.

## AWS facts used (apply the judge's findings)

- OPENED(https://docs.aws.amazon.com/accounts/latest/reference/supported-services-sign-up-new.md): the Free Tier list of the new sign-up includes API Gateway, Bedrock, CloudFront, Cognito, DynamoDB, EventBridge, Lambda, Polly, SES, SNS, S3, Amplify, CloudWatch, Budgets. Textract, Transcribe, Translate and AWS End User Messaging SMS are listed under the **Paid Plan** only. The page says multi-Region and cross-Region features are not supported.
- Not re-verified by me this session (taken from the judge file): India accounts may land in Sydney (ap-southeast-2); Polly Hindi voices Kajal/Aditi/Arjun/Kiara; Translate lacks Odia/Assamese; India SMS needs DLT.
- UNVERIFIED: whether "EventBridge Scheduler" specifically (one-time schedules) is enabled on the Free Plan; the page lists "Amazon EventBridge". Fallback is designed in below.

---

## IDEA 1: Fee Wapsi (Chhatra Haq Clock)

### (1) Pitch
You withdrew your admission and the college is sitting on your fees and your original 10th/12th certificates. Fee Wapsi works out how much refund the UGC schedule says you are due, lists which of your complaints are formal "grievances" under the UGC 2023 Regulations, writes the dated, paragraph-cited demand letter, and then runs the clock on the college (15 working days for the college committee, 15 days to appeal, 30 days for the Ombudsperson), reminding you and drafting the next escalation letter the day each deadline lapses.

### (2) Problem and verified evidence
- The legal hook is the **UGC (Redressal of Grievances of Students) Regulations, 2023**, notified 11 Apr 2023 in the Gazette. OPENED (gazette PDF at https://thc.nic.in/Central%20Governmental%20Regulations/University%20Grant%20Commission%20(Redressal%20of%20Grievances%20of%20Students)%20Regulations,%202023.pdf, read in full via text extraction). What it says, with the paragraph numbers I will cite in-app:
  - Reg 1(b): applies to all higher education institutions established under a Central or State Act, UGC-recognised institutions, deemed universities and all HEIs affiliated to a university. (So standalone AICTE-only institutions are a scope question; see weaknesses.)
  - Reg 3(1)(f)(vi): "withholding of, or refusal to return, any document in the form of certificates ... deposited by a student for the purpose of seeking admission ... with a view to induce or compel such student to pay any fee ... in respect of any course ... which such student does not intend to pursue" is a grievance.
  - Reg 3(1)(f)(vii) excess money demanded; (ix) non-payment or delay in payment of scholarships or financial aid; (x) delay in exams/results beyond the academic calendar; (xiii) "delay in, or denial of, the refund of fees due to a student who withdraws admission within the time mentioned in the prospectus, subject to guidelines, if any, issued by the Commission".
  - Reg 5(viii): the SGRC sends its report "preferably within a period of 15 working days from the date of receipt of the complaint". Reg 5(ix): appeal to the Ombudsperson "within a period of fifteen days from the date of receipt of such decision". Reg 7(i): the Ombudsperson hears appeals only after the student has availed all other remedies. Reg 7(iv): Ombudsperson to "make all efforts to resolve the grievances within a period of 30 days of receiving the appeal". Reg 8(ii): institution refers an online complaint to the SGRC within 15 days. Reg 8(ix): institution "shall comply with the recommendations of the Ombudsperson". Reg 10: UGC may withhold grants, publicly declare the institution lacks minimum grievance standards, recommend withdrawal of affiliation. Reg 4(1)(g): prospectus must state the refundable percentage and the time and manner of refund.
- The refund policy letter: UGC D.O. No. F.12-5/2024(FNT/NET)-FeeNivaran dated 27 Oct 2025, "UGC Fee Refund Policy for Academic Session 2025-26". OPENED (scanned PDF hosted by Jamia Hamdard, https://www.jamiahamdard.ac.in/uploads/files/UGC_Fee_Refund_Policy_(2025-26).pdf; I OCRed it). It says the 2024-25 policy (Circular D.O. No. F.2-71/2022 (CPP-II) dated 12 Jun 2024) "will remain in force for subsequent academic sessions until the issuance of new policy", asks HEIs to adhere to the cut-off date (31 Oct 2025) for old pending cases, and says violators "shall be liable for punitive action as notified in Clause 5 of the UGC Notification on Refund of Fees and Non-Retention of Original Certificates issued in October 2018".
- The refund percentage schedule is only SECONDARY-sourced so far: OPENED(https://news.careers360.com/ugc-asks-universities-refund-100-percent-fee-within-specified-period-warns-of-action-admission-withdrawal-regulation) reports: full refund if withdrawn by 30 Sep; up to Rs 1,000 processing fee 1-31 Oct; after that 100% if notice is 15+ days before the institution's notified last date of admission, 90% if less than 15 days before, 80% within 15 days after, 50% for more than 15 and up to 30 days after, 0% beyond 30 days. That article describes a July 2023 reiteration, not the 2024-25 letter. A second secondary guide (OPENED https://righttoinformation.wiki/practical-guides/college-refuses-return-original-certificates-withdrawal-fee-dispute) gives the same tiers but adds that caution/security deposits stay refundable and quotes a Rs 5,000 or 5% cap from the 2018 notification; the two differ on processing-fee caps. **Conflict flagged: authoritative source is the UGC policy PDF itself (attached to the 27 Oct 2025 letter), which I could not open. Day-1 task: download and transcribe it.** A search result also says the 2025-26 policy excludes MBBS/MD/MS (SEARCH-ONLY).
- Court position (OPENED, Careers360 explainer https://engineering.careers360.com/articles/ugc-fee-refund-rules-2026-student-rights-illegal-certificate-holding-legal-remedies): quotes the Telangana High Court that withholding original certificates "is IMPERMISSIBLE IN LAW" and says institutions cannot hold documents as security for unpaid fees. The same article gives no day-based deadlines. Treat as context only, not as a rule the app states.
- Observed demand signal: UGC's own e-Samadhaan portal homepage counters read Submitted 12,425, In-Process 45, Closed 3,865 (OPENED https://samadhaan.ugc.ac.in/; the counters do not reconcile and are not defined on the page, so I will not quote them as "resolution rate"). This is a lower bound of formal usage, and small relative to India's higher-ed enrolment, which can mean either low awareness or low need. I did not find a verified national count of refund or certificate disputes: UNVERIFIED. The honest evidence base is: a real, citable regulation; recurring regulator reminders (2022, 2023, 2024, Oct 2025); and consumer-forum/lawyer-advice threads (SEARCH-ONLY: lawrato.com, lawyersclubindia).

### (3) Who is affected, how many
Students who withdraw or switch after counselling or admission (engineering, MBA, private university, distance and online programmes), and students whose institution delays a scholarship or result. Number: UNVERIFIED. Do not quote a national figure. For the demo, quote the regulation and the e-Samadhaan counter as a floor, and run a 5-student quick poll or find one real case before recording (the judge's advice for Virasat applies equally).

### (4) Incumbents searched and the gap
Searched: Google (several queries on fee refund, certificate withholding, generator/app/startup), UGC portal, lawyer-advice sites. I did NOT search Play Store, Product Hunt, GitHub, Crunchbase or Tracxn directly (time); treat "no app found" as SEARCH-ONLY.
- UGC e-Samadhaan (OPENED): the official filing portal (student, faculty, institute and nodal logins). Gap: it is a complaint box, not a rights calculator. The page states no timelines and no per-student tracking, shows no languages and no app; the redressal ladder (college SGRC first, Ombudsperson next) is something students must figure out themselves (the SGRC-first requirement is from a university's page, SEARCH-ONLY, and Reg 7(i)).
- righttoinformation.wiki guide (OPENED): static article with a copy-paste demand letter, escalation ladder (SGRC/Ombudsperson, e-Samadhan, District Consumer Commission via e-Jagriti, High Court). Gap: no personalised amount, no clock, no reminders, English only, secondary citations.
- Careers360 explainers, lawrato.com / lawyersclubindia forums (SEARCH-ONLY): advice, no tool.
- National Consumer Helpline, AICTE grievance portal, CPGRAMS (named in the Careers360 explainer): generic complaint channels.
- Our gap: personalised refund amount from the student's own dates, a deadline clock against the institution using the 2023 Regulations' own timelines, auto-drafted next-step letters (reminder, SGRC complaint, Ombudsperson appeal, e-Samadhaan filing pack), Hindi voice. No tool found doing this.

### (5) MVP (2 days) and demo
**In:** wizard (course/institution type; date of withdrawal notice; institution's notified last date of admission; fee paid; what is being held: money / originals / scholarship / result); rules engine (versioned JSON citing Reg paragraph numbers and the UGC letter) returning: refund percentage and rupee amount by tier, the caution deposit note, which grievance category (Reg 3(1)(f)) applies, and a "scope check" (UGC-recognised university or affiliated college: yes/no/unsure; AICTE-only, MBBS/MD, and school education are out); demand letter PDF; clock with day counts; one-click "advance the clock" demo switch generating the next letter (SGRC complaint after the college ignores the demand; Ombudsperson appeal within 15 days of the SGRC decision; e-Samadhaan pack); email reminder via SES; Polly Hindi readout of the "your rights" card; "rules last verified on <date>" banner and a visible "not legal advice" line.
**Out:** OCR of any document; Textract/Transcribe/Translate; login; Aadhaar or ID numbers; filing on e-Samadhaan for the user; RTI drafting; consumer-court filing; AICTE-specific refund rules; SMS; any court-judgement-based statement.

Demo beat by beat (3 min):
1. (0:00-0:25) Riya, a first-year engineering student, took a seat in counselling, then got a better one; the first college wants to keep Rs 1.2 lakh and her original certificates. She does not know what is legal.
2. (0:25-1:00) Wizard in Hindi/English: dates entered. The card shows "UGC schedule: you gave notice 10 days after the last admission date: 80% = Rs 96,000. Originals cannot be withheld to compel fees (Reg 3(1)(f)(vi))" with paragraph links. Polly reads it in Hindi.
3. (1:00-1:40) Download the dated demand letter, 7-day cure period set by the team's template (our choice, say so), sent by email.
4. (1:40-2:20) Clock starts: SGRC due in 15 working days. Presenter presses "advance clock": reminder email arrives (SES), and the app generates the SGRC complaint citing Reg 5; advance again: appeal-to-Ombudsperson letter within 15 days and the e-Samadhaan pack (Reg 7, 8, 10).
5. (2:20-2:50) Before/after metric on screen (see section 10c) and the scope-limit slide ("what we cannot help with: AICTE-only, MBBS, disputes of facts").
6. (2:50-3:00) Close: "The regulation exists; students just do not know the clock."

### (6) AWS architecture (Free-Plan-safe core)
- Amplify Hosting (or S3 + CloudFront): static front end (React/plain JS), Hindi and English strings hand-written (no Translate).
- API Gateway (HTTP API) + one Lambda (Python or Node): runs the rules JSON, computes dates and amounts, returns letter text. PDF generated in the browser (jsPDF with an embedded Noto Sans Devanagari font) to avoid a Lambda layer; fallback: server-side reportlab.
- DynamoDB: case records (dates, category, stage), TTL 30 days for privacy; no ID numbers collected.
- EventBridge (Scheduler one-time schedules if enabled; otherwise a daily EventBridge rule invoking a Lambda that scans due cases): triggers the reminder Lambda.
- SES: reminder and letter email (sandbox: pre-verify demo recipients).
- Polly (hi-IN voice; test the chosen voice in whichever region the account is in on day 1); MP3 cached in S3. Fallback: browser speech synthesis or text only.
- Optional: Bedrock only to rephrase explanations behind a flag; the rules engine decides everything; if model access errors, ship without it and do not claim it.
- CloudWatch + Budgets alert.
Cost: all within Free Tier; no Paid Plan needed.

### (7) Riskiest assumption, fallback, kill-criteria
- Riskiest: the refund schedule and processing-fee/deposit rules I will encode are accurate for the 2025-26 and 2026-27 sessions and for the user's institution type. Evidence so far: schedule only from secondary sources; two secondary sources differ on fee caps; the 27 Oct 2025 letter says the 2024-25 policy remains in force (primary, OPENED).
- Fallback: show tier-based refund percentages as "per UGC policy" with the date-of-policy displayed, and let the user override the percentage; or drop the rupee calculation and ship only the rights card + grievance clock (which comes from the primary 2023 Regulations, fully read).
- Kill-criteria: (a) cannot obtain and transcribe the UGC 2024-25 policy PDF by the end of day 1 -> drop the percentage calculator, keep the clock only; (b) a lawyer/CA/law-student friend finds the 15-working-day or appeal rules mis-cited -> fix or drop that screen; (c) Polly Hindi fails -> text only; (d) if by the end of day 1 the Virasat Saathi engine is the team's choice, merge instead of building both.

### (8) Why innovative and Indian-specific
Turns a 2023 student-rights regulation, which most students and many college clerks have never read, into an enforceable timeline in the student's pocket: "the rule plus the clock plus the letter" rather than a chatbot. Uses the UGC Gazette, Indian grievance architecture (SGRC, Ombudsperson, e-Samadhaan) and Hindi voice. Deterministic and citation-led, which also answers "what if the AI is wrong" from judges.

### (9) Self-score (official criteria)
- Bharat Impact: 20/30. Real regulation, a vulnerable group (first-generation students who lose a year's fees), but no verified national count and benefit depends on whether a dated letter moves a college.
- Working AWS Build: 21/25. Entire core on Free-Plan-safe services; low risk; deductions for unverified Scheduler availability and a Devanagari PDF font.
- Innovation: 15/25. Pattern (rules + clock + letter) is not new to this hackathon pool (shared with Virasat Saathi) and static guides plus a sample letter exist; the novelty is the personalised clock tied to the 2023 Regulations.
- Demo and Storytelling: 15/20. Clear, tangible artefact, ticking clock; less emotional than a death-claim story.
- **Total about 71/100.** Roughly 7 points below the judge's score for Virasat Saathi; comparable to the judge's #2 and #3.

### (10) Venture view, narrowed to hackathon criteria
(a) Landscape: covered in (4). Our specific gap is the personalised calculator plus clock plus letter ladder; e-Samadhaan and static guides do not do it.
(b) Reach: mobile web on a cheap Android phone; static page under about 300 KB, text-first, no login, no image upload, Hindi and English; channel is the student or a friend, student unions, college "legal cell"/NSS volunteers, CSC operators, or a link inside a counselling WhatsApp group (UNVERIFIED that these groups would adopt it). Low-bandwidth because rules run in a Lambda and the PDF is built on-device.
(c) Measured impact (before/after the user): (i) time to produce a correctly cited demand letter and know the next deadline: baseline reading the Regulation, UGC letter and a forum, measured on 3 volunteer students vs the app (target: under 3 minutes; report the real numbers you measure); (ii) accuracy: the engine's refund percentage vs hand-computed answers on 15 test cases from the UGC schedule (target 15/15); (iii) steps: from "I do not know who to complain to" to a four-stage ladder with dates. Do not claim refunds recovered; you cannot measure that in two days.
(d) Why now: Regulations in force since April 2023 with a mandatory institutional online grievance portal (Reg 8(i)); UGC reminded HEIs on 27 Oct 2025 that the fee-refund policy continues and violators face punitive action; UGC set the Ombudsperson requirement (Reg 6). These are primary-source (OPENED).
(e) Copy-resistance: honest answer, low. The content is public, and any ed-tech app could add it. The moat for a hackathon is correctness, per-paragraph citations, and the clock; this is thin on Innovation, which is why I score Innovation at 15.

---

## IDEA 2 (conditional): Naam Milan (scholarship name-matcher and "why is it stuck" decoder)

This is the judge's "Scholarship Doctor merged with Kyon Ruka" with OCR removed. I propose it mainly as the second playbook of Idea 1 (the UGC Regulations treat "non-payment or delay in payment of scholarships" by the institution as a grievance, Reg 3(1)(f)(ix), OPENED). Standalone, I rate it below my bar because I could not verify the official rejection-reason list.

### (1) Pitch
Type the name as it appears on your Aadhaar, bank passbook, income/caste certificate and marksheet; Naam Milan flags the mismatch patterns that get scholarships stopped (Md/Mohammad, initials, surname order, spelling variants, DOB format), tells you which document to fix and who owns the fix (student/bank/institute/state), and, if already stuck, decodes the portal status text and drafts the escalation letter with the clock.

### (2) Evidence
- NSP homepage (OPENED https://scholarships.gov.in/): portal open for AY 2026-27 since 1 Jun 2026; PM-USP CSSS fresh application student deadline 30-11-2026; PM-USP renewals: student deadline 31-10-2026, institute verification 15-11-2026, L2 verification 30-11-2026; listed helpdesk, grievance registration form, a Grievance Redressal Officers list, scheme-wise and district-wise nodal officers; a VANI assistant in English, Hindi, Gujarati, Tamil via Bhashini; an NSP OTR app on Play Store. The homepage does not mention defect or rejection remarks.
- Round-1 evidence re-used, not re-verified by me: 89 lakh drop in SC/ST/OBC scholarship beneficiaries (Careers360; the article does not tie this to rejections); Aadhaar name/DOB mismatch as a validation failure reason (Lok Sabha reply, Maharashtra 2.08 lakh school students); UP OBC 4,798 forms rejected on 5 Nov 2026 (CareerIndia; reasons include name mismatches and un-seeded Aadhaar). Hunter-2 and judge files cite these; I mark them SEARCH-ONLY for this round.
- Not verified: an official NSP list of rejection reasons; state-specific income-certificate validity: UNVERIFIED.

### (4) Incumbents
NSP's VANI assistant (OPENED), Buddy4Study/Vidyasaarathi (find scholarships; round-1 files), blog checklists. I did not test VANI's depth; it answers questions but I found no cross-document name matching or escalation clock. Gap is narrow and partly unproven.

### (5)-(6) MVP and AWS
Typed fields only (no OCR). Lambda name-normalisation (lower-case, honorific/initial stripping, Md/Mohd/Mohammad and common Indic transliteration variants, token-order tolerance, edit distance) returning match/near-match/mismatch with a plain explanation; a hand-written knowledge table (about 10 portal error strings) mapping to cause and owner; letter template to the institute nodal officer and NSP grievance route (links verified on the homepage). Same AWS stack as Idea 1 (Amplify, API Gateway, Lambda, DynamoDB TTL, SES, Polly). No Textract needed.

### (7) Risk and kill-criteria
Riskiest: false reassurance (a "match" that the portal rejects) and an unverifiable error-string table. Kill if you cannot source at least 8 official or well-attributed rejection reasons by end of day 1; then ship only the name matcher as a stretch screen in Idea 1.

### (8) Innovation
Moderate: transliteration-aware matching is real engineering; the problem is genuinely Indian (Aadhaar-linked DBT). Not novel as a category (scholarship helpers are common).

### (9) Self-score
Impact 22/30, Build 17/25, Innovation 15/25, Demo 13/20 = about 67/100 standalone. Matches the judge's own estimate for the merged idea once OCR is removed.

### (10) Venture view, narrowed
(a) Landscape: NSP VANI, Buddy4Study, Vidyasaarathi, blog guides (above). Gap: personal mismatch check and ownership of fix.
(b) Reach: mobile web, Hindi and English; realistic users are the student, a college clerk, CSC operator or NGO volunteer. The deadline date is the hook (30 Nov for fresh PM-USP CSSS applications, OPENED); UNVERIFIED whether windows are extended.
(c) Measurement: on 20 synthetic name sets built from real mismatch patterns, report detection rate and false-alarm rate; plus time from "stuck" to a ready escalation letter.
(d) Why now: portal is mid-cycle; institute verification and L2 verification dates have just passed or fall on 30 Nov (OPENED); Aadhaar seeding failures are cited by news (SEARCH-ONLY).
(e) Copy-resistance: low; NSP or Buddy4Study could add a matcher; moat is a curated variant table.

---

## Recommendation
Build **Fee Wapsi (Idea 1)** only if the team wants a student-facing story; otherwise the judge's #1 (Virasat Saathi) remains stronger. Use Idea 2's name-matcher as a 20-second second playbook in Fee Wapsi to show the engine is generic.

## Do-first checklist (day 1)
1. Download the UGC 2024-25 Fee Refund Policy (letter F.2-71/2022 (CPP-II), 12 Jun 2024) and the Oct 2018 notification from ugc.gov.in; transcribe the tier table; have a law student check Reg 3, 5, 7, 8 citations.
2. Confirm on the AWS console: region, Polly hi-IN voice, EventBridge Scheduler availability, SES verified recipients.
3. Interview one student who withdrew and lost money; put one real line in the brief.

## Sources opened this session
- https://thc.nic.in/Central%20Governmental%20Regulations/University%20Grant%20Commission%20(Redressal%20of%20Grievances%20of%20Students)%20Regulations,%202023.pdf
- https://www.jamiahamdard.ac.in/uploads/files/UGC_Fee_Refund_Policy_(2025-26).pdf (OCR of the 27 Oct 2025 UGC letter)
- https://news.careers360.com/ugc-asks-universities-refund-100-percent-fee-within-specified-period-warns-of-action-admission-withdrawal-regulation
- https://engineering.careers360.com/articles/ugc-fee-refund-rules-2026-student-rights-illegal-certificate-holding-legal-remedies
- https://righttoinformation.wiki/practical-guides/college-refuses-return-original-certificates-withdrawal-fee-dispute
- https://samadhaan.ugc.ac.in/
- https://scholarships.gov.in/
- https://docs.aws.amazon.com/accounts/latest/reference/supported-services-sign-up-new.md
