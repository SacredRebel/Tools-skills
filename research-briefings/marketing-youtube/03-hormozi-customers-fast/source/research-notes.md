# Research notes — FMzKk73iUhw

Extraction date: 2026-12-30. No video/audio media downloaded. These notes record only external verification and arithmetic used in `../index.html`.

## Target-video acquisition

- yt-dlp metadata + public timedtext captions: 1,166 rolling-caption snippets, 8,549 whitespace-delimited caption words, final caption start 00:41:41, duration 00:41:43.
- Metadata extraction: no official YouTube chapters (`chapters: null`), no tags, category Education, public, not live.
- Counts at extraction: 874,385 views, 21,256 likes, 492 comments, channel follower count 4,740,000.
- Engagement arithmetic: likes/views = 2.431%; comments/views = 0.0563%.
- Thumbnail + storyboard evidence: 28 sprites, 252 frames, every sprite 960×540 in a validated 3×3 grid of 320×180 cells. No partial final sprite. The partial-sprite trap was explicitly checked. The storyboard fragment duration is 89.392857s per 3×3 sprite (~9.93254s per cell); frame n is captioned at approximately (n−1)×9.93254s.
- Bandwidth ledger: **1,479,386 bytes** under the collection's exact acquisition-artifact convention: `metadata.txt` 3,602 + `transcript.json` 95,255 + `tags.txt` 6 + `thumb.webp` 117,098 + `sb.mhtml` 1,263,425. This matches the convention used by the other marketing/buildstack briefings. Media bytes 0. Processed derivatives (compact metadata, transcript.txt, chapters, montage/upscaled keyframes), validation probes and embedded base64 are not acquisition bandwidth. As an integrity check, all 28 storyboard sprite `Content-Length` values were re-read by HEAD and summed to 1,247,256 bytes, exactly matching the image/webp payload retained in `sb.mhtml`; that check informed confidence in the artifact but is not itself counted as acquisition.

## Description/funnel facts verified live

- Description link: `https://vantage.acquisition.com/marketing-roadmap` with YouTube/video UTM parameters.
- Live roadmap page checked 2026-12-30. It asks for name, email, phone number, employee count, annual revenue, ownership position, how long the visitor has known Alex/Acquisition.com, and industry.
- The same page states: requested by "250,000+ business owner" and "Same playbook we use in our $250M+ portifolio companies" (spelling as rendered). Both are first-party claims, not independent verification.
- The page consent text says the visitor consents to contact by phone, text or email using automated telephone dialing systems and AI, even if the number is on a state or national Do Not Call list; it also says they do not sell personal information. This is a material funnel fact. The ethical position of the briefing is still: do not copy automated cold calls/texts; use explicit, granular, revocable consent only.
- YouTube description internally conflicts: opening paragraph says 10 portfolio companies bring in over $250M/year; later paragraph says the portfolio "now does $200M/yr." Treat both as first-party, stale-or-inconsistent copy, not audited fact.

## External sources used for claim grading

1. Guinness World Records, "Fastest-selling non-fiction book": `https://www.guinnessworldrecords.com/world-records/78599-fastest-selling-non-fiction-book` — Guinness lists `$100M Money Models`, 2,917,443 copies sold, Alex Hormozi, Las Vegas, 17 August 2025; record is for a single-day book launch. Arithmetic: if spread evenly across a 24-hour day, 2,917,443 / 24 = 121,560.125 copies/hour; Guinness does not disclose the within-day distribution. The YouTube description's "3.6M copies in 72 hours" is a different window/claim; if evenly distributed it would be 50,000 copies/hour, but the copy is first-party and the exact meaning of "copies" (paid, bundled, free, claimed) is not independently decomposed here.
2. Acquisition.com home/search snippet — first-party claim that the portfolio grew to over $250M annual revenue. Not independent verification.
3. Alex Hormozi LinkedIn/Skool investment announcement (January 2024) — he publicly called Skool the largest investment of his life. Confirms a material interest in Skool before this December 2024 video. Transcript correction: the caption's "for school" at 14:42 is almost certainly "for Skool."
4. Marketing Week, "CEOs should love marketing like Jobs" (2012), and London Evening Standard/TBWA recollections — strong secondary evidence that Steve Jobs personally reviewed/approved Apple advertising at an unusually detailed level. This supports the broad point, but the video's absolute wording ("every final ad") remains a legend-strength simplification.
5. Lex Fridman Podcast #351 with MrBeast — MrBeast describes deep creative involvement, training decision-makers, and historically working on every video. Supports broad founder-involvement point; not proof he personally touches every output today.
6. Bret Taylor/Google Maps primary interview at Latent Space (`https://latent.space/p/bret/`) — Taylor confirms a major Google Maps front-end rewrite and a dramatic JavaScript-bundle reduction, but frames the familiar story as somewhat overblown, closer to one week than a simple weekend legend, and dependent on lessons accumulated by the team. This is much narrower than the video's "remade the entire product" / "one man made that" formulation. Google Maps originated through acquired technology and multiple teams.
7. Schwarzman, *What It Takes* — quote verified in substance, including by Private Equity International's quote-backed discussion (`https://www.privateequityinternational.com/blackstones-26bn-haul-backs-schwarzmans-go-big-thesis/`): it is as hard to start/run a small business as a big one, so choose one with huge potential. The inference "hard is a constant" is Hormozi's compression, not a law.
8. Archived Kissmetrics LTV infographic (`https://web.archive.org/web/20160310104504/https:/blog.kissmetrics.com/how-to-calculate-lifetime-value/`; 2012, using rough 2004 Starbucks sales figures) — source of the widely repeated $14,099 Starbucks LTV figure. Inputs: $5.90 average spend, 4.2 visits/week, $24.30 average customer value/week, 20-year lifespan, 75% retention, 21.3% margin, 10% discount rate. Arithmetic: simple revenue LTV 52 × $24.30 × 20 = $25,272; custom LTV = 20 × 52 × $5.90 × 4.2 × .213 = $5,489.27; traditional LTV ≈ $11,534.86; average ≈ $14,098.71, rounded to $14,099. Note the source's internal averaging flaw: $5.90 × 4.2 = $24.78, not $24.30, because averaging ratios/products in a different order does not commute. Therefore the number is an illustrative, dated, model-averaged estimate — not Starbucks' audited customer LTV.
9. Gallup small-business testimony (2015) — attracting new customers was the most important challenge for 15% of small-business owners. SBA/Census-derived material lists low sales as a top closure reason in 2015. This directionally supports demand being a major issue, but the video's exact "Census Bureau surveys say number-one reason is lack of customers/leads/demand" formulation is not verified as quoted.
10. Physics Wallah evidence — frame at ~16:03 visually shows a circled "13M" while the narration says "like 20 million subscribers." vidIQ's channel history (`https://vidiq.com/youtube-stats/channel/@physicswallah/`) puts the main channel at about 13.1M subscribers in December 2024, although individual videos do reach 10–28M views. Grade: directional example verified; numeric subscriber claim overstated/not verified.
11. FCC robocall/robotext rules — autodialed telemarketing texts require prior written consent; consent can be revoked; Do Not Call registry is separate. Source: `https://www.fcc.gov/robocalls-rules-callers`.
12. FTC Consumer Review Rule, 16 CFR Part 465 (effective 2024) — fake or false consumer reviews/testimonials are prohibited; civil penalties can apply. Source: `https://www.ecfr.gov/current/title-16/part-465`.
13. FTC endorsement/material-connection rule, 16 CFR 255.5 — material connections such as payment or affiliate compensation must be clearly and conspicuously disclosed when not reasonably expected by the audience.
14. Jones Day transaction page and BusinessWire APG announcement (`https://www.businesswire.com/news/home/20220111005226/en/American-Pacific-Group-Completes-Investment-into-Gym-Launch-and-Prestige-Labs`) — verify that APG invested in/acquired Gym Launch and Prestige Labs and that Gym Launch claimed 4,500+ gyms served. They do not verify the exact $46.2M valuation, $42M distributions or internal profit figures.

## Arithmetic in the briefing

### Lead-rate hook

Claim: "every 6 seconds Acquisition.com portfolio companies get a new lead."

- 86,400 / 6 = 14,400 leads/day.
- × 365 = 5,256,000 leads/year.
- 2,503-second video / 6 = ~417.17 lead intervals during playback.
- First 18 seconds = 3 lead intervals, matching the spoken demonstration.
- Missing denominator: number of portfolio companies, dedupe rules, definition of a lead, time zone/date range, and whether repeat form-fillers/bots count. Hence "not verified," despite internally consistent arithmetic.

### Team-output claim

Claim: marketing team reduced 17 → 5 and output tripled.

- Headcount ratio: 17/5 = 3.4× as many original workers per remaining worker; equivalently headcount fell to 29.4% of its prior level, a 70.6% reduction.
- If total output became 3× while headcount fell to 5/17, output per remaining person is 3 / (5/17) = 10.2× the prior per-person average.
- This arithmetic does not prove causality: output metric, time window, pipeline lag, channel spend, seasonality and Hormozi's personal involvement are unspecified.

### Affiliate unit economics

Speaker example: three massages cost $30 each in labor, so $90 delivery cost. One in three buyers converts into a $2,000 core offer. 3 × $90 = $270 effective acquisition cost per converted core customer. Revenue/CAC multiple before core-offer fulfillment cost = 2,000/270 = 7.41×.

Important correction to the tempting misread: in the speaker's model the affiliate keeps the whole initial $300–$500 sale. The seller does **not** receive the $500. The seller is paying $90 in hard delivery cost for a prepaid, highly qualified buyer and making it back only on backend conversion. The true test is contribution margin after fulfilling the $2,000 offer, capacity cost, refunds, cannibalization and partner compliance — not revenue/CAC alone.

### Starbucks LTV reproduction

See source note 8. The original arithmetic reproducibly yields the $14,099 headline only by averaging three model outputs. It is useful to explain why LTV models differ; it is not a factual Starbucks disclosure.

## Dedupe baseline actually read

The final dedupe pass read `crv-out/founder-playbook/founder-playbook-main/100m-leads/SKILL.md`, `frameworks.md`, `lead-getters.md` and `paid-ads.md`, plus `100m-offers/SKILL.md` and `frameworks.md`, as the worker instructions require. The sibling `marketing-youtube/01-yc-first-10-customers/index.html` and `marketing-youtube/02-moremozi-offers-that-sell/index.html` were also checked after they landed. The baseline already covers the Core Four, lead-magnet types, generic affiliate programs, LTGP:CAC, paid-ad testing discipline, offer construction, guarantees, scarcity/urgency and value stacking. Video 01 owns the tactical first-10-customer surface map/manual outreach layer; video 02 owns offer repair and splinter-offer framing. The briefing's matrix therefore isolates the narrower deltas: competitor-priced free work with hard-cost measurement, founder proximity/talent leverage, number-one inversion, vacuum/proprietary-demand framing, pre-production leverage, need-to-believes, integration-level testing, the LTV arms race, 100%-front-end affiliate peel-off economics, and damaging admissions. An earlier draft's caveat about a missing `marketing-youtube/01-100m-leads-playbook` artifact was a wrong-path artifact of the first pass and has been removed.
