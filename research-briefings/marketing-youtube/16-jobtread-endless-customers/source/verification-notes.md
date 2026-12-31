# Verification notes — Ii-ji-2BgRI

Compiled 2026-12-31. No video/audio media downloaded. This file summarizes the external verification behind briefing `marketing-youtube/16-jobtread-endless-customers`; the HTML's §9 and §13 remain the primary evidence-graded record.

## Extraction notes

- Video: `Endless Customers for Home Services | Marcus Sheridan | JobTread Connect 2026`, JobTread channel, uploaded 2026-01-21, duration 54:05 / 3,245 seconds.
- Metadata: direct `yt-dlp --dump-single-json --skip-download`; no media bytes. Retrieval-time public counts in the archived metadata: 1,176 views, 22 likes, 4 comments, 5,820 channel followers.
- Captions: automatic English captions, 1,466 cleaned snippets / about 10,251 words. First caption starts at 6.08s; last ends around 3,230.56s. Corrections are visible inline in the briefing and the underlying caption text is archived unchanged.
- Chapters: 20 metadata chapters, ending at 3,245s. Twenty chapter transcript chunks are archived in `source/chapters/`.
- Visuals: YouTube storyboard MHTML only, no video stream. After black/padding frames were dropped, 323 valid storyboard frames were available; 20 chapter-spanning frames plus a montage are embedded and archived in `source/frames/`.
- Important illegible/uncertain visual items: the slide digits behind the River Pools report price range were illegible, so the caption's `$12 to $160,000` is explicitly not treated as factual. The keynote's PriceGuide customer-count caption (`a,000 customers`) is unresolved, while the later spoken paraphrase says over 100 customers.

## Book, speaker and event verification

- Wiley's page for `Endless Customers` verifies the book as a Wiley publication by Marcus Sheridan, April 2025, 288 pages, positioned as an evolution/successor to `They Ask, You Answer`: https://www.wiley.com/en-us/shop/general-introductory-business-management/endless-customers-a-proven-system-to-build-trust-drive-sales-and-become-the-market-leader-p-9781394282784
- IMPACT/Marcus Sheridan pages repeat the authority claims for `They Ask, You Answer` — BookAuthority “Top 5 Marketing Books of All Time,” Forbes CMO reading list and 100,000+ copies sold. These are creator/publisher/channel-reported accolades, not independent audits:
  - https://www.impactplus.com/awards-recognition-impact
  - https://www.marcussheridan.com/awards-recognition/
- Bob Ruffolo/IMPACT public commentary says `Endless Customers` debuted at #116 on the USA Today bestseller list. This is treated as creator-company-reported, not an independently replicated bestseller audit.
- JobTread's official Connect 2026 schedule confirms the keynote/event context: https://www.jobtread.com/connect/2026/schedule
- JobTread's official press release claims 15,000 contracting companies, approximately 67% customer growth during 2026, and starting the year just over 9,000. This is current company-reported scale, not independent evidence: https://www.jobtread.com/news/jobtread-reaches-15000-contracting-companies-surpassing-its-2026-growth-expectations

## Product/tool verification

- AI Trust Signals official pages confirm Marcus Sheridan and Patrick Moorhead as co-founders, a free scan, monthly tiers shown as $25/$79/$249 at verification time, cancellation framing and the vendor's “10,000+ businesses checked” marketing claim. Scoring methodology was not independently audited:
  - https://aitrustsignals.com/
  - https://aitrustsignals.com/pricing
  - https://aitrustsignals.com/about
- PriceGuide official pages confirm the pricing-estimator product, Solo/Pro tiers, 14-day trial/no-card language, contractor positioning, integrations and Marcus Sheridan/Steve Auchettl co-founder roles. Outcome claims remain vendor-authored:
  - https://priceguide.ai/
  - https://priceguide.ai/pricing/
  - https://priceguide.ai/about-us/
- PriceGuide case-study URLs verified during final link repair:
  - Whyte Mechanical — canonical URL uses the site's misspelled slug `whyte-mchanical-case-study`: https://priceguide.ai/whyte-mchanical-case-study/ — vendor page reports 145 pricing requests in eight weeks, about $400K quoted and $80K–$100K booked.
  - Integrity Home Exteriors — https://priceguide.ai/integrity-home-exteriors-case-study/ — vendor page reports about $300K in 90 days.
  - Build With You Pools — https://priceguide.ai/case-study-build-with-you-pools/ — vendor copy supports 500+ leads and a `$1M–$1.5M pipeline` style claim; it does not independently prove the keynote's stronger `$1.5M in new sales` wording.
  - Case-study index: https://priceguide.ai/case-studies/
- IMPACT's written pricing-page resource confirms the 16-item “perfect pricing page” doctrine exists in written form, with wording/order variations: https://www.impactplus.com/learn/perfect-pricing-page
- IMPACT's assignment-selling guide confirms the definition, the 3 Ws (why it matters, what the assignment is, when it is due), scripts, before/after table and measurement guidance. It is the methodology owner/implementation firm, not independent validation: https://www.impactplus.com/learn/assignment-selling
  - River Pools figures reported there: 250 appointments / 75 pools / 30% close before versus 120 appointments / 95 pools / 79% close after; about 90% of buyers supposedly agreed to assignments; fewer than 5% of skippers became customers.
  - CSI Accounting & Payroll figures reported there: average sale price up 10.19% in year one and 39.7% by year two.

## Search/AI evidence verification

- Adobe Express article — https://www.adobe.com/express/learn/blog/chatgpt-vs-google-search-statistics — establishes the narrower survey context: 24% of surveyed people said they go to ChatGPT first when searching for information. It does not prove “1 in 4 people” generally prefer ChatGPT over Google as their primary means of search. Scripted access often returns 403 bot protection although the article was readable through the research fetch/browser path.
- OpenAI's official launch post verifies ChatGPT's public release date, 2022-11-30: https://openai.com/index/chatgpt/
- Google Search Help verifies the AI local-price-checking feature, its US/signed-in/18+ English availability limits at the time checked, user initiation, business notification/call behavior and opt-out controls: https://support.google.com/websearch/answer/16421135?hl=en
- Google Search Help does not verify a ranking boost for businesses with estimators or a universal “Online estimates” qualification rubric.
- Marcus Sheridan's LinkedIn post with a screenshot and independent contractor-marketing commentary establish that observers saw an “Online estimates” chip/filter. They do not establish it as a ranking factor or universal estimator requirement:
  - https://www.linkedin.com/feed/update/urn:li:activity:7404528629373849600
  - https://www.altavistasp.com/google-online-estimates-filter-for-contractors/
- Gartner's archived official research PDF verifies the original 2022 B2B buyer survey scope: 771 full-time employees at organizations with at least $250M revenue in the US, Canada, UK and Australia; 75% preferred a rep-free experience; 43% of buyers completing digital purchases without rep assistance reported high purchase regret:
  - https://emt.gartnerweb.com/ngw/eventassets/en/conferences/2024/csmus24/documents/csmus24_research_articles_how_to_adapt_sales.pdf
  - retained as `source/gartner-research.pdf`
- The more detailed official Gartner B2B Buying Report PDF verifies the purchase-completion regret comparison in the n=441 completion subset: 43% self-service digital commerce, 26% traditional rep-led, 21% rep-assisted digital commerce:
  - https://emt.gartnerweb.com/ngw/globalassets/en/sales-service/documents/trends/gartner-b2b-buying-report.pdf
  - retained as `source/gartner-b2b-buying-report.pdf`
- Later Gartner press releases/search-visible summaries report 61% rep-free preference in a 2025 release and 67% in a March 2026 release (646 buyers surveyed August–September 2025), while a separate Gartner prediction expects a partial swing back toward human interaction by 2030. Gartner's newsroom blocks scripted access with 403, so these later figures were verified through search-result snippets/secondary visibility rather than retained primary files. They are used only to prevent treating 75% as a timeless universal.

## River Pools / Shasta artifacts

- River Pools' current “Top 4 fiberglass pool problems” article exists: https://www.riverpoolsandspas.com/blog/top-fiberglass-pool-problems-and-solutions
  - The current article is “Top 4,” not necessarily the historical “Top 5” artifact described in the keynote. Analytics and revenue were not audited.
- River Pools' fiberglass/vinyl-liner/concrete comparison article exists: https://www.riverpoolsandspas.com/blog/fiberglass-vs-vinyl-liner-vs-concrete-pools-comparison
- Shasta Pools' current criteria-based best/top pool-builders comparison exists: https://shastapools.com/blog/top-pool-builders-arizona
  - This confirms the artifact class, not the video-era version, search performance, AI citations or causal revenue impact.

## Link/access caveats after final repair

- Invented PriceGuide case-study slugs, the incorrect IMPACT `/blog/perfect-pricing-page` URL, the old River Pools slugs, the incorrect Shasta URL, the wrong Google support answer ID and the dead/misattributed LinkedIn URLs were replaced.
- `https://marcussheridan.com` sometimes closes direct bare-domain HTTPS connections to scripted clients even though browser/curl tests often succeed. To keep the HTML link audit deterministic, the briefing links the stable first-party IMPACT team bio instead; the speaker site remains documented here.
- Adobe returns 403 to many scripted requests despite being readable through browser/research fetch paths; it is classified as bot-blocked, not a dead link.
- LinkedIn visibility can vary by login/region; the direct feed/update URL used here returned a public HTML response during verification.
- PriceGuide occasionally bot-challenges scripted requests; the case-study index and canonical case URLs were reachable during browser/search verification.

## Final validation summary

- Automated structural validation: 93 passed checks, 0 errors, 0 warnings (`source/validation-detail.json`).
- External link audit: 158 unique external hrefs in `index.html`; 157 returned 2xx/3xx; 0 client errors; 0 server errors; 0 exceptions. The single non-2xx/3xx result is Adobe's documented 403 bot block (`source/linkcheck.json`).
- Transcript completeness: all 1,466 raw caption snippets are represented after visible-correction normalization.
- Render smoke test: headless Chrome produced a 52-page PDF (about 2.54 MB) with readable text and correct embedded storyboard imagery in the extraction cache.
- Media bytes remain zero.

## Catalog cross-reference

Catalog checked at `tools-skills/catalog/tools.json` on 2026-12-31: 3,861 entries. Direct hit: `chatgpt`. Adjacent implementation hits include `google-search-console`, `google-business-profile`, `google-keyword-planner`, `hubspot-ai`, `zapier`, `liangdabiao-geo-content-optimizer-skill`, `agricidaniel-claude-seo` and `surendranb-google-search-console-mcp`. No direct entries were found for JobTread, AI Trust Signals, PriceGuide, River Pools, Shasta Pools, They Ask You Answer or Endless Customers. This was lookup only; nothing was installed, purchased or authorized.
