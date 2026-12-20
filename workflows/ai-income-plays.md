# AI income plays: what the 25-briefing evidence actually supports

For the owner and agents. This is the mined consensus of `research-briefings/ai-monetization/` — 25 video briefings about making money with AI (Martell, Gadzhi, Jordan Welch, Nate Herk, Leon, Koerner×Denk, Dunn, Dang, Mr Web and others). Nothing here is an income promise: every revenue figure in the source videos is self-reported, most videos are themselves funnels, and the collection documents one outright scam. What the evidence *does* support is a small set of replicable skeletons — the plays below — because independent creators converged on them and the briefings graded their mechanics sound even where the money claims were not.

**How to read the grades:** each play carries the verdict the evidence supports, not the verdict the videos sell. Catalog ids in `backticks` resolve in `catalog/tools.json`.

## The funnel anatomy first — read this before any play

The collection's most transferable lesson is meta: almost every video is the top of someone's funnel. The recurring inventory, documented across the briefings: platform partnership or sponsorship (OpenAI, Hostinger, beehiiv), the creator's own tool (Inkome, PDF Trend Lab), coaching programs and paid Skool communities, affiliate codes, webinar funnels — and in one case a literal scam (the MEV trading-bot video, which fails every legitimacy check by design). Practical consequence: **extract the mechanics, never the margins.** When a video's income claim is unverifiable, the play can still be sound — judge the play on whether a stranger could execute it, not on the creator's screenshot.

## Play 1 — First AI-automation client: freelancer before agency

The strongest consensus in the collection (5+ independent creators). Evidence: `research-briefings/ai-monetization/first-ai-client-nate-herk.html`, `first-ai-automation-client-nate-herk.html`, `one-ai-employee-automate.html`, `ai-consulting-course-dunn.html`.

The skeleton:
1. **Pick one niche and one painful problem** — not "AI for everyone". The evidence favors trades and local services where a missed call is measurable money (the Automate AI Consulting briefing: the plumber's missed-call arithmetic is the pricing lesson of the whole collection).
2. **Build one system, sell it down the industry** — one inbound-call agent or one workflow, productized, at serious prices ($5K-class positioning; the $300 price tag "is what tells them it isn't serious"). Voice-agent tooling: `vapiai-mcp-server`, `bland-send-call-docs`, `retell-voice-api` over `twilio-labs-mcp`; workflow spine: `n8n-io-n8n`.
3. **Warm contacts first, not cold outreach** — Herk's three contact lists, transparency about being new, ACA framing. The collection's most honest data point: 250 cold emails produced exactly one reply — "please stop emailing me."
4. **Discovery call → overdeliver → document → repeat.** The documentation becomes the case study that sells the next one. Only after repetition does the freelancer become a consultant, then an agency.

Tools the evidence actually uses: `n8n-io-n8n` for the workflows, `calendly` for the funnel's call booking, `skool` communities as both learning source and client habitat, `chatbase` or `tidio` where the productized system is a support bot trained on the client's own documents.

## Play 2 — The paid AI audit: sell clarity, not automation

Dunn's inversion (`ai-consulting-course-dunn.html`): the automation-agency niche is crowded and developer-heavy, while diagnosis is scarce. The audit is a *paid* deliverable — diagnose which problems AI could solve, interview leadership and end-users (the gap between them "is where the money is"), prescribe, then hand implementation to a partner network or convert into your own implementation and maintenance contracts. Hunt broken stuff, not the client's vision.

Honest grading from the briefing: the method is standard organizational-discovery practice correctly stated — and the 2-hour free course is itself a lead magnet for Dunn's paid program, which is the funnel anatomy again, not a reason the play is wrong.

## Play 3 — Demand-validated PDF guides

Evidence: `claude-50k-pdf-guides-leon.html`, `claude-ai-pdf-guides-leon.html`, cross-graded in `ai-side-hustle-deal-gates-swadia.html`.

The skeleton: `pdf-trend-lab` surfaces real-time searched problems with demand scores (the evidence treats scores around 70+ as the creator's own green-light threshold) → Claude writes the guide → host on Shopify or `stan-store` → distribute via organic X threads or paid YouTube-influencer sponsorships priced by subscriber tier.

The honest verdict embedded in the collection: this clears **demand** partially (Trend Lab scores are a real demand gate) and **access** strongly — but it lacks **edge**: an AI-written guide is exactly what every other buyer of the same tool can produce. Treat it as a low-ticket volume experiment, not a moat. The $50k/$130k headline numbers are dashboard screenshots — unverifiable, and revenue rather than profit.

## Play 4 — Audience-first digital products

Evidence: `simplest-ai-money-frost.html`. The inversion of play 3: instead of finding demand then building an audience, match the product to an audience that already exists. `inkome` scans a YouTube channel's videos and comments, surfaces what viewers already ask for, then builds product, sales page and checkout. The briefing's grading: the audience-match principle is the piece most AI-money videos gloss over — but Inkome is the creator's own tool, so the video is a product demo wearing a tutorial's clothes.

Adjacent: `skool` for paid-community monetization (the niche's convergence point — most automation-agency educators run one) and `gumroad`/`stan-store` for checkout-light selling.

## Play 5 — Newsletter as a data asset + MCP analytics loop

Evidence: `claude-mcp-newsletter-money-koerner-denk.html` — the collection's only specimen of a genuine operator showing working systems (properly disclosed triple alignment: sponsor, investor, CEO guest). The replicable substance: `beehiiv` accumulates per-post A/B-test history; the `beehiiv-mcp` server lets an agent mine that history and derive what statistically wins for *your* list (the demo: a subject-line skill trained on 130 posts, with documented patterns like word-count vs open rate). Plus scheduled agent jobs: sponsor reports, advertiser lead-finding. The play is slow — it compounds with list size — but it is the only play in the collection where the AI leverage is on *your own accumulating data* rather than on commodity generation.

## Play 6 — Lead-generation infrastructure as a service

Evidence: `ai-lead-gen-buyers-mrweb.html` (the collection's most honest tutorial: zero income claims, disclosed affiliates), `ai-lead-gen-delivery-menake.html`, `linkedin-ai-agent-dawood.html`.

The buildable skeleton: Claude writes the landing page → `genzform` runs the intent-filtering quiz (urgency scoring, smart routing) → Hostinger deploys it (`hostinger-mcp` lets an agent manage the hosting directly; the evidence cites $3.59/mo for up to 50 client sites, making per-client hosting near-free). For outbound-driven variants: `apollo-io` or `clay` for list building and enrichment, `instantly-mcp` for sending.

The briefing's own caution stands: an urgency-scoring form is a filter, not a buyer-detector — "ONLY gets buyers" overpromises what a dropdown can know. Sell clients the system honestly: better-qualified leads, not clairvoyance.

## Anti-plays — what the evidence downgrades

- **Faceless AI-influencer / Higgsfield UGC income** (`higgsfield-10k-month-gadzhi.html`, `lazy-ai-influencer-tilbury.html`): the math deconstructs badly — output is commodity, platforms actively down-rank synthetic slop, and the creators' income is the *course about* the play, not the play. Clipping-for-income is more legitimate but modest: see `workflows/clipping-campaigns-and-ugc-income.md` for the honest version.
- **AI trading bots** (`quit-job-ai-trading-bot-bridges.html`): the collection's graded-worst claims; one specimen in the folder is a literal MEV-bot scam dissected as a scam. Nothing here supports trading bots as income.
- **"One weird trick" prompt products**: anything whose edge is a prompt anyone can type has no edge — the collection says so in its own cross-grading.

## Cross-cutting stack — the tools the evidence converges on

| Job | Pick | Evidence notes |
|---|---|---|
| Workflow automation spine | `n8n-io-n8n` | The most-cited infrastructure across the collection |
| Client sites and landing pages | `hostinger-mcp` + Claude | Cheapest per-client hosting in the evidence; agent-manageable |
| Qualifying intake | `genzform` | Quiz/scoring forms beat static contact forms for lead-gen plays |
| Support-bot product | `chatbase` / `tidio` | Train on the client's own docs; setup discipline is the deliverable |
| Voice agents | `vapiai-mcp-server` / `bland-send-call-docs` / `retell-voice-api` | The "one AI employee" pattern is inbound-call answering for trades |
| Outreach data | `apollo-io` / `clay` | List building and enrichment; `instantly-mcp` for sending |
| Creator checkout | `stan-store` / `gumroad` / `skool` | By model: products, community or link-in-bio store |
| Newsletter | `beehiiv` + `beehiiv-mcp` | The only data-compounding play in the evidence |
| Video/audio editing | `descript` | Transcript-based repurposing; long-form to clips |
| Scheduling the close | `calendly` | Standard two-door funnels end in a booked call |

**Watch out:** briefings are evidence about what creators *say*, not what buyers *pay*. Before committing money to any play, test the smallest version: one warm outreach, one productized system, one demand score — the evidence consistently shows the first rep costing more effort than the videos admit, and paying more than the skeptics expect.
