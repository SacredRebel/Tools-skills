---
name: seo-ai-search-foundation
description: Build a 30-day SEO and AI-search visibility system from keyword research through money pages, topical clusters, on-page optimization, digital PR, technical checks and AI mention monitoring. Extracted from Matt Kenyon / Surfer Academy's "The Complete SEO & AI SEO Course for 2026" (youtu.be/7DRO4rEIHDk), with the video's product-SEO, analytics and schema gaps repaired.
---

# SEO + AI-search foundation in 30 days

## When to use this

- You have a business website, product catalogue, service offering or content site and need a **demand-capture system**, not random blog publishing.
- You need one workflow that covers traditional Google SEO **and** visibility in AI answers (ChatGPT, Gemini, Perplexity, Copilot, Google AI Overviews / AI Mode).
- You are starting from zero or have scattered content with no keyword-to-money-page architecture.
- Especially useful for e-commerce/product businesses — but read the product-SEO repair step below: the source video barely covers product schema, feeds, product variants, price/availability or Merchant Center.

Not for: enterprise crawl-budget/log-file programs, large migrations, local SEO as the primary subject, paid search, or a promise of meaningful results inside 30 days. The instructor is explicit that 30 days builds the foundation; it is not a ranking guarantee.

## Prerequisites

- Control of the website/CMS and permission to edit templates, navigation, content and structured data.
- A defined business conversion: purchase, quote, lead form, demo, sample request, call or email capture. If none exists, create one before keyword research.
- Google Search Console verified. Add GA4 and/or server-log/referral analytics as well — the video relies on GSC alone and leaves AI-referral measurement incomplete.
- A keyword data source. Free/low-cost path: GSC + Google autocomplete + People Also Ask + Keyword Surfer. Stronger path: Google Keyword Planner, Ahrefs/Semrush, DataForSEO MCP/server-side API, or a catalog SEO skill.
- A writing assistant (Claude or ChatGPT) and a human subject-matter source.
- Screaming Frog SEO Spider for the technical crawl. Official current terms: free crawl up to 500 URLs; paid licence £199/year removes the limit and unlocks saving/configuration/advanced features. The video omits the paid tier.
- Optional: Surfer for keyword validation/clustering/content scoring/internal-link suggestions/AI tracking. Do **not** treat it as mandatory: the course is made by a Surfer employee on Surfer's channel. The catalog alternatives stay available (`seranking-seo-skills`, `agricidaniel-claude-seo`, `illyism-seo-skills`, `zubair-trabzada-dataforseo-claude`, `open-seo`, `frase`, `semrush`, `ahrefs-webmaster-tools`).

## Inputs and outputs

**Input:** business goal, product/service inventory, existing sitemap/URLs, any customer language or sales notes, target country/language, one seed topic.

**Output after 30 days:**
1. a prioritized keyword sheet of 10–15 validated targets;
2. one cluster map tied to a money page;
3. one published or materially improved money page;
4. one supporting mid/top-funnel page or an updated page-two/page-three asset;
5. internal links into and across that cluster;
6. a baseline technical issue list;
7. a baseline AI-visibility log;
8. a repeatable digital-PR/link-earning routine.

**Realistic time:** 8–20 focused hours over the month depending on writing speed and CMS friction. The video's plan is realistic only if scope stays narrow.

## Procedure

### Week 1 — foundation, demand and intent

1. **Write the conversion goal before the SEO goal.** Record the exact action a visitor should take and the pages that can produce it. The instructor's rule: you should have a business goal — more customers, revenue or leads — not an SEO goal. `[00:04:02]`
2. **Inventory money pages.** List product, service, pricing, feature, comparison, category and quote pages that directly convert. Mark whether each exists, is indexable, and has a clear CTA. In the video this is the first priority because every supporting page eventually links back here. `[00:21:55]`
3. **Capture baselines before changing anything.**
   - GSC: export the last 16 months of queries/pages if available; otherwise start the baseline today.
   - GA4/server logs: record organic sessions and current AI-looking referrers (`chatgpt.com`, `perplexity.ai`, `copilot.microsoft.com`, Gemini surfaces where visible).
   - AI visibility: in an incognito window, ask 5–10 buyer-journey questions in ChatGPT and repeat in Perplexity/Gemini where relevant. Use the video's exact test: open a fresh/incognito ChatGPT window and ask something the target audience might ask that is likely to trigger a brand name. Whatever appears is your AI competition. `[00:43:04]`
   - Log: `date, engine, prompt, brand mentioned? position, competitor brands, cited URLs, notes`. Expect variance; run important prompts more than once.
4. **Generate seed keywords using the full video inventory:** `[00:15:02–00:16:37]`
   - GSC query data if the property already has impressions;
   - Google autocomplete;
   - People Also Ask;
   - People Also Search For at the bottom of the SERP;
   - subreddit/customer phrasing;
   - paste your sitemap URL into ChatGPT and ask it to identify content gaps;
   - paste a competitor sitemap and compare what they cover that you do not;
   - use the spoken prompt verbatim, substituting the category:

   ```text
   Give me 30 questions someone would ask before buying your [product category].
   ```

   - optionally install Keyword Surfer and capture volume/CPC/related ideas directly inside Google.
5. **Run the SERP intent test for every serious candidate.** Google the keyword in the target country/device context and inspect the top results. Record dominant intent, page type, format and SERP features: informational, commercial, transactional or navigational; blog, product, category, comparison, tool, video, local pack, AI Overview. Match the format Google already rewards — then beat it. `[00:06:44–00:07:04]`
6. **Validate with the keyword sweet spot.** Keep only keywords with a plausible combination of demand, business fit, focused intent and beatable difficulty. `[00:10:42–00:17:03]` Operational scoring rubric (not in the video; use it to make the framework executable):

   | Field | 0 | 1 | 2 |
   |---|---|---|---|
   | Demand | no evidence | low/long-tail | meaningful or aggregate cluster demand |
   | Business fit | vanity/adjacent | indirect conversion path | direct product/service fit |
   | Intent clarity | mixed/ambiguous | mostly clear | one dominant intent and format |
   | Difficulty inverse | entrenched brands | mixed authority | beatable niche/page-one weakness |

   Prioritize 7–8, test 5–6 selectively, discard or park 0–4. Never treat volume as truth without recording country, device, source and pull date.
7. **Cluster the survivors.** Group terms that are topically related or that Google treats as meaning the same thing. `[00:18:12]` Choose **one** cluster attached to the most important money page. Map it bottom-up:
   - transactional bottom: money page;
   - commercial middle: comparisons, alternatives, best-for-use-case pages;
   - informational top: definitions, how-tos, problems, measurements, buying education.
8. **Use API automation only after understanding the manual logic.** The video's DIY route is to connect an SEO data API to an AI coding tool and pull volume/difficulty/intent; the paid shortcut is a validation UI. `[00:17:27]` If using DataForSEO/GSC MCP or another connector, do not invent missing data. A safe enrichment prompt (operational addition):

   ```text
   Enrich the attached keyword rows for the United States with search volume, keyword difficulty, CPC and dominant intent. Use only returned API data. Preserve the source, country, device, pull date and exact metric definition on every row. If a value is unavailable, write null; do not estimate silently.
   ```

### Week 2 — the money page first

9. **Select the single most important money page.** Write it if absent; materially optimize it if present. Additional money pages remain an ongoing priority, not a one-week sprint. `[00:48:18–00:48:47]`
10. **Research the top five results manually before automating.** Open and read all five. Extract four things exactly as taught: topics all competitors cover (table stakes), what they missed (the opportunity), average length/depth as a benchmark, and unique angles/differentiation. `[00:24:37–00:25:24]` Do this manually for the first few pieces even if you later automate with Surfer, Frase, Ahrefs or an SEO skill.
11. **Build an outline before drafting.** Feed the research notes to Claude or ChatGPT, or use an SEO editor outline. Do not skip the outline. Required outline fields:
    - direct answer near the top;
    - H2s for the principal sub-intents;
    - comparison/table/decision sections where commercial;
    - proof blocks (experience, data, screenshots, customer examples);
    - internal-link targets and anchor phrases;
    - product/service conversion block.
12. **Draft with AI as scaffolding, not as the authority.** Let AI help with structure, basic definitions, research organization and sentence flow. Then add what the video says AI cannot supply: experience, opinion, original data, expert insight, and specific examples. `[00:26:37–00:28:01]`
13. **Add a human-proof layer.** Minimum one per page, preferably three:
    - first-hand test/install/configurator screenshots;
    - original measurements or customer outcomes;
    - named expert quote or interview;
    - downloadable worksheet/template/calculator;
    - real product dimensions, materials, tolerances, certifications or installation constraints;
    - opinionated recommendation with tradeoffs.
14. **Optimize for coverage, not a perfect score.** If using Surfer/Frase/Ahrefs-style scoring, treat it as a relative topical-coverage benchmark. The video says to beat the highest dashboard score; external evidence supports only a weak-to-moderate correlation with rankings, not causation. Do not stuff terms to reach 100. Use the score to find missing subtopics, then add original value the score cannot measure.
15. **Apply the on-page checklist exactly:** `[00:30:37–00:35:09]`
    - title tag: target keyword included, concise/compelling; use <60 characters as a display heuristic, not a law;
    - one clear H1, normally close to the title but not required by Google to be identical;
    - logical H2/H3 hierarchy;
    - short descriptive keyword-rich URL;
    - meta description around 150–160 characters written like ad copy; not a direct ranking factor and Google may rewrite it;
    - contextual body links to related pages and money pages;
    - descriptive image file names, specific alt text, compressed WebP/AVIF, width/height set.
16. **Repair the video's product-SEO omission if this is e-commerce.** Add truthful structured data and product data. For purchasable products, use merchant-listing `Product` markup with `name`, `image`, `description`, `sku`/MPN/GTIN where real, `brand`, `offers.price`, `priceCurrency`, `availability`, shipping/returns where supported, variants where relevant, and reviews/ratings only when genuine and visible. Validate in Google's Rich Results Test. Keep structured data consistent with visible page content. Schema is infrastructure, not a guaranteed AI-citation lever: Ahrefs' matched test of 1,885 pages found no meaningful uplift after schema was added.
17. **For configurable building-material products, make the money page genuinely useful.** Include configuration options, dimensions, materials, finish/color variants, glazing/performance values, lead time, delivery geography, warranty, installation constraints, price or quote logic, comparison downloads, and a visible configure/quote/sample CTA. Thin manufacturer copy will not satisfy commercial intent.

### Week 3 — one funnel, internal links and technical hygiene

18. **Publish one supporting page in the chosen cluster** — or better, update an existing page-two/page-three asset first if one already has impressions. `[00:49:01]` Do not start a second cluster until the first has a coherent bottom/middle/top path.
19. **Link deliberately.** Every supporting piece links contextually to the money page with descriptive anchors, links sideways to sibling cluster pages, and receives a link back where useful. Example pattern: educational guide → comparison page → product/category/quote page. Audit for orphan pages. Automated internal-link tools can suggest links, but review destination and anchor relevance; the video overstates the hands-free nature of Surfer's feature.
20. **Optimize images as accessibility assets first.** Write alt text as if describing the image to someone who cannot see it. Do not repeat generic alt text such as “glitch effect” across images — the instructor calls out exactly that failure on Huntress. `[00:34:52]`
21. **Run a bounded technical crawl.** In Screaming Frog: open the app, use `Mode > Spider`, enter the root URL in `Enter URL to spider`, press `Start`, then review broken links/errors/redirects, page titles/meta, duplicate pages, redirect chains and images missing alt text. The free version crawls up to 500 URLs and cannot save crawls; export reports before closing. `[00:40:07–00:40:35]` Fix what blocks crawling/indexing or users first; do not disappear into a technical rabbit hole before publishing.
22. **Add the technical checks the video does not teach:** XML sitemap present and referenced, robots.txt not blocking important assets, canonicals sane, index/noindex intentional, mobile rendering, HTTPS, redirect consolidation, Core Web Vitals/PageSpeed on key templates. These are baseline maintenance, not a substitute for content.
23. **If there is a physical location, do the local minimum:** claim Google Business Profile, complete every field, earn real reviews and respond to them. `[00:40:37–00:41:05]` This helps map-pack eligibility but does not guarantee placement; Google local results still depend on relevance, distance and prominence.

### Week 4 — citations, digital PR and AI visibility

24. **Be the source.** Publish original data, analysis or resources others cite. Examples in the video: Counter Culture's brewing guidance and Huntress's ransomware research. `[00:36:30]` In a building-materials business, source assets could be measured U-factor/energy-use explainers, real installation tolerance photos, acoustic/thermal test data, configuration cost indexes, regional lead-time data or failure-mode galleries.
25. **Start journalist-query monitoring only after 10–15 strong pieces exist.** Sign up for Source of Sources (free; founded by HARO founder Peter Shankman) and/or Featured.com. Spend 15 minutes/day. Respond only when genuinely qualified; the instructor warns it is a numbers game and frames one hit per 100 submissions as a possible outcome, not an audited personal rate. `[00:37:08–00:37:55]`
26. **Use a tight expert-response format:** one-line credential, direct answer, 1–2 quotable sentences, one concrete example/data point, no sales pitch, relevant link only if asked. Off-topic pitches get you removed from SOS.
27. **Create one linkable asset.** Free tools, calculators, templates and definitive guides attract references. The instructor vibe-coded a fictional inventory calculator in Claude Code in 10 minutes and points to “coffee-to-water ratio calculator” at 500 searches/month, KD 8 as an opportunity. `[00:37:56–00:39:10]` For the building-materials shop, candidate assets:
    - window/door measuring or rough-opening checker;
    - U-value/energy-cost estimator;
    - glazing/configurator price estimator;
    - material comparison worksheet;
    - installation checklist generator;
    - import/shipping/lead-time estimator.
    Have a competent human validate formulas and units before publishing.
28. **Monitor AI visibility on a schedule.** Repeat the incognito prompt log weekly or use an AI tracker. Current Surfer public pages advertise tracking across ChatGPT, Gemini, Perplexity, Google AI Mode and AI Overviews; the video names only ChatGPT/Gemini/Perplexity. Do not treat tracker output as real prompt-volume data — it measures selected prompts, not what all users ask.
29. **Build a mention-gap outreach list.** Identify queries/sources where competitors are cited and you are absent; sort by frequency/importance; decide whether the correct response is outreach, a better first-party resource, a comparison page, or no action. `[00:46:37]`
30. **Be careful with self-authored “best” listicles.** The video says getting into or writing best-of roundups increases AI surfacing. Later evidence makes this dangerous as a blanket tactic. Matt Kenyon's own May 2026 test of 116 brand-authored listicles found only 24.7% produced a win; 38.0% overshadowed the author with a competitor, and 37.3% backfired entirely by omitting the authoring brand while recommending competitors. For small brands, prefer head-to-head comparisons, “alternatives to competitor” pages, first-hand evidence and independent third-party mentions over a self-serving top-10 buffet.
31. **Review the right early signals.** In GSC look for impressions rising even before clicks, new queries appearing, and movement from page five toward page three. In GA4/server logs, look for AI referrers and assisted conversions. In AI logs, look for repeated mention/citation movement across the same prompts. Then plan the next cluster — not a random topic. `[00:49:25–00:49:41]`

## The exact 30-day sequence from the video

| Week | Actions |
|---|---|
| 1 | Set up GSC; choose tools; research 10–15 targets with the sweet-spot framework; analyze intent for the top five using the 30-second SERP test; identify money pages. |
| 2 | Write/publish or optimize the single most important money page; follow research → structure → write → optimize; apply title/meta/headers/internal links/images. |
| 3 | Pick one topical cluster connected to the money page; publish a mid/top-funnel support piece; internal-link it; update existing page-two/three content when faster. |
| 4 | Respond to journalist queries on Source of Sources or Featured.com 15 min/day; check AI visibility manually or with AI Tracker; review GSC early signals; plan the next cluster. |

## Building-materials product SEO application

Use this adaptation when applying the skill to the owner's 3D product shop for European windows, doors and materials:

- **Money-page keyword shapes:** `buy [product] online`, `[product] price`, `[brand/model] dimensions`, `European tilt turn windows`, `[material] exterior door`, `[product] configurator`, `[product] quote`.
- **Commercial investigation shapes:** `best aluminum windows for cold climates`, `tilt turn vs casement windows`, `uPVC vs aluminum windows`, `[manufacturer] alternatives`, `best exterior doors for passive house`.
- **Informational shapes:** `what is a tilt and turn window`, `how to measure a window rough opening`, `U-factor vs SHGC`, `what is an EPD`, `how to choose exterior door threshold`, `triple glazing condensation`.
- **Cluster rule:** each cluster must terminate in a configure/quote/sample/product page. Do not publish generic “what is X” posts with no conversion path.
- **Product truth layer:** dimensions, materials, certifications, test data, install requirements, compatibility, shipping geography, warranty, return policy, lead time and real photos/renders are the differentiators. AI-generated generic copy is precisely what the market already has.
- **Schema/data layer:** Product/Offer/variant/price/availability/returns where truthful; validate. Consider Merchant Center/free listings separately. Do not expect schema alone to produce AI citations.
- **AI visibility targets:** independent comparison articles, trade publications, architecture/construction blogs, supplier directories and practical calculators — not a self-ranked “best windows” listicle as the first move.

## Failure modes and fixes

- **No conversion path** → pause content production; build/define money page and CTA first. Vanity traffic is not pipeline.
- **Targeting head terms because volume looks exciting** → use long-tail, intent-focused terms first; head SERPs are often mixed and entrenched.
- **SERP mismatch** → if page one is tools/videos/product/category pages, do not force a blog post. Build the matching format or choose another keyword.
- **Scattershot clusters** → finish one bottom/middle/top path before starting another; topical authority comes from coherent coverage and internal links.
- **AI slop** → add first-hand data, examples, expert input and opinions. If the page could be written by anyone, it is not a moat.
- **Score worship** → use scores as coverage diagnostics; never stuff every suggested term. Balance optimization with originality and intent.
- **Self-promotional listicle backfire** → use head-to-head and alternatives pages; earn independent mentions; disclose authorship and link competitors honestly if publishing comparisons.
- **Automated internal-link irrelevance** → review every suggested link/anchor; links must help a human navigate.
- **Technical rabbit hole** → fix crawl/index/user-breaking issues, then publish. A perfect audit of a site with no demand capture is wasted effort.
- **Backlinks too early** → create 10–15 valuable assets first; then do journalist queries consistently.
- **Measurement blind spot** → GSC alone cannot explain non-Google AI referrals. Add GA4/server logs/referral reports. As of August 31, 2026 GSC has a Google generative-AI report for AI Overviews/AI Mode, but it still does not measure ChatGPT/Perplexity referrals.
- **AI visibility variance** → the same prompt can produce different brands run to run. Repeat prompts, date the logs, and compare trends rather than single outputs.
- **Product data mismatch** → if schema says price/availability/reviews that visible content does not support, remove or correct it.
- **Local business treated as pure web SEO** → run the GBP/review track in parallel.

## Mistakes to avoid — including the instructor's

1. Do not repeat the video's claim that Perplexity “still leans heavily on Bing's index” as current fact. Perplexity publicly described its own expanded in-house search infrastructure in September 2025; the claim is outdated/overbroad.
2. Do not treat “ChatGPT uses Bing” as a stable sole-source rule. OpenAI documents third-party search providers, with Bing historically important; citation behavior changes.
3. Do not treat content score as proof of ranking. Surfer reports a 0.28 Spearman correlation in its own large study; Ahrefs' smaller independent cross-tool study found weak correlations. Correlation is not causation.
4. Do not assume schema causes AI citations. It can improve machine-readable product/search understanding and rich-result eligibility, but controlled evidence for citation uplift is weak/null.
5. Do not call the meta description a direct ranking factor — the video correctly says it is not. Also remember Google may rewrite titles/snippets and title display is width/device dependent, not a strict 60-character rule.
6. Do not believe auto internal linking is fully hands-free. Current Surfer documentation requires Search Console connection and review/insert workflow; relevance judgment remains yours.
7. Do not omit the cost/limits: Screaming Frog is free only to 500 URLs and restricted in saving/config; Surfer is a paid platform outside the free extension/trials; journalist-query conversion is low.
8. Do not write a vendor-authored “best” list as an automatic AI hack. The instructor's own later experiment shows small brands can end up promoting competitors.
9. Do not treat AI tracker prompts as actual market prompt volume. They are chosen tests/proxies.
10. Do not let the course's breadth hide its shallow spots: product feeds/schema, GA4/server measurement, canonical/redirect/CWV detail, local SEO and implementation-specific CMS steps are mostly absent.

## Evidence base

- Source video: Matt Kenyon / Surfer Academy, “The Complete SEO & AI SEO Course for 2026 (Full Beginner’s Guide)”, April 16, 2026, `https://youtu.be/7DRO4rEIHDk`; forensic extraction and claim grading in `index.html` beside this file.
- Google Search Central/support: title-link guidance; Product structured data; helpful people-first content; Rich Results Test; Search Console generative-AI performance-report documentation.
- Bain/Dynata zero-click survey brief; OpenAI ChatGPT-search launch/help; Perplexity Search API infrastructure/architecture posts.
- Ahrefs: ChatGPT/Google traffic comparison (Feb 11, 2026); 14-billion-page zero-traffic study (Dec 1, 2023); SEO content-score correlation study (May 21, 2025); schema/AI-citation study (May 11, 2026); best-list research (Dec 4, 2025).
- Matt Kenyon, “The Listicle Backfire Study” (May 8, 2026): `https://mattkenyon.net/blog/listicle-backfire-study/`.
- Surfer official pages/docs current as of compile: AI Tracker, Keyword Surfer, Content Score study, automated internal-linking documentation, pricing.
- Screaming Frog official pricing/user guide; Source of Sources official site; Featured.com official site.
- Catalog cross-references: `google-search-console`, `screaming-frog-seo-spider`, `surfer-ai`, `google-business-profile`, `anthropics-claude-code`, `openai-codex`, `chatgpt`, `claude`, `gemini`, `microsoft-copilot`, `perplexity`, `grok`, `seranking-seo-skills`, `skobyn-dataforseo-mcp-server`, `dataforseo-mcp-server-typescript`, `surendranb-google-search-console-mcp`, `aminforou-mcp-gsc`, `agricidaniel-claude-seo`, `open-seo`, `open-seo-mcp-skills`, `semrush`, `ahrefs-webmaster-tools`, `frase`, `pagespeed-insights`, `rich-results-test`, `google-helpful-people-first-content`, `google-write-high-quality-product-reviews`, `zubair-trabzada-dataforseo-claude`.
