# Round 4, Inventor 2: "Reach the next 500 million" (voice-first, low-literacy, low-bandwidth, shared-phone India)

Date: 29 Nov 2026. Evidence tags: OPENED(url) = I read the page this session; SEARCH-ONLY = search snippet only; UNVERIFIED = not confirmed. I read the brief and skimmed final_judgement.md and the r3/v2 hunter files for killed and saturated patterns (rights-clock letter tools, scam/phishing checkers, document explainers, scheme finders, mandi price, disaster alerts, translators, WhatsApp claims assistants such as the BimaSathi genre, ASHA/Anganwadi tools).

## 0. Honest headline

- Best honest score here is about 82 (Raashan Bol). Second is about 76 (Dihadi Diary). I do not see a 90+ in 1.5 days. The ceiling is set by missing real-user outcome data and by telephony being unavailable. Section 4 lists exactly what would move the score toward 90.
- Real phone calls and missed calls are dead for this deadline (facts in section 1, concept 4). The memorable modality that survives is a browser "call a person" experience: big mic button, Hindi voice in, Hindi voice out, works on a shared Android in Chrome, queues audio offline.
- The strongest narrative lever for "why should the majority care" is a scheme whose beneficiaries literally are the majority: the free-ration entitlement covers about 81 crore people.

## 1. Eight raw concepts and verdicts

1. **Raashan Bol (monthly ration check-in by voice).** Say what you got at the fair price shop; hear what the law says you were owed; phone remembers every month; shop-level anonymous tally. SURVIVED, deep-dive A.
2. **Dihadi Diary / Kaam Khata (daily-wage work diary by voice).** After each shift say site, contractor, wage paid or owed; the phone keeps the ledger, a 90-day construction-welfare meter, and a one-tap contractor confirm link. SURVIVED, deep-dive B (weaker: legal acceptance of a self-kept diary varies by state).
3. **Sahukar Meter (decode spoken informal loan rates: "paanch rupaye sainkda", "subah hazaar, shaam gyarah sau").** Gives true annual rate and PM SVANidhi alternative. DEMOTED: nice voice-parsing demo but a one-shot calculator. "Sekda byaj" and "Byaj Calculator" Hindi apps already exist (SEARCH-ONLY, App Store listings). Informal-credit evidence is moderate: NAFIS 2021-22 puts non-institutional borrowing at 23.4% of agricultural households (SEARCH-ONLY, krishijagran/PIB). Could be a 30-minute add-on rule pack inside concept 1 or 2, not a product.
4. **Real phone call or missed-call line on Amazon Connect/Lex.** DEAD. Connect is not supported on the Free Plan (OPENED https://docs.aws.amazon.com/accounts/latest/reference/supported-services-sign-up-new.md, via r3 hunter 5). The Connect phone-number requirements page has no India section (OPENED https://docs.aws.amazon.com/connect/latest/adminguide/phone-number-requirements.html; grep for India returned nothing), and a re:Post answer says Indian numbers go through an AWS Support case (SEARCH-ONLY, repost.aws). SMS needs TRAI DLT and End User Messaging SMS is Paid-Plan only. None can be done in 1.5 days.
5. **WhatsApp voice-note agent.** DEAD for this deadline. Meta's free test number can message only up to 5 pre-registered recipients, so judges cannot try it (SEARCH-ONLY, developers.facebook.com get-started); production needs business verification and templates. It is also the genre that already won AWS AI for Bharat (BimaSathi, OPENED https://skilloutlook.com/education/iiit-delhi-team-wins-ai-for-bharat-hackathon-by-aws-in-the-student-track) so comparison is unfavourable.
6. **"Kaan mein Vakeel": live whisper to an illiterate user while a clerk talks at a counter.** DEAD: recording consent, noisy-counter ASR, cannot be finished or demoed reliably.
7. **Health follow-up calls (TB, BP, diabetes) and ASHA copilot.** DEAD: needs outbound telephony; incumbents exist (Ni-kshay, ARMMAN-style IVR, ASHABot per r3 hunter 5, SEARCH-ONLY).
8. **Voice parent-school dropout loop; voice farm advisory; voice scam-call shield.** DEAD: saturated or killed in earlier rounds (Kisan call centre, KissanAI-type tools, scam detectors, Sanchar Saathi, O2 Daisy-style anti-scam bots).

Also considered and killed as saturated: "share any SMS or notice, hear it explained" (document explainer), MGNREGA wage-clock (scheme rules changed recently and public portal is fragile; I did not verify), PM-JAY refusal helper (rights-letter pattern, 14555 incumbent).

## 2. Deep-dive A: RAASHAN BOL (राशन बोल)

**One-line pitch.** "Your voice is your ration slip": a free, no-login, push-to-talk Hindi (Marathi stretch) assistant that hears how much grain you got this month, tells you what the law says you were owed, remembers month after month, and turns one household's complaint into a shop-level pattern.

### 2.1 Verified evidence and scale
- Scale: Cabinet extended free foodgrains for about 81.35 crore NFSA beneficiaries for five years from 1 Jan 2024 (to Dec 2028). SEARCH-ONLY (pmindia.gov.in, narendramodi.in, Tribune, multiple press pages; a ThePrint line citing 80.67 crore currently receiving is unconfirmed).
- Entitlement law: NFSA 2013 s.3: 5 kg per person per month for priority households; Antyodaya (AAY) households 35 kg per household; s.14 state grievance mechanism, s.15 District Grievance Redressal Officer (DGRO), appeal to State Food Commission, food security allowance when entitled grain is not supplied. SEARCH-ONLY via indexed official pages (dfpd.gov.in/WriteReadData/Other/nfsa_1.pdf, nfsa.gov.in Salient Features, PIB); I did not open the Act text myself. A 2025 government document says grain is free of cost for AAY and priority households since 1 Jan 2023 (SEARCH-ONLY). States may add more (so the tool states a central floor only).
- The harm is shortfall at the shop, not only exclusion: an NCAER analysis found the share of BPL/PHH households receiving less than their full quota ranged from 2% (Chhattisgarh) to 91% (Assam) in an old (about 2014-15) survey (SEARCH-ONLY, ncaer.org). That is old data; say so.
- It is current: in 2026 Kerala approved Rs 33.5 crore to connect e-PoS to weighing scales (SEARCH-ONLY, keralakaumudi), Mizoram announced the same (17 Nov 2026, SEARCH-ONLY, indianmasterminds), UP raised dealer commission and launched dealer-side e-PoS feedback (OPENED https://organiser.org/2026/08/21/376301/bharat/annapurna-modern-promise-up-raises-commission-for-78000-fair-price-shop-dealers-to-rs-125-per-quintal-launches-e-pos-feedback-system/ ; the article says feedback is from dealers, not beneficiaries). Governments themselves are spending to prevent short-weighing, which supports the problem and shows nobody is collecting beneficiary voice.
- Reach logic: 886 million internet users, 98% access Indic language content, 55% rural (OPENED-ish: SEARCH-ONLY via entrepreneur.com/Business Standard summaries of the Kantar-IAMAI 2024 report); 41% of population offline with local-language content cited as a barrier by 13% (SEARCH-ONLY). Use sparingly in the video.
- Caveat to state out loud: I found no recent (2024-26) survey measuring short-weighing; leakage estimates are contested (Cornell TCI estimate vs government rebuttal, SEARCH-ONLY). Do not claim a shortfall percentage. Collect your own (section 2.4).

### 2.2 Incumbents and the gap (what I searched)
- Mera Ration 2.0 (NIC): entitlement, last transactions, FPS locator, grievance section (SEARCH-ONLY, informatics.nic.in, nfsa.gov.in FAQ PDF unreadable to my fetcher, third-party guides). Aadhaar-linked, text app; I found no shop rating or voice feature. Press says users report technical issues (undated, SEARCH-ONLY).
- Helplines: 1967 (national NFSA number, BSNL/MTNL only in the Maharashtra listing), 14445 is the One Nation One Ration Card helpline (DoT short-code page, SEARCH-ONLY), state numbers on the NFSA state toll-free page (SEARCH-ONLY). Sources conflict; day-one task: open the NFSA state list and hard-code only numbers confirmed there.
- State IVRS, citizen guides (citizennest, bankbazaar), Kerala and Mizoram scale-integration projects (supply side). Searched but found nothing: any beneficiary-voice, shop-level aggregation or "month-by-month in your own voice" tool; "ASHA AI voice assistant for ration complaints" appeared in one aggregator article but I could not confirm it exists (UNVERIFIED).
- Gap: nothing found that (a) lets a non-reader report in speech and hear a legal floor in speech, (b) remembers the trend, (c) pools anonymous reports per shop. Wording discipline: "first" is forbidden; say "we searched and found none".

### 2.3 Demo (3 min, judges can try it)
Persona is synthetic and labelled so. Before recording, run the field test in 2.4 and use real numbers.
- 0:00-0:20 Hook. "81 crore Indians have a legal right to monthly grain. Most of them cannot read the slip, the app, or the Act. They can speak." Show a thumb on a cheap Android.
- 0:20-0:55 Live voice, Hindi: "Hamare ghar mein chhe log hain, Antyodaya nahi, is mahine pachees kilo mila." Reply in Polly Hindi: "Aapko tees kilo milna chahiye. Paanch kilo kam mila. Kya dukaan ne paise liye?" Card with big numbers and a red bar; reply text and icons for the deaf or noisy.
- 0:55-1:30 Memory beat (the emotional hit). Second user turn: "Pichhle mahine?" "Pichhle do mahine bhi kam tha. Teen mahine mein chaudah kilo kam." (Value shown only with a stated assumption: "about Rs X at the market price you tell us".)
- 1:30-2:05 Action ladder, spoken: ask dealer to weigh in front of you and keep the e-PoS slip; call your state helpline (number from the NFSA list); DGRO under s.15; one-page Hindi complaint with month-by-month record; share to a relative by link.
- 2:05-2:35 Shop view: "In this shop's catchment 7 of 9 reporting households say short" (clearly labelled demo data; k-anonymity threshold of 5 shown on screen; "reports, not proof").
- 2:35-3:00 Proof and close: field-test numbers (X of N did not know their entitlement; Y of N reported a shortfall; median time to answer with tool vs reading the app), then architecture strip, then "Your voice is your ration slip."
- Impact metric to collect (do not invent): (1) entitlement knowledge before and after, N households; (2) seconds from speaking to a correct, spoken answer vs the same households using Mera Ration; (3) accuracy on 30 scripted utterances (AAY/PHH, 1-9 members, grain types, shortfalls, over-supply, money taken) against hand-computed answers.

### 2.4 Field test that makes the metric honest (cheap, high value)
Campus support staff, mess and housekeeping workers, drivers, domestic helpers near the campus are NFSA households (many are migrants who use One Nation One Ration Card). Ask 10-15 with consent: card type, members, last month's grain, whether they knew the entitlement. Store no names or card numbers. Their real voice samples also tell you whether ASR holds up on accents.

### 2.5 AWS architecture (region: ap-southeast-2 Sydney, the default for India contact addresses, OPENED https://docs.aws.amazon.com/accounts/latest/reference/project-regions.md)
| Service | Why |
|---|---|
| S3 + CloudFront | PWA shell under about 300 KB, cached Polly clips for fixed phrases; offline-first service worker |
| API Gateway + Lambda | thin API: upload clip, turn, history, shop tally |
| Amazon Lex V2 (hi_IN) | free-plan-safe Hindi speech recognition via RecognizeUtterance with a fallback intent, reading inputTranscript (Lex hi_IN supported, OPENED https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html; not available only in ap-southeast-1 and af-south-1). Lex is on the Free Plan list (r3 hunter 5, OPENED). Honest note: using Lex as the ASR front end is a known pattern, not full dialog design. |
| Amazon Transcribe (hi-IN, mr-IN) optional | better recognition on free speech; Paid Plan only (OPENED supported-services page). Upgrading keeps remaining credits per OPENED https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/free-tier-plans.html (USD 100 sign-up credit plus up to USD 100 more). Use only if Lex accuracy fails the 30-utterance test. |
| Amazon Bedrock (small model, e.g. Nova Lite or Claude Haiku class) | ONLY to turn a transcript into JSON {members, card type, grain, kg, money_paid, month}. Output schema-validated; a deterministic Hindi number-word parser (ek..sau, aadha, dedh, dhai, saadhe) is the fallback and the default if Bedrock is blocked on a Free-Plan account (earlier judges saw "not allowed" reports; test on hour 1). |
| Rules Lambda (pure function, versioned JSON) | entitlement and shortfall math, the action ladder; "no model decides your rights" |
| DynamoDB | household memory keyed by alias + 4-digit PIN (shared-phone safe: several households per device), months table, shop tally with TTL and k-anonymity; no Aadhaar or ration-card number stored |
| Amazon Polly (hi-IN Kajal neural, Aditi) | spoken replies, cached by phrase hash in S3; Polly has Hindi and Indian English only among Indian languages (OPENED https://docs.aws.amazon.com/polly/latest/dg/supported-languages.html). Test Kajal in Sydney on day 1 (UNVERIFIED) |
| Bhashini ASR/TTS (optional) | Marathi/Tamil/etc. voices Polly lacks; self-serve key, "PoC only" terms (OPENED https://bhashini.gitbook.io/bhashini-apis). Behind a flag with cached fallback; label as optional |
| EventBridge Scheduler + SES | month-end "kitna mila?" reminder email to a helper/CSC volunteer (SMS needs DLT, dead) |
| CloudWatch, Budgets | alarm at USD 20 |

Cost estimate (unit prices UNVERIFIED, from memory): Lambda, API Gateway, DynamoDB, S3, CloudFront in free tier; Polly neural a few dollars per thousand replies without caching, near zero with caching; Lex speech requests fractions of a cent each after free tier; Bedrock small model negligible at demo volume. Expect under about USD 10 of the USD 100-200 credit.
Fallback chain for input: Lex -> Transcribe (if upgraded) -> Bhashini -> browser SpeechRecognition (Chrome, hi-IN) -> big-icon taps (grain icons and a kg stepper). Fallback for output: cached Polly MP3 -> browser speechSynthesis -> text. The demo cannot be left silent.
Low bandwidth: Opus clips about 2 KB per second (10 s is about 20 KB), offline queue in IndexedDB with Background Sync, reply cached for replay. Lambda converts WebM/Opus to PCM with an ffmpeg layer for Lex (UNVERIFIED: test on hour 2).

### 2.6 Exact 1.5-day MVP
In: Hindi voice turn (record, ASR, extract, rules, spoken reply); two card types (AAY 35 kg per household, PHH 5 kg per person) and rice/wheat/total; shortfall and "money taken" check ("grain is free for these cards"; hedge with "if your state says otherwise, tell the helpline"); month memory (3 months) and trend line; action ladder with state helpline lookup for 3 states confirmed from the NFSA list; one-page Hindi complaint PDF to DGRO; shop tally with k-anonymity on seeded plus real reports; offline queue; 30-case test suite; text and icon fallback; Marathi via Bhashini only if two hours are free.
Out: Aadhaar or Mera Ration login, e-PoS data, photos or OCR (Textract paid), WhatsApp, SMS, real calls, filing complaints on anyone's behalf, state-specific extra items (pulses, sugar), pricing claims, naming individual dealers.
Gates: G1 (hour 10) text path end to end deployed on CloudFront; G2 (hour 20) voice path with Polly reply; after G2 only field test, video, brief. If voice is flaky at G2, ship the icon-tap path plus pre-recorded voice demo and say so.

### 2.7 Four-person split
- P1 Voice: recorder, offline queue, Lex/ffmpeg Lambda, fallback chain, latency tuning.
- P2 Backend: rules engine, DynamoDB schema, memory/trend, shop tally, API Gateway, 30-case tests, CloudFormation/SAM deploy.
- P3 Language and AI: Hindi phrase bank (fluent reviewer), number-word parser, Bedrock extraction with schema validation, Polly cache pipeline, optional Bhashini.
- P4 Product and story: icon-first UI, cards, complaint PDF, field test (10-15 households), idea brief, build summary, video.

### 2.8 Why innovative
Not a chatbot and not a scheme finder: a voice-note-native monthly passbook where speech is the data entry, memory turns one complaint into a trend, and anonymous per-shop aggregation gives beneficiaries a collective voice without any government API. Design is deliberate for the next 500 million: no login, no typing, shared phone, offline queue, spoken results, icon fallback. Honest limit: each ingredient (voice, rules, DynamoDB) is known; the combination and the shop-level layer are the new part.

### 2.9 Harsh self-score
Impact 25/30 (statutory right, 81 crore, monthly frequency; harm data old and no real-user outcome yet), Build 21/25 (voice pipeline unproven until hour 20; services fit naturally), Innovation 19/25, Demo 17/20. Total about 82.
Risks: wrong legal statement (mitigate: central floor only, cited sections, "ask your state office"); dealer defamation (aggregate only, "reports not proof", k >= 5); Hindi ASR on numbers in noise (mitigate: confirm back "pachees kilo, sahi?"); sources conflict on helplines (use NFSA state list only).

## 3. Deep-dive B: DIHADI DIARY (दिहाड़ी डायरी)

**One-line pitch.** Daily-wage workers cannot prove they worked; the phone keeps a voice diary after every shift, shows "62 of 90 days" toward construction-welfare registration, tracks what each contractor still owes, and lets the contractor confirm days with one tap.

### 3.1 Verified evidence and scale
- e-Shram has 31.89 crore unorganised-worker registrations as of 18 Aug 2026 (SEARCH-ONLY, PIB factsheet, organiser.org, ianslive). Construction is among the largest categories; e-Shram shares construction workers' data with state BOCW boards (SEARCH-ONLY).
- BOCW registration: workers aged 18-60 with at least 90 days of construction work in the preceding 12 months, with an employer or designated-officer certificate; pay slip or muster roll copy also cited as proof (SEARCH-ONLY, CAG audit reports 2022 and 2025 chapters on registration). Rules vary by state; the CAG snippets are largely Chhattisgarh. Welfare funds sit under-used: one CAG audit found utilisation fell from 39% to 12% with Rs 631.58 crore accumulated as of Mar 2022 (SEARCH-ONLY); a 2018 Lok Sabha reply put cess collected at Rs 45,473 crore against Rs 17,592 crore spent (SEARCH-ONLY). Supreme Court 2018: only workers of registered establishments get benefits (SEARCH-ONLY).
- Four labour codes took effect 21 Nov 2025 (SEARCH-ONLY, Business Standard, newsonair, HSF Kramer). I could not verify Code on Wages provisions such as end-of-shift payment for daily wagers; do not cite specifics.

### 3.2 Incumbents and gap
Contractor-side attendance and payroll apps: WorkPe, Stafrix, Attendance Tracker, Truein (face/GPS enterprise), WappBlaster (claims Hindi voice prompts, vendor pitch) (SEARCH-ONLY, Play Store/App Store listings). Government: e-Shram, state BOCW portals. Gap: a worker-held, voice-only record with contractor tap-to-confirm. It is real but the incumbent set is wide and I could not test any of them.

### 3.3 Demo (3 min)
Worker speaks after shift: "Aaj Sharma ji ke saath Andheri site par aath ghante, saat sau mile." Card: day 63 of 90, owed total, streak. "Sharma ji ke ek hazaar do sau rupaye baaki hain, nau din se." One tap sends Sharma ji a confirm link (WhatsApp share sheet, no business API). Monthly "Kaam ka Parcha" picture to share. Metric: logging time per day (seconds), entries captured by 8-10 real workers over the day or two possible, percent of entries confirmed by contractors (will be low and must be reported honestly).

### 3.4 AWS architecture
Same shell as A (Lex hi_IN, Polly, Bedrock extraction with deterministic fallback, DynamoDB household/worker ledger, S3/CloudFront PWA, API Gateway + Lambda). Extra: pre-signed confirm links with expiry (Lambda + DynamoDB conditional write), EventBridge Scheduler weekly "owed wages" summary, SES to a helper. Region ap-southeast-2. Cost and fallbacks as in 2.5.

### 3.5 MVP (1.5 days)
In: voice entry (site, contractor, hours or day, wage paid/owed), ledger, 90-day meter (labelled "typical rule; your state may differ; the board decides"), owed-wage totals by contractor, confirm link, shareable monthly record image. Out: minimum-wage verification, legal complaints, e-Shram or BOCW portal integration, payments, photos, geolocation.
Split: P1 voice, P2 ledger and confirm-link backend, P3 Hindi content and extraction, P4 UI and field test and video.

### 3.5b Why innovative
A diary whose memory is the product, plus a contractor-confirm link that turns a refusal into evidence. Honest: a self-kept diary has no legal standing by itself; value is a paper trail and a countdown.

### 3.6 Harsh self-score
Impact 21/30 (large population, but legal usefulness uncertain and contractor cooperation unproven), Build 21/25, Innovation 19/25, Demo 15/20 (habit and benefit are hard to show in 3 minutes). Total about 76.

## 4. What would be needed for 90+ (applies to the best, Raashan Bol)
1. Real field evidence from at least 25 NFSA households (voice in Hindi and one more language) with a before/after knowledge and time metric: worth about +3 Impact. Achievable only partly in 1.5 days (10-15 is realistic).
2. A flawless live judge-voice demo in two languages (Hindi plus Marathi) with a spoken memory beat: +2 Demo.
3. Real shop-level data or a partner (an NGO, CSC operator, or a food-rights group) willing to say they would use it: +2 Impact. Not achievable by 30 Nov; mention as a next step only if it is true.
4. A genuinely novel capability rather than a combination, for example verified e-PoS cross-check against what the family received (needs access that does not exist for students): +3 Innovation; not available.
Realistic ceiling in 1.5 days with execution: 84-86. Anyone promising 90+ is guessing.

## 5. Best pick
**Raashan Bol (A).** It has the biggest honest audience, a statutory floor that is deterministic and citable, a recurring monthly use that makes "memory" meaningful, and a demo a judge can try with their own voice. Build the voice shell once; treat Sahukar Meter and Dihadi Diary as optional rule packs only if G2 lands before hour 20. Do not run it alongside the rights-clock engine: the team would be split.

Day-one checks (before any code): confirm region in AWS Settings; test Lex hi_IN RecognizeUtterance with a Hindi clip; test Polly Kajal in Sydney; test one Bedrock call (drop if blocked); open the NFSA state toll-free page and copy numbers for three states; read NFSA s.3, s.14, s.15 from the Act PDF and have a second person check the entitlement math; set a Budgets alarm.

## Sources opened or searched
- OPENED: https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html ; https://docs.aws.amazon.com/accounts/latest/reference/project-regions.md ; https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/free-tier-plans.html ; https://docs.aws.amazon.com/connect/latest/adminguide/phone-number-requirements.html ; https://bhashini.gitbook.io/bhashini-apis ; https://organiser.org/2026/08/21/376301/... (UP dealer feedback)
- Reused as OPENED by r3 hunter 5 (not re-opened by me): supported-services-sign-up-new.md (Free Plan list; Transcribe, Translate, Textract, End User Messaging SMS Paid-only; Connect unsupported), Polly supported-languages page, skilloutlook BimaSathi article.
- SEARCH-ONLY: NCAER TPDS reports; Cornell TCI leakage; PMGKAY press; NFSA salient features/Act PDFs; DoT 14445 page; Mera Ration listings; keralakaumudi and indianmasterminds ePoS-scale items; CAG BOCW audits; e-Shram 31.89 crore; labour codes 21 Nov 2025; PM SVANidhi extension to 2030 (Rs 15,000/25,000/50,000 tranches); NAFIS; Kantar-IAMAI 2024; Meta WhatsApp Cloud API get-started; re:Post Connect India thread; AgentCore regions (Sydney supports all features; free tier UNVERIFIED, deliberately not used).
