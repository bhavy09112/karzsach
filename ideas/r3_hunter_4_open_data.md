# Round 3, Hunter 4: open data + live, measurable impact

Date of pass: 29 Nov 2026 (data stamps below are 28-29 Nov 2026). Tags: OPENED(url) = I fetched it this pass; TESTED = I called the live endpoint and read the fields; SEARCH-ONLY; UNVERIFIED.

## 0. Honest verdict

I could NOT find a 95-grade idea in this lane. Best honest score is about 75 (Idea 1). Reason: every open feed I could actually reach and verify (mandi prices, CPCB AQI, NDMA SACHET alerts) already has government or private apps on top of it, so Innovation caps near 15/25, and "measurable lives better" is a few hundred rupees per quintal, not a life-or-death delta. The 80-point rights-clock ideas from earlier rounds remain stronger on Bharat Impact. If the team wants a lane-specific bet, Idea 1 is it; it also bolts onto a rights-clock (the MSP floor is a legal-price promise).

Candidates I killed (reason, so nobody re-hunts them):
- AQI "last mile": CPCB feed works (TESTED) but Sameer, AQI.in, IQAir, Google, phone OS weather already serve it. Dead.
- Jan Aushadhi generic-savings: govt app Jan Aushadhi Sugam already does medicine search, MRP comparison, stock check, store finder (SEARCH-ONLY, apple/policybazaar/goodreturns). Dead.
- Hospital-bill checker vs CGHS/PM-JAY/NPPA: BillOkay (WhatsApp, 74,000+ benchmark rates, dispute letters), CleanBill, Nyvo exist (SEARCH-ONLY). CGHS lists are city-tier PDFs. Dead.
- CDSCO NSQ drug-batch checker: TESTED a CDSCO PDF (March 2025): table has batch no., mfg/expiry, manufacturer, result (real data), but text extracts as a ragged multi-line table, the "Alerts" page I fetched showed no 2026 NSQ file (latest NSQ 2025-Jul; CDSCO says alerts moved to a "new link"), and a family's chance of owning a flagged batch is tiny. Fragile + low relevance. Dead.
- Loan-app / adviser legitimacy checker: RBI DLA directory is real (public since 1 Jul 2025) but GoCredit already ships a searchable version (SEARCH-ONLY). Dead.
- Borewell "check before you drill": strong pain (failed borewell ~Rs 50,000 each, debt link, AER study; SEARCH-ONLY) and no tool found, but I could not reach a bulk or API source for CGWB/India-WRIS well data (SEARCH-ONLY: bulk download was one district at a time, 75 MB CSV copy on a third-party portal), and failure is partly random. Data-risk too high for 1.5 days.
- CWC flood levels: https://ffs.india-water.gov.in rendered nothing fetchable (JS chart placeholder). UNVERIFIED, no API. Dead.
- MGNREGA delayed-wage clock: rule is 0.05%/day after 15 days from muster-roll closure (SEARCH-ONLY, parliamentary answers) but no confirmed API, state rules differ, and the scheme's legal basis may have changed. Dead.
- AICTE/UGC/NMC "is my college approved": no bulk open list found. UNVERIFIED. Dead.

## 1. IDEA 1 (rank 1): Bhav-Bol, "the MSP mirror" (voice-first: is the mandi paying you at least the legal floor, and where would you net more today?)

**Pitch.** A farmer (or the farmer's son, an FPO clerk, an ASHA or a CSC operator) says or taps crop + district in Hindi. In 20 seconds they hear and see: (1) today's modal price in their nearest mandis, (2) whether it is below the government MSP and by how many rupees per quintal, (3) which mandi within a chosen radius nets the most after THEIR transport cost, (4) a one-line next step if prices are below MSP (ask for procurement-centre purchase; do not sell below floor to a trader if you can hold). Same pipeline also generates a 60-second "Gaon Subah" Hindi audio bulletin per district each morning for WhatsApp forwarding by a human (no WhatsApp API needed).

### 1.1 Verified problem evidence and scale
- OPENED(https://www.downtoearth.org.in/agriculture/most-farmers-did-not-know-of-agencies-that-procured-crop-under-msp-report-79017), reporting NSS 77th round (2018-19): MSP awareness paddy 40.7% overall (52.8% rabi 2019), wheat 37.1%, soyabean 28.3%, groundnut 22%, maize 21%; only 14.5% (kharif) and 18.5% (rabi) of farm families sold any produce to a procurement agency at MSP; share of produce sold at MSP: paddy 23.7%/24.7%, maize 4-5.8%, bajra 2.5%. This is 2019 data, say so on screen.
- MSP 2026-27 kharif approved 13 May 2026 (paddy common Rs 2,441, maize Rs 2,410, soyabean yellow Rs 5,708, moong Rs 8,780 per quintal). SEARCH-ONLY (Organiser, Deccan Chronicle, Angel One, Kashmir Life; one table disagrees on the paddy increase but the Rs 2,441 level agrees across sources). The team must confirm all MSP numbers from the PIB release (UNVERIFIED primary) before hard-coding; keep them in one `msp.json` with a source URL and date.
- LIVE measurement I made today from the API (TESTED, my own computation, caveats in 1.7):
  - Paddy (Common), arrival date 28/11/2026: 376 mandi quotes retrieved (of 426 listed; some pages 429'd), 138 (37%) had modal price below Rs 2,441 MSP, average shortfall Rs 312 per quintal. Below-MSP quotes by state: Uttar Pradesh 38, Andhra Pradesh 35, Madhya Pradesh 34, Chhattisgarh 16, Gujarat 7, Maharashtra 3, Uttarakhand 2, Karnataka 1.
  - Maize: 206 quotes, 32 (16%) below Rs 2,410, average shortfall Rs 133.
  - Soyabean: 140 quotes, only 2 below Rs 5,708 (prices are well above MSP today, median about Rs 7,500). Honest: the MSP mirror is crop-dependent; it is a paddy/maize story right now, not soyabean.
  - Soyabean within-district price spread (35 districts with 2+ mandis): median Rs 300 per quintal. On a 20-quintal lot that is about Rs 6,000 gross, before transport.
- Scale: the national mandi feed carries 13,548 rows for 28/11/2026 (TESTED, `total` field). Farmers are the largest occupational group in India; I do not cite a percentage because I did not open a primary source (UNVERIFIED).

### 1.2 Data sources actually tested
| Source | URL | Fields seen | Licence / limits | Freshness |
|---|---|---|---|---|
| Agmarknet "Current Daily Price of Various Commodities from Various Markets (Mandi)" via OGD API | `https://api.data.gov.in/resource/9ef84268-d588-465a-a308-a864a43d0070?api-key=KEY&format=json&limit=N&offset=M&filters[commodity]=Maize` | state, district, market, commodity, variety, grade, arrival_date (dd/mm/yyyy), min_price, max_price, modal_price. Resource page: Ministry of Agriculture and Farmers Welfare. | OGD platform data is generally GODL-India (commercial reuse with attribution) per search results (SEARCH-ONLY; check this dataset's own licence tag on the day). The public sample key I used returned only 10 rows per call regardless of `limit` and hit HTTP 429 when I paged in parallel, so the team MUST register their own free key (UNVERIFIED official page; third-party guides say free). | `updated_date: 2026-11-28T12:00:51Z`, arrival_date 28/11/2026, total 13,548 |
| NDMA SACHET CAP feed (used in 1.4 bulletin and Idea 2) | `https://sachet.ndma.gov.in/cap_public_website/rss/rss_india.xml` | 100 items, each with `<link>` to CAP 1.2 XML containing event, severity, urgency, certainty, effective/expires, headline, instruction, areaDesc, repeated LGD District Code geocodes, polygon URL | channel says "copyright public domain" | newest item sent 2026-11-29T00:51+05:30; feed holds about the last 2-3 days |
| CPCB real-time AQI via OGD API (optional line in bulletin) | `https://api.data.gov.in/resource/3b01bcb8-0b14-4abf-b6f2-c1bfd384ba69?api-key=KEY&format=json` | state, city, station, last_update, latitude, longitude, pollutant_id, min/avg/max value | OGD terms as above | `updated_date: 2026-11-28T20:02:49Z`, last_update 29-11-2026 01:00, total 3,934 rows |

Data-quality traps I saw (they must be handled, or the demo shows nonsense): a Karnataka soyabean quote at Rs 3,044 against a Rs 6,500-8,600 norm elsewhere (probable unit or entry error); fractional prices (8623.82); state spelling drift ("Keralam", "Chattisgarh"), district rename ("Dharashiv"), trailing spaces in market names ("APMC Umarga "). Mitigation: clip any quote outside median +/- 40% of the state-crop median and show "excluded N outliers"; normalise names with a small alias map.

### 1.3 Incumbents and the exact gap (SEARCH-ONLY unless stated)
- Kisan Suvidha (govt): district mandi prices, GPS, weather, inputs; sources disagree whether it shows nearest-market and state-max prices and whether it supports 9 languages or 2.
- Agmarknet / "Digital Mandi India" on mkisan.gov.in: raw price tables by state and district.
- IFFCO Kisan: mandi prices, 10 languages with audio clips, expert voice call.
- DigitalMandi (IIT Kanpur BITCOE): SMS or voice-call price alerts in Hindi, Punjabi, Kannada, running since 2011; price only, no MSP comparison or transport netting that I could see.
- Mandi Central, Gramseva Kisan, hackathon projects SmartKisan ("best mandi" suggestion, voice) and AgriVani (planned Agmarknet ingestion).
- **Remaining gap (honest, narrow):** none of the above, as far as I could find, (a) compares the live quote to the legal MSP floor and states the rupee shortfall, (b) nets the mandi comparison against the farmer's own transport cost and a selectable radius, (c) explains the next action when the quote is below MSP. I did not install or exercise any of these apps, so "none" means "none surfaced in search". Do a 15-minute Play Store check before recording (Kisan Suvidha, IFFCO Kisan, Mandi Bhav type apps) and rewrite this paragraph from what you see.

### 1.4 The 3-minute demo, beat by beat (needs the live number to be freshly read on recording day)
1. 0:00-0:20 Hook, on screen: "Today, 28 Nov, 37% of paddy mandi quotes in the government's own feed were below the Rs 2,441 MSP. Average gap: Rs 312 per quintal. Almost no farmer is told." (Show the API row JSON for credibility; label it "our computation from data.gov.in".) Cite the NSS line: only 14.5% of farm families sold to an MSP agency.
2. 0:20-0:50 Persona: a paddy farmer from a below-MSP district (pick a real row on recording day, e.g. a UP or MP market). He cannot read English tables. Show the Agmarknet-style raw table: 40 rows, no MSP, no distance.
3. 0:50-1:35 Live voice: speak in Hindi "dhaan, <district>". Transcribe (hi-IN) -> intent -> answer card in 3 seconds: nearest 5 mandis, MSP line in red "Rs 312 kam", best net mandi in 100 km at his typed Rs/q/km transport cost, Polly Hindi audio reads it. Flip the radius slider and the ranking changes live.
4. 1:35-2:10 Action: the "below MSP" card shows 3 plain steps (hold/ask for procurement centre/contact district marketing officer). Be careful: step text is generic and labelled "check your state portal"; do not invent state-specific procedure numbers.
5. 2:10-2:35 Scale: map of districts coloured by share of quotes below MSP, refreshed nightly (EventBridge). Show the "Gaon Subah" 60-second audio for one district with mandi + SACHET alert + AQI line.
6. 2:35-3:00 Impact and ask, with the measured numbers only (see 1.5). Close with what the tool does NOT claim.

**Concrete before/after metric (measure; do not invent).**
- System number (already measured above): % of today's quotes below MSP per crop and the mean rupee shortfall. Re-run on recording day.
- Per-farmer number: for 3-5 real (crop, district) pairs, "nearest mandi quote vs best net-of-transport mandi within 100 km", rupees per quintal and per 20-quintal lot, computed live. Soyabean data above says the within-district spread is Rs 300/q median, so expect single-digit-percent gains, not miracles.
- Time number: stopwatch 3-5 volunteers answering "which of 5 nearby mandis pays most for X and is it below MSP" from the Agmarknet table versus from Bhav-Bol. Report the measured seconds.

### 1.5 AWS architecture (each service justified; fallbacks)
- Region: Polly neural Hindi (Kajal, hi-IN, also en-IN) is listed for both ap-south-1 and ap-southeast-2 (OPENED https://docs.aws.amazon.com/polly/latest/dg/neural-voices.html). Polly offers Hindi only plus Indian English; there are no Tamil, Telugu, Marathi voices (OPENED https://docs.aws.amazon.com/polly/latest/dg/available-voices.html), so non-Hindi users get text cards, not audio. Say so.
- Transcribe: hi-IN supports batch and streaming; Marathi, Tamil, Telugu, Gujarati, Bengali, Punjabi, Kannada, Malayalam, Odia are listed as batch+streaming with a region caveat for streaming (OPENED https://docs.aws.amazon.com/transcribe/latest/dg/supported-languages.html). Use batch short-clip upload for reliability; streaming is optional polish.
- EventBridge Scheduler: nightly and midday cron calls the ingest Lambda. Why: serverless cron, free for this volume.
- Lambda (ingest): pages the OGD API with retry and 429 backoff using the team's own key (Secrets Manager or SSM parameter), cleans outliers, writes `snapshots/2026-11-28/prices.json` and a small `msp.json` to S3. Fallback: the last good snapshot; the app always shows "as of <date>".
- S3 + CloudFront: serves the static React/HTML app, the snapshot JSON, and Polly MP3s cached by (district, crop, date). Why: demo cannot fail on API outage; judges get one URL.
- DynamoDB: pre-computed per (state, crop) medians, below-MSP counts, and a mandi-to-coordinates table. On-demand mode.
- Amazon Location Service (Places geocode, run once at build for ~mandi/district names, cached in DynamoDB): gives lat/long for distance. Fallback: ship a CSV of district centroids and use district-level distance. Mandi rows carry NO coordinates (TESTED field list), so this step is real work and the riskiest part after name matching.
- API Gateway + Lambda (query): intent parse is deterministic (crop list and district alias map first); Bedrock (Claude) is optional only to phrase the explanation or fuzzy-match an unclear district and is not on the critical path. Bedrock model availability in the team's region is UNVERIFIED; the demo must pass with it switched off.
- Transcribe + Polly: voice in and out. Fallback: a typed form and browser speechSynthesis.
- Cost: one snapshot Lambda per night, Polly on demand with cache; stays inside Free Tier or a few dollars of the credits. Polly and Transcribe free-tier quantities are UNVERIFIED; check the billing page before enabling any public voice endpoint (rate-limit it).

### 1.6 2-day MVP scope
In: crop picker for 6 MSP crops (paddy, maize, soyabean, moong, bajra, plus one rabi crop whose MSP is confirmed), state + district dropdown, live card with MSP gap and 5 nearest mandis, net-of-transport ranking with user-editable Rs/q/km, Hindi audio of the answer, nightly ingest, outlier filter, "as of" stamp, data-source and caveat footer, optional one-line AQI/SACHET add-on in the bulletin, one hand-verified `msp.json`. Voice input via Transcribe batch.
Out: user accounts, SMS/WhatsApp delivery (DLT/Meta onboarding takes longer than the deadline), crop-quality grading, buyer matching, forecasting, procurement-centre locator (state-specific, not an open dataset I found).
**Riskiest part:** matching mandi and district names to coordinates (spelling drift observed) and getting the transport-netting honest. Second: the "below MSP" claim being misread; the card must say modal mandi price is a market average, not the price any one farmer received, and that in procurement states the real action is the procurement centre.
Kill criteria: if by hour 20 geocoding match rate is under about 85% of quotes, drop radius ranking, ship district-level only; if the team cannot get its own OGD key, ship from the nightly snapshot you can pull slowly with the sample key.

### 1.7 Why innovative (and the honest limits)
- Pairs live market data with a legal price floor and the farmer's own cost, in voice. That specific combination was not surfaced by my search, but the pieces are not new, so the idea is "good synthesis", not invention.
- The MSP-shortfall statistic computed from the public feed each night is itself a public-interest artefact (journalists, FPOs) the team can publish.
- Weaknesses: modal price differs by variety, grade, moisture and day, so "Rs 312 less" is a benchmark, not an accusation; mandi quotes from a state like UP or MP where procurement runs at centres may not reflect what MSP procurement paid; the sample was 376 of 426 paddy rows; NSS awareness data is 2019; the user group mostly needs an intermediary; no field test is possible in 1.5 days.

### 1.8 Harsh self-score
| Criterion | Score | Why |
|---|---|---|
| Bharat Impact /30 | 21 | Huge population, real rupee gap, but gain is hundreds of rupees per quintal and distribution depends on intermediaries; no field evidence |
| Working AWS build /25 | 22 | Eventing, S3/CloudFront static resilience, Polly+Transcribe+Location+DynamoDB used for real reasons, deterministic fallback; risk is geocoding |
| Innovation /25 | 14 | Crowded category; MSP-floor plus net transport plus voice is a thin, real wedge |
| Demo and storytelling /20 | 16 | A live, checkable headline number (37% of paddy quotes below MSP) and a spoken Hindi answer are strong; persona must be real, not staged |
| **Total** | **73** | Range 70-76 depending on whether the live number holds on recording day |

## 2. IDEA 2 (rank 2): Ghar Ki Chetavani (migrant's home-district alert, translated into "what to do", with a Hindi voice note for the family)

**Pitch.** A migrant worker in Mumbai or Bengaluru registers the home district and the family's language once. Whenever an official IMD or state SDMA alert lands on that district, the system strips it to one sentence, adds 3 precomputed do/don't lines for that hazard type, makes a Hindi voice note (Polly), and sends it to the worker and a shareable link for the family. Hook: "Your mother's village will get heavy rain in 3 hours, and the official alert said only 'please follow SDMA guidelines'."

### 2.1 Evidence
- TESTED: the SACHET RSS (100 items) I fetched had category "Met" only; senders were IMD Chennai 40, Andhra Pradesh SDMA 35, IMD Thiruvananthapuram 10, FSI 4, IMD Bengaluru 3, IMD Mumbai 3, IMD Goa 2, IMD Hyderabad 1. A CAP item (event "Moderate Rain", severity Moderate, certainty Possible, expires 3 hours later) had instruction "Please follow SDMA guidelines." and `description` empty. So the machine feed is rich in structure (LGD district codes, validity) and poor in guidance, which is the translation gap. The language tag is en-IN.
- Honest caveat: the feed is dominated by 3-hour thunderstorm nowcasts for a few states this week; real severe-event feeds (cyclone, heatwave, flood) were not in this snapshot. The demo may rely on a recorded severe CAP replay for the storm scenario, labelled as replay.
- Migrant scale: I did not open a primary source (UNVERIFIED); do not quote a number.

### 2.2 Incumbent and gap
- NDMA SACHET app (NDMA with C-DOT): alerts for current location or any subscribed state/district, multiple locations, 12 languages with read-aloud claimed by several sources while the App Store listing shows English only; cell-broadcast upgrade reported (SEARCH-ONLY, App Store, Vikaspedia, The Week, Angel One). That means the generic "alerts for a chosen district" is already served.
- Remaining gap: the relay to a person who is not the app user (the family), hazard-specific actions, and voice. This is a thin wedge, and the idea is likely to be judged as "SACHET again".

### 2.3 Demo and metric
Beats: 1) the raw CAP XML on screen, 2) registration of "Jhalawar-type" home district via LGD code, 3) live or replayed alert arrives, 4) Hindi voice note plays, 5) alert-to-voice latency stopwatch, 6) honest limits. Before/after: seconds from official alert `sent` timestamp to a Hindi voice note on a phone (measure; target under 60 s), and "alerts filtered out as noise vs total" (e.g. 3-hour thunderstorm nowcasts dropped unless severity is above Moderate).

### 2.4 AWS and MVP
EventBridge Scheduler every 5 minutes -> Lambda fetch of RSS (ETag/last-seen identifier in DynamoDB to dedupe) -> parse CAP and match LGD codes against subscriptions in DynamoDB -> deterministic template per event type -> Polly hi-IN clip to S3 -> delivery through SNS email, Telegram bot, or a web page. Bedrock optional to paraphrase, off by default. Not in MVP: SMS or WhatsApp (DLT and Meta business verification are not doable in 1.5 days). Telegram is a weak channel for the real audience, which is a fundamental limit.
Riskiest part: the hazard do/don't text needs a primary source (NDMA guidance, UNVERIFIED) and the delivery channel for rural families.

### 2.5 Score
Impact 17, AWS 21, Innovation 13, Demo 14. **Total 65.** Not recommended unless the team loves the migrant story.

## 3. Third slot: none
I do not have a third idea above the bar and will not pad. Best unfilled lead: "borewell check" if the team can confirm a bulk CGWB water-level dataset; and "MSP Watch" as a public nightly digest for journalists and farmer unions, which is an add-on to Idea 1, not a separate entry.

## 4. Best pick
**Idea 1, Bhav-Bol (about 73-76 honest).** Reasons: only idea here whose core numbers I could reproduce live from an API (37% of paddy quotes below MSP today; Rs 312 average shortfall), which gives a demo that passes the "judge can check it" test, fully buildable in 2 days with a snapshot fallback. Do these first: (1) register an OGD key now and confirm the dataset licence line; (2) confirm MSP figures from the PIB release; (3) 15-minute Play Store check of Kisan Suvidha and IFFCO Kisan to re-state the gap truthfully; (4) hour-1 geocoding spike (Amazon Location vs a centroid CSV). If any of 1-3 fails, drop to the rights-clock plan.
