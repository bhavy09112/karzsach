# Round 3, Hunter 5: Study the winners, avoid the saturated, find the contrarian angle

Date: 29 Nov 2026. Evidence tags: OPENED(url) = I read the page in this session; SEARCH-ONLY = seen only in a search result snippet; UNVERIFIED = could not confirm. Sites that returned 403 or a certificate error (YourStory, DOAJ, IIIT-Delhi PDF) are tagged SEARCH-ONLY.

## Honest headline
I did NOT find a 95-grade idea. The best honest outcome is about 80-83/100, and it comes from sharpening the existing front-runner (Haq Ghadi / Virasat Saathi), not from a new idea. The one genuinely new idea I can defend (Clinic Bridge) is about 74. Reasons:
1. Every mass-pain domain I probed in this round already has an official or funded incumbent (Sachet, Sanchar Saathi, Bhashini's own app, DPDP-notice vendors, personal-inflation calculators, Poshan Tracker). Results are in the Killed list below.
2. Of the DPI APIs, only Bhashini is usable by a student team in 1.5 days. That limits "DPI wow" to voice and language, and Bhashini is itself an incumbent for plain translation.
3. A 95 needs Bharat Impact >= 28, which needs real-user evidence a 1.5-day build cannot generate honestly. Harsh scoring caps Impact near 24-25.

---

## (a) What wins and what is saturated

### What winners look like (small sample; the patterns are my inference, the facts are cited)
- **AWS "AI for Bharat" student-track winner (the closest comparable event):** IIIT-Delhi team Rayquaza EX won first place with BimaSathi, a "WhatsApp-first insurance claim assistant with voice-control and multilingual features", framed on "UPI's effect on digital payments". About 96,000 developers, Top 36 finalists. OPENED(https://skilloutlook.com/education/iiit-delhi-team-wins-ai-for-bharat-hackathon-by-aws-in-the-student-track). Other winners named by search: SocraticDev (learning track), Content Room (media track). SEARCH-ONLY (YourStory returned 403; the IIIT-Delhi PDF failed on a certificate error). The article does not name AWS services or the judging criteria.
  - Pattern 1: one named end-to-end flow for a low-literacy user, in voice, in many languages, delivered where the user already is (WhatsApp), with a DPI analogy ("UPI for claims").
- **Google Cloud Gen AI Exchange 2025 (India, about 270,000 developers):** winners were described as "domain-specific, production-ready tooling" with "auditability" and explainability, a shift "away from prototype-style demos". OPENED(https://www.outlookbusiness.com/deeptech/artificial-intelligence/google-cloud-gen-ai-hackathon-2025-winners-use-cases-and-what-270000-developers-built).
  - Pattern 2: auditable and explainable beats "a chatbot says so". Cited, deterministic outputs fit this.
- **Smart India Hackathon 2025 software finale:** a winner was Vision Craft (KJ Somaiya) on SIH25159 "Real-Time AI/ML-Based Phishing Detection", Rs 1.5 lakh. 8 lakh+ registrations, 271 problem statements. OPENED(https://kjsce.somaiya.edu/en/view-announcement/1043). I searched for any SIH 2025 winner built on Bhashini, ONDC, DigiLocker or Account Aggregator and found none (SEARCH-ONLY, absence of evidence).
  - Pattern 3: SIH problems are set by a sponsor with a named pain. Campus to Cloud has no sponsor problem, so the pain must be proven by the team (field numbers).
- **Builder Center write-ups from AWS hackathons (Bharat Builds):** a solo builder shipped "30-40% of the original vision" in 3 days, hit Gemini 429 rate limits, and listed "build deterministic fallbacks" and "plan for smaller scope" as the lessons. OPENED(https://builder.aws.com/content/3JHV9yE9VLcJ3n4qSE9FqsFcK3Z/my-journey-at-aws-bharat-build-hackathon).
  - Pattern 4: finishing and polishing a narrow scope beats breadth. LLM calls on the critical path are the usual failure.
- Prize and judging context of the AWS Bharat Builds tour (Rs 1 crore headline, fast-track Amazon interviews; judging criteria not listed on the page): OPENED(https://www.wemakedevs.org/aws).

### What is saturated (avoid; each has cited examples)
| Saturated pattern | Examples found |
|---|---|
| Artisan market-linkage / AI catalogue | KalaSetu (Bharat Builds) OPENED(https://builder.aws.com/content/3JbQe4r0t9p33rZ2PPPwTwl4ZTk/artition-ai); ArtisanGully (a Google Gen AI winner) OPENED(outlookbusiness link above) |
| "I am in crisis, find me aid" multilingual agent | GreenPhoenix (Bharat Builds) OPENED(builder.aws.com link above) |
| Mental-wellness chat, phishing and scam detectors | YouthMind (Gen AI winner), SIH25159 winner (above) |
| Multilingual voice or WhatsApp claims and scheme assistants | BimaSathi won this genre; copying it head-on invites comparison |
| DPDP consent notice in 22 languages | easydp, iqworks, oneconsent, certinal all offer it SEARCH-ONLY(search "DPDP consent notice 22 languages") |
| Personal inflation calculators | indiamacroindicators.co.in, freefincal SEARCH-ONLY |
| Generic translators | Bhashini's own app has a "Converse" two-way mode; reviews complain about weak speech recognition. SEARCH-ONLY (App Store listings) |
| Disaster alerts | NDMA Sachet: 12 languages, read-aloud, SMS, app, RSS. OPENED(https://sachet.ndma.gov.in) |
| Medicine strip scanners, food-label scanners, mandi prices, heat/AQI | per r3_hunter_3_mass_pain.md (not re-verified by me) |

### Killed by me this round (evidence-backed, do not revisit)
- **Anganwadi voice register:** the real pain is OTP waits, face-recognition, duplicate apps and 16 registers, not language. Voice does not fix those. OPENED(https://theprint.in/ground-reports/tamil-nadus-anganwadi-workers-are-drowning-in-data-duties-apps-otps-digital-surveillance/2630552/). Note: that article is dated 19 May 2025, not 2026 as the search snippet implied. ASHA voice tools already exist (ASHABot, Sakhi). SEARCH-ONLY.
- **Disaster-alert translation in local languages:** Sachet already does it (above).
- **Lost-phone "first hour" checklist:** Sanchar Saathi/CEIR is a strong official incumbent (over 14 lakh handsets recovered cumulative per an Oct 2026 AIR item; app has 50 lakh+ downloads). SEARCH-ONLY. Gap too thin.
- **DPDP 22-language notices, personal inflation:** saturated (above).

### DPI availability for a student team in 1.5 days
| DPI | Access | Verdict |
|---|---|---|
| **Bhashini** (ASR, NMT, TTS, pipelines) | Self-serve: register at bhashini.gov.in/ulca, verify email, My Profile, Generate key (up to 5), note the User ID; then Pipeline Config and Compute calls. No approval step documented. OPENED(https://bhashini.gitbook.io/bhashini-apis/pre-requisites-and-onboarding) and OPENED(https://bhashini.gitbook.io/bhashini-apis). Terms: "Usage of these APIs shall be for the purposes of PoC only"; production needs the paid version. Rate limits not documented. Govt deck says voice covers 13 languages, text 22 (SEARCH-ONLY, Dec 2024). | GO, as an optional layer with cached fallback |
| Account Aggregator (Setu sandbox) | Register on the Bridge, create an FIU and an AA data product, get client id and secret, mock data for all 23 FI types. Production needs onboarding and KYC. OPENED(https://docs.setu.co/data/account-aggregator/quickstart) | Technically open, but mock data only. Cannot be honest "real users". Do not build. |
| API Setu / DigiLocker | Docs say the sandbox needs no sign-up (OPENED(https://docs.apisetu.gov.in/document-central/explore-apisetu/Sandbox.html)), but the partner SOP needs organisation PAN, GST and incorporation papers plus provider approval (SEARCH-ONLY, cdn.apisetu.gov.in SOP PDF). | Drop |
| ABDM sandbox | Forum posts: approval from 1-2 working days to weeks with no reply; M1 role access needs a separate request. SEARCH-ONLY (devforum.abdm.gov.in) | Drop |
| ONDC | Needs registry subscribe plus end-to-end testing against reference apps; no timeline found. SEARCH-ONLY | Drop |
| UPI | No public API for apps outside the ecosystem (UNVERIFIED but consistent with all sources). | Nothing to use |
| data.gov.in | Key comes from the account dashboard; API tab is missing on some resources. SEARCH-ONLY | Use only if a specific resource is checked on day one |

### AWS facts (all OPENED, today)
- India contact address maps the new-account project to **ap-southeast-2 (Sydney)**; the region cannot be changed later without the advanced sign-up. OPENED(https://docs.aws.amazon.com/accounts/latest/reference/project-regions.md). That page also says AWS WAF and CloudWatch Logs are available in us-east-1, and CloudFront cannot use WAF in the new experience. Test CloudWatch Logs early.
- Free Tier includes API Gateway, Bedrock, Bedrock AgentCore, CloudFront, Cognito, DynamoDB, EventBridge, Lex, Location Service, Polly, Rekognition, SES (no deliverability dashboard), SNS, SQS, S3, Step Functions, Athena, Glue, Amplify, Lambda. **Transcribe, Translate, Textract, End User Messaging SMS need the Paid Plan**; Amazon Connect is not supported. OPENED(https://docs.aws.amazon.com/accounts/latest/reference/supported-services-sign-up-new.md).
- **Polly supports only Hindi (hi-IN) and Indian English (en-IN) among Indian languages.** No Marathi, Bengali, Tamil, Telugu, Odia, Gujarati, Kannada, Malayalam or Punjabi. OPENED(https://docs.aws.amazon.com/polly/latest/dg/supported-languages.html). This is the strongest honest reason to pair AWS with Bhashini: Bhashini TTS fills the Indic voices Polly lacks.

### Implications for the front-runner (Haq Ghadi)
The earlier judge's pick already matches Patterns 2 and 4 (cited, deterministic, narrow). It lacks Pattern 1 (voice-first, in-channel, in many languages) and Pattern 3 (proven pain). Idea 1 below closes exactly those two gaps.

---

## (b) Ideas, ranked

### IDEA 1 (rank 1): "Virasat Saathi, Awaaz edition" - the front-runner with the AWS winner's pattern grafted on
This is an upgrade of an existing pick, not a new idea. I say so plainly. Rules and para numbers below were re-read by me from the primary RBI page.

**Pitch.** A family member says (or taps) three facts in their own language. The app tells them exactly which papers the bank may ask for and may not ask for, starts the RBI 15-day clock from the bank's written acknowledgement, and on day 16 produces the dated complaint letter and the escalation date. Same URL has a "branch staff" view with the checklist and acknowledgement wording, because the Odisha root cause was a counter that did not guide. Spoken output in Hindi (Polly) and in Marathi, Odia, Bengali, Tamil, Telugu (Bhashini TTS, pre-generated).

**Verified problem and scale.**
- RBI Directions 2025 (RBI/2025-26/82, 26 Sep 2025). OPENED(https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12901&Mode=0): para 5 (implement not later than 31 Mar 2026); para 9 (nominee/survivor claims: "the bank shall not insist on production of legal documents such as Succession Certificate"); para 29 (lodge at any branch "against acknowledgment"; bank lists missing documents and confirms when complete); para 31 (deposit claims "within a period not exceeding 15 calendar days from the date of receipt of all the required documents"); para 32 (lockers, 15 days); para 33 (interest "not less than the prevailing Bank Rate + 4% per annum"); para 34 (locker/safe-custody Rs 5,000 per day). The earlier judge also read paras 6, 7(h), 10, 27, 30 (not re-opened by me).
- The Odisha (Keonjhar, Apr 2026) case, bank-side portals (IOB, PNB, Canara, SBI FAQ) and the RB-IOS 2026 escalation ladder (bank complaint, wait 30 days, then CMS within 90 days) are from final_judgement.md; I did not re-open them. Prevalence of delayed claims: no national statistic found (UNVERIFIED).

**Incumbents and the gap.** Bank-specific claim portals and forms; RBI CMS; explainer blogs (see final_judgement.md section 2.1). My search for a Hindi-voice or WhatsApp deceased-claim helper found nothing, but the search returned only RBI and news pages, so this is unresearched, not confirmed absent. Remaining gap: neutral, customer-side, cross-bank; a clock that starts only on the bank's acknowledgement; the dated letter that is the precondition for RB-IOS; and spoken guidance in Indic languages. Wording to use: never "first".

**3-minute demo, beat by beat (aim: before/after = minutes and myths, from real people).**
1. 0:00-0:20 Odisha anchor, neutral: "the papers were written down seven months earlier; nobody told him."
2. 0:20-0:55 Sunita (synthetic persona) speaks Hindi into the page: "Pitaji nahi rahe, nominee main hoon, khata gramin bank mein hai." Live Bhashini ASR fills three chips (relationship, nominee, bank type); she confirms by tap. Polly reads the card: "You need: claim form, death certificate, your ID. The bank cannot insist on a succession certificate (para 9)."
3. 0:55-1:30 Claim kit (cover letter citing paragraphs, checklist, acknowledgement request). Button "send to a relative on WhatsApp" opens a wa.me link with the checklist text (public link scheme, no Meta approval).
4. 1:30-2:05 Clock flip with the labelled demo time-travel bar: day 16, red, "interest may be owed (para 33)", dated letter, a real SES reminder email arrives.
5. 2:05-2:35 Switch the audio to Marathi/Odia (Bhashini TTS) and open the staff view: the exact acknowledgement sentence the branch should issue.
6. 2:35-3:00 Proof strip with numbers collected before recording: (i) myth quiz on 10 people before/after ("is a succession certificate needed for a nominee?"); (ii) stopwatch, 3-5 volunteers, RBI PDF vs the tool; (iii) 30 scripted cases N/N pass; (iv) voice accuracy: 20 recorded utterances by 5 speakers, percent of fields filled correctly, failures shown, not hidden.

**AWS architecture (ap-southeast-2).**
- S3 + CloudFront (static app, under 300 KB, pre-generated MP3s). Amplify is an equal option.
- API Gateway + Lambda: `compute` (pure rules engine, JSON playbook), `asr` (proxy to Bhashini with a 4-second timeout), `case` (save/load), `remind`.
- DynamoDB with TTL 30 days (privacy by design; no Aadhaar, no account numbers).
- EventBridge Scheduler (or one daily rule) invokes `remind`; SES sends mail (sandbox: verify sender and every demo recipient); .ics download as a no-dependency fallback.
- Step Functions Map state as a build-time pipeline: for each Hindi string, call Bhashini NMT to each target language, back-translate with Bhashini, store a similarity flag, generate Bhashini TTS MP3, write to S3. Justification: fan-out, retries and an audit log of which strings passed QA; this is the "AWS used well" story and it explains why Polly alone is not enough.
- Polly hi-IN for Hindi (verified voice list); Bedrock is not on the critical path.
- Fallbacks: tap flow is primary; ASR is optional; if the Bhashini call fails or times out, show "type or tap" and, in the video only, replay a cached result clearly labelled "recorded". All audio is pre-generated, so playback never depends on Bhashini at demo time.

**2-day MVP.** In: Virasat playbook only (nominee, no-nominee below threshold, locker), clock, letters, EN/HI plus audio in 4-5 languages, staff view, wa.me share, voice intake for three fields, 30 tests, field numbers. Out: Wapsi/Paisa playbooks (cut unless a gate is cleared early), OCR, login, filing on behalf of anyone, any Bank Rate hard-coding (editable "illustrative" field with link). Riskiest part: Bhashini ASR quality and reachability from Sydney; Indian gov endpoints sometimes geo-restrict, UNVERIFIED. Day-one test: call from the Lambda; if blocked, drop live ASR and keep recorded-only voice as a labelled sample. Second risk: a wrong legal statement (sign-off by one owner plus an outside reviewer).

**Why innovative (honestly).** Not the rules-calculator pattern (an AWS Builder post already shows deterministic MSME interest calculators; per final_judgement.md). What is fresh: acknowledgement-triggered clock tied to the RB-IOS precondition; two-sided (family and branch staff) card; the Step Functions QA pipeline that makes Indic audio auditable; Bhashini covering voices Polly cannot.

**Harsh self-score.** Impact 24-25/30 (strong primary text; harm evidence anecdotal; no outcome data). Build 22/25 (all Free-Plan services, honest fallbacks). Innovation 18-19/25. Demo 16-17/20. **Total about 80-83.** Not 95.
Kill-criteria: if the 30 test cases are not N/N by 29 Nov night, cut voice and ship the plain Haq Ghadi; if no real people can be quizzed before 17:00 on 30 Nov, state "synthetic persona, no field data" in the video and score yourself 3 points lower.

### IDEA 2 (rank 2): "Clinic Bridge" (Marham Pul) - a structured, pictogram-plus-voice interview between a migrant patient and a doctor who share no language
**Pitch.** Not a free-text translator. The patient taps a body map, duration, severity and a few yes/no pictograms, each spoken in the patient's own language; the doctor sees a clean structured summary in the doctor's language, answers with preset questions and instructions, and the patient leaves with a printable or QR "what to take and when" card in icons plus audio. The phrase bank (about 80 verified phrases) is translated and voiced in advance with Bhashini and quality-checked in a Step Functions pipeline.

**Verified problem and scale.** Weak. (a) A 2024 survey of 353 interstate migrant workers in Kochi found language barriers (64.8%) among the main obstacles to healthcare: SEARCH-ONLY (DOAJ 403; snippet only). (b) A 2018 report at Gandhi Hospital, Hyderabad: about 1,800 OP visitors a day, English signage, patients unable to describe symptoms, while the superintendent blames overcrowding. OPENED(https://www.thenewsminute.com/amp/story/telangana/hyd-health-files-how-language-barrier-affects-patients-gandhi-hospital-87024). (c) A Policy Circle essay says communication with migrant workers "impedes accurate diagnosis" but gives no numbers: OPENED(https://www.policycircle.org/opinion/kerala-story-migrant-workers-struggle-for-equitable-healthcare-access/). (d) A mobile-clinic director quoted in 2020 coverage said migrants avoid Kerala hospitals because "doctors will not speak their language": SEARCH-ONLY. I found no national count of language-discordant consultations (UNVERIFIED).

**Incumbents and the gap.** Bhashini app with Converse two-way mode (weak ASR in reviews); Google Translate; NHA and Ayush MoUs with Bhashini and a Bhashini doctor-patient prototype shown at an event, no deployment found (SEARCH-ONLY, devdiscourse/outlookindia). No Kerala clinical translator app found (SEARCH-ONLY; ATHIDHI Kerala is a labour-welfare app). Gap: a structured, offline-capable interview for non-readers with a take-home card, not word-for-word translation. This is real but narrow.

**Demo (3 min).** Odia-speaking worker with Malayalam-speaking doctor; the patient taps "stomach, 3 days, severe, vomiting"; the doctor's screen shows the summary and asks "any blood?"; the patient taps yes, with audio; doctor issues a 3-icon medicine card; print or QR. Metric: time to a complete symptom history with and without the tool, measured with 5-8 volunteer pairs (classmates role-playing is weak evidence; say so; at best 2-3 real workers on campus).

**AWS architecture.** S3 + CloudFront PWA with offline cache; Lambda + API Gateway for summary short-links; DynamoDB with 24-hour TTL; Step Functions Map plus Lambda for translate, back-translate, flag, voice; Polly for Hindi and en-IN only, Bhashini TTS for the rest; Bedrock not used. Fallbacks: everything pre-generated; the app works with no network after first load.

**2-day MVP.** In: 80 phrases, 4 languages (Hindi plus 2 reviewed by classmates plus 1 flagged "machine-translated, unreviewed"), body map, summary, printable card. Out: free-text speech (optional, behind a flag), diagnosis, any medical advice. Riskiest part: translation correctness without native-speaker review, and medical liability; the doctor must never be shown unreviewed languages as verified.

**Why innovative.** Structured clinical interview by pictogram plus verified-in-advance DPI voice, with an auditable QA pipeline; most entries do live LLM translation.

**Harsh self-score.** Impact 18-19/30 (real but thinly evidenced, narrow audience). Build 20/25. Innovation 17-18/25 (pictogram triage exists abroad; here it is new for India). Demo 17/20 (two-language, hands-on, visual). **Total about 72-74.** Kill-criteria: fewer than two languages reviewed by a fluent speaker, or no volunteer doctor or nurse to sanity-check the phrase bank by 30 Nov noon.

---

## Best pick
**Idea 1.** Do not start a new idea at this stage. Keep Haq Ghadi's Virasat hero, add (i) optional voice intake and Bhashini audio, (ii) the branch-staff card, (iii) real quiz and stopwatch numbers, and cut the other playbooks if any gate slips. Honest score 80-83. The honest answer to "can we hit 95?" is no: the ceiling is set by the lack of real-user outcome data, not by the idea.

## Sources opened this session
Bhashini docs (gitbook onboarding page and APIs page); AWS accounts docs (supported services, project regions); Polly language list; RBI Directions page Id=12901; Setu AA quickstart; API Setu sandbox page; skilloutlook (AI for Bharat winner); builder.aws.com (KalaSetu, GreenPhoenix); Outlook Business (Gen AI Exchange winners); KJSCE SIH 2025 announcement; WeMakeDevs AWS page; ThePrint Anganwadi report; TNM Gandhi Hospital; Policy Circle; sachet.ndma.gov.in. Search-only items are tagged inline.
