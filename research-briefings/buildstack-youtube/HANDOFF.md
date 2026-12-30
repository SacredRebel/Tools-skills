# BUILDSTACK-YOUTUBE — deep forensic learning documents

**Campaign started:** 2026-12-29 · **STATUS: COMPLETE — all 20 videos extracted, documented and pushed** · **Owner directive:** deep forensic learning documents for LLMs — summary, full step-by-step method with timestamps, every tool/setting/formula/prompt verbatim, mistakes to avoid, reusable SKILL.md, blueprint "how we apply this". Push after each video.

**Application targets (the blueprint areas):**
1. LA lot search and zoning maps
2. 3D concept houses
3. Floor plans
4. Estimates from house plans
5. 3D product shop with dropshipped European building materials
6. Investor numbers

## Status board

| # | Video | Duration | Status | Folder | Pushed |
|---|---|---|---|---|---|
| 1 | Claude Code full course — JS Mastery | 2h14 | ✅ complete | `01-claude-code-full-course-jsmastery/` | ✅ 9d07514 |
| 2 | Construction quantity take-offs complete guide | 3h32 | ✅ complete | `02-quantity-takeoffs-complete-guide/` | ✅ this commit |
| 3 | Build an AI estimator in Claude, takeoff to bid | 14m | ✅ complete | `03-ai-estimator-claude-takeoff-to-bid/` | ✅ 6496a2b |
| 4 | Claude runs a full architecture project in Revit | 21m | ✅ complete | `04-claude-revit-architecture-project/` | ✅ this commit |
| 5 | Model a full house in Bonsai BIM from scratch | 1h26 | ✅ complete | `05-bonsai-bim-full-house/` | ✅ this commit |
| 6 | Real estate development financial model in Excel | 2h29 | ✅ complete | `06-real-estate-dev-financial-model-excel/` | ✅ this commit |
| 7 | QGIS mapping full course | 4h36 | ✅ complete | `07-qgis-mapping-full-course/` | ✅ this commit |
| 8 | 3D product configurator, React Three Fiber | 51m | ✅ complete | `08-react-three-fiber-3d-product-configurator/` | ✅ this commit |
| 9 | High ticket dropshipping with AI, full course | 6h19 | ✅ complete | `09-high-ticket-dropshipping-ai-course/` | ✅ this commit |
| 10 | Learn RAG from scratch | 2h33 | ✅ complete | `10-learn-rag-from-scratch/` | ✅ 90e2257 |
| 11 | Property development due diligence checklist | 48m | ✅ complete | `11-property-dev-due-diligence-checklist/` | ✅ 4c81854 |
| 12 | How to conduct a feasibility study | 32m | ✅ complete | `12-feasibility-study-how-to/` | ✅ d8cdf2e |
| 13 | How to read commercial construction plans | 37m | ✅ complete | `13-reading-commercial-construction-plans/` | ✅ a16953f |
| 14 | Floor plan design tutorial by an architect | 9m | ✅ complete | `14-floor-plan-design-tutorial-30x40/` | ✅ 2888fd5 |
| 15 | Building on a slope | 21m | ✅ complete | `15-building-on-a-slope/` | ✅ 7cca7db |
| 16 | Blender for architects, full course | 3h38 | ✅ complete | `16-blender-for-architects-course/` | ✅ d938621 |
| 17 | Blender exterior rendering masterclass | 2h48 | ✅ complete | `17-blender-exterior-rendering-masterclass/` | ✅ this commit |
| 18 | ComfyUI renders for architects | 10m | ✅ complete | `18-comfyui-renders-for-architects/` | ✅ this commit |
| 19 | Complete SEO and AI SEO course 2026 | 51m | ✅ complete | `19-seo-complete-course-matt-kenyon/` | ✅ this commit |
| 20 | Construction project management, complete guide | 8h58 | ✅ complete | `20-construction-project-management-guide/` | ✅ this commit |

## Top lessons across the series

**From 01 — Claude Code full course:**
1. "The cheapest place to fix a wrong decision is in the plan, not after the code is written" — plan mode with markdown editing before any schema/auth/migration work
2. Verify-before-fix security triage: scanner finds → agent verifies against library source without modifying → human decides. Two independent systems, human in the middle
3. Context rot is continuous from ~50k tokens, not a cliff — /clear between unrelated tasks; subagents are for context isolation, never persona role-play
4. Env-file loading is runtime-dependent — the four-rule deny baseline `Read/Edit(.env)` + `Read/Edit(.env.*)` belongs in every repo we run agents in
5. Skills routing rule: fact → CLAUDE.md, process → skill, one-off → just ask; free verified nine-skill chain at `npx skills add jsmastery-pro/skills -a claude-code`

**From 02 — quantity takeoffs:**
1. Measurement-first: convert design evidence into an auditable quantity register BEFORE pricing, scheduling or procurement — the register is the asset
2. The course's own earthworks numbers don't reconcile (1,636+316+200=2,152 vs claimed 2,245) — proof that even instructors' arithmetic must be recomputed, never transcribed
3. Major editorial fault exposed: architecture section repeats ~24 min inside MEP chapters (97.4% token similarity) — corrected map in the doc
4. Bluebeam Revu 20 is end-of-life 2026-12-31 — new adoption should evaluate Revu 21 or alternatives
5. Quantities derive from the same geometry we already model — the villa pipeline can generate registers directly

**From 03 — AI estimator:**
1. Build the front door before the task library — a routing orchestrator prevents skill sprawl
2. Keep company truth outside skills: templates, cost data, vendor history live in a living AI Context folder, not copied into prompts
3. Never let AI silently complete commercial unknowns — missing rates/quotes become explicit exceptions or stops: "list who is outstanding and stop; never rebuild a bidder's price from memory"
4. The winning pattern isn't "AI guesses the bid" — it's AI making a controlled estimator workflow faster and harder to leak scope through, while humans own measurement, rate judgment, margin, submission
5. Bid levelling discipline: normalize scope deviations explicitly (Gatekeeper's 2.1m vs specified 2.4m palisade = +$23,100 adjustment) before comparing prices

**From 04 — Claude+Revit:**
1. ⚠️ SECURITY: the popular Revit MCP bridge binds port 8080 on ALL interfaces with unauthenticated raw TCP + dynamic C# execution — effectively RCE inside your BIM process. Never expose it; prefer approval-gated bridge patterns (AEC Model Bridge) but verify maturity first
2. Transaction state is the central Revit boundary: active-view switching and stair creation fail inside open transactions; one dialog cancel rolls back a whole run
3. Numeric/API success is not design truth: zero clashes coexisted with chairs facing away from tables — human visual QA stays mandatory
4. Production deliverables as validation probes: color plans exposed room-area corruption, X-ray views exposed floating geometry — use the output to test the model
5. Agentic BIM reliability = operating discipline: stop after attempt budget, small transactions, rollback-test uncertain operations, fresh-session blind checks

**From 05 — Bonsai BIM full house:**
1. IFC/BIM quality is semantic discipline — classes, types, containers, elevations — not merely clean geometry
2. The `.ifc` file is the source of truth; `.blend` is not authoritative
3. Copy/duplicate operations are drafts: audit spatial container, elevation, type independence and quantities after every one
4. Excavations and openings should remain editable IFC void/feature subtractions — insertion ghosts and visual gaps are not proof
5. Quantity output is not evidence by itself — gross/net anomalies require independent calculation before estimating

**From 07 — QGIS full course:**
1. Project CRS is display-only — reproject layers into a metric CRS (UTM zone of the longitude) before buffering or measuring anything; degree-based buffers are silently garbage
2. Never choropleth raw counts — normalize per area/capita first; an unnormalized choropleth is mostly a map of polygon size
3. Design attribute forms before digitizing — Value Map dropdowns + not-null constraints make bad data structurally impossible
4. Small queries in QuickOSM/Overpass, bulk in extracts (GeoFabrik daily shapefiles) — large ad-hoc Overpass queries throttle/fail
5. Circular buffers overestimate access; dissolve before sampling — network isochrones (ORS/Valhalla) are the defensible catchment

**From 06 — development financial model:**
1. The instructor's permanent-loan payoff clock is wrong — subtracts total project month from the 360-month term though the loan starts after construction; corrected: `permanent_term - MAX(0, month - construction_term)` (~$5,928 error on the tutorial example)
2. Growth exponent hard-coded to 12-month construction — the skill supplies the dynamic month-based replacement
3. Structure that transfers: inputs → total project cost → lender-recognized direct cost → equity gap → monthly construction spend → operations → refinance/disposition → dated cash flows → returns
4. Interest reserve is an early-screening approximation only — build a true draw schedule for material projects
5. Auto-caption arithmetic can be impossible on its face (balance 958,530 on a positive-amortizing $520K loan) — recompute everything, transcript is not arithmetic evidence

**From 09 — high-ticket dropshipping:**
1. The 3-tier priority cascade: high/medium/low-priority Shopping campaigns + negative-keyword sculpting — counter-intuitively low priority = bottom funnel = highest intent = highest bids
2. Custom-label price bucketing: feed rules tag products into price bands so bids scale with item economics — dimes on $500 items, dollars on $5k+ items
3. Bottom-funnel-first entry: model-specific keywords (10–90 searches/mo) where the customer needs no persuasion — compete on ranking, not selling
4. ⚠️ The course demonstrates generating FAKE 5-star reviews with ChatGPT on camera — documented and rejected: illegal (FTC 16 CFR 465 / EU UCPD) and the #1 Merchant-Center suspension trigger
5. EU adaptation is load-bearing: MAP/minimum-price enforcement is ILLEGAL under EU competition law — for the EU materials shop, margin defense must come from the configurator moat (made-to-measure defeats price comparison), not contractual price floors

**From 08 — R3F product configurator:**
1. DOM UI cannot live inside the R3F Canvas — put a shared state provider above both Canvas and configurator
2. gltfjsx turns a monolithic glTF into addressable mesh nodes, making variant toggles simple `visible` state — exactly how our window/door configurators should swap options
3. Texture tiling requires repeat AND wrapping applied consistently to every active PBR map
4. Color swatches conflict with diffuse texture maps — disable `map` or design around texture×color multiplication
5. Version-locked tutorials: use exact commit/lockfile for learning, then consciously port to the modern line for production (video stack is React 18/fiber 8; current is React 19/fiber 9)

**From 10 — RAG from scratch:**
1. Structured-output extraction failures are silent and deadly: the course's own inverted date filter (before-2024) is the most valuable accidental lesson — always validate structured outputs against ground truth
2. CRAG logging inaccuracy proven from captured outputs: docs graded relevant yet forced down web-search path — log statements are not ground truth, captured outputs are
3. Dead code in tutorial notebooks is common (RAPTOR splitting cell never executes — tree built on whole documents) — read execution traces, not just code
4. RAPTOR recursion stops before cap: 7 clusters then 1 at level 2 despite n_levels=3 — verify recursion guards before trusting depth claims
5. The course teaches progressive retrieval architectures: naive → multi-query → RAG-fusion → decomposition → step-back → HyDE → routing → CRAG → adaptive — match technique complexity to failure modes, not fashion

**From 11 — due diligence checklist:**
1. Due diligence is ordered risk elimination: cheap fatal tests first, expensive expert work only after earlier gates pass
2. Product-market fit precedes design: bedroom count, configuration, rent and end value must be validated with agents and comparable evidence before drawing anything
3. Transport, schools and shopping are exit-risk insurance: rentability is the fallback when sale demand weakens
4. Land price is residual: the market sets end value — overpaying for land cannot be fixed by wishing for a higher sale price (video example: $600k ask vs $480k supportable)
5. The method outlived the websites: 2015 Australian tool list mostly dead/absorbed — LA execution uses ZIMAS/county GIS/EPIC-LA, Regrid, Census/ACS, OSM/Valhalla instead

**From 12 — feasibility study (Rayon spatial test-fit):**
1. Scale is the first feasibility metric: wrong base geometry creates false precision everywhere downstream
2. Feasibility is comparative: one polished scheme is not analysis — you need competing test-fit options
3. Geometry and numbers must remain linked through reproducible/smart schedules, not hand-transcribed
4. Custom properties (rent, capacity, ROI) are assumptions until externally evidenced
5. A persuasive live report is communication, not proof sufficient for capital commitment — the video is spatial feasibility only, NOT investment feasibility (no market/cost/finance/NOI analysis)

**From 13 — reading construction plans:**
1. Plan reading is cross-reference resolution, not symbol memorization: every keynote, wall-type letter, detail bubble and schedule code must be chased to its defining sheet
2. Never read only the proposed floor plan: demolition, keynotes, hidden slab work and protection/removal scope often carry the cost
3. Wall types, schedules and details control truth: the floor plan is a map; assemblies, openings, finishes live elsewhere
4. RCP is not electrical: ceiling, mechanical and electrical coordination are separate interacting layers
5. Scale is the missing gate: the video omits it entirely — no modeling, measuring or estimating should proceed until scale/revision evidence is frozen and proven

**From 15 — building on a slope:**
1. Sloping sites are slow end-to-end — planning, design, consent/permitting, engineering and construction — not merely during earthworks
2. Hillside due diligence before purchase or design lock-in: walk/mark the site, obtain topo + geotech, involve builder/designer/engineer early
3. Cut/fill balance is the central hillside economic tradeoff: excessive cut creates retaining cost, excessive fill creates impractical elevated structures
4. Water and access control determine whether slope construction proceeds at all: drainage, silt control, staged pours, delivery zones, cranage
5. LA overlay (external, not from video): hillside trigger at 33.3% slope, LADBS grading/geotech regime, seismic load-path questions — never extend NZ practice into unsupported seismic claims

**From 14 — floor plan design (30X40 Workshop):**
1. The cheapest floor-plan mistake is designing before constraints exist: legal envelope, site forces, program and budget are hard inputs
2. Room sizes are references, not puzzle pieces: exact-size collages produce spatial messes — ordering, light, movement, adjacency first
3. Premature precision is a design failure mode: doors/windows stay unresolved until circulation and massing are stable
4. A grid is a scaffold, not a cage: 4ft x 8ft material module + scale ladder expose bad moves cheaply; break the grid deliberately
5. Plan truth requires section: test tall spaces and bulk with crude massing; loop circular: sketch -> block digitally -> print -> sketch over

**From 16 — Blender for architects:**
1. Extrude Manifold + withheld faces = boolean-free openings: cheap, robust, agent-reproducible via Blender MCP servers
2. Ctrl+A Apply Scale is an invariant, not a tip: edit-mode measurements read raw mesh and silently lie until applied — enforce as scripted check
3. Esc mid-extrude leaves ghost geometry: the move cancels but the duplicate stays — undo instantly or Merge by Distance
4. Blender is not parametric: F9 covers only the last operation — exact input first time or delete and recreate
5. Version-pinning is fleet doctrine: Python API breaks addons between minor versions (Line Art broke 5.1, fixed 5.2; Collada dead 5.0+) — keep versions side by side. Freeform vs BIM: this course is the massing companion to video 05's semantic modeling

**From 18 — ComfyUI for architects:**
1. Node signatures fingerprint workflows better than narrators: the Flux Kontext chain identifies the editing model with certainty even though the instructor never names it
2. Kontext is the massing->render bridge: clay export in, photoreal styled render out, geometry preserved, styles iterated by prompt alone (cfg 1.0/steps 20/euler/guidance ~2.5)
3. Don't hand-build what ships as a template: Workflow -> Browse Templates -> Flux.1 Kontext Dev is the identical graph in one click
4. Even specialist educators mis-explain their tools: the instructor's central node explanation contradicts documented behavior — verify semantics against docs before re-teaching
5. Execution realities never mentioned: output ~1.3MP without upscale stage; pin seeds once client picks a direction; dev weights are NON-COMMERCIAL — client-invoiced pitches need BFL license or pro/max API

**From 17 — Blender exterior rendering masterclass:**
1. Box projection fed by Generated/Object coordinates eliminates most manual UV work for static archviz shells — audit per-object, fall back when stretching appears
2. Physically accurate GPS/north solar orientation is a client-trust requirement, not cosmetic polish — for investor materials it is the difference between illustration and evidence
3. Heavy scenes stay workable through continuous economy: collection instances, camera culling, bounds display — performance managed at every step, not fixed once
4. Glass is a mirror before it is a window: reflection vegetation behind camera plus interior cues make facades read as occupied buildings
5. Post-production masks must export under Standard view transform — AgX/Filmic silently corrupt whites to gray; grading chain non-destructive because fresh-eyes review is part of the method

**From 20 — construction project management:**
1. Every risk response, variation and quality task is just a project task — owner, deadline, budget, completion criteria — or it is worthless planning theatre
2. The feedback loop is the product: baselines mean nothing without measuring actuals — "bad news isn't always a problem; bad news delivered late is"; catch the blowout at 5-10% of work, not 80%
3. Align price to contract terms; qualify rather than price risk: exclusions cost nothing, contingencies cost you the job
4. Back-to-back risk transfer before signing the head contract; never do additional work without a written approved variation — once work is done, negotiating power is gone
5. Schedule implementation is the step everybody ignores: the Gantt only has value when decomposed into look-aheads and weekly to-do lists — schedule as guide, not bible

**From 19 — SEO + AI SEO course:**
1. Google dwarfs AI search 190x on referrals — AI SEO is additive, not a replacement; fundamentals first
2. Content Score is a coverage diagnostic, not causal proof: Surfer's own correlation is ~0.28, cross-tool correlations weak
3. The write-your-own-listicle tactic backfires: instructor's own later study shows 24.7% wins / 38% overshadowed / 37.3% backfires — anti-played in the doc
4. Schema aids machine readability but is not a proven AI-citation hack: controlled Ahrefs evidence weak/null
5. GSC now has a generative-AI report for AI Overviews but still no ChatGPT/Perplexity referrer data — measurement nuance matters

## What to use first
- **Right now:** `01/SKILL.md` — adopt the agentic-engineering workflow in every repo we run agents in (starting with the deny-listed secrets baseline). The checkout architecture (webhook-only fulfillment, idempotency keys) is the reference for the 3D product shop.

## Bandwidth ledger
*(per-video acquisition bytes — media bytes always zero)*

| # | bytes |
|---|---|
| 1 | 2,818,419 |
| 2 | ~4,906,106 |
| 3 | 762,570 |
| 4 | 569,469 |
| 5 | 2,721,707 |
| 6 | 4,724,866 |
| 7 | 9,648,431 |
| 8 | 894,956 |
| 9 | 10,301,267 |
| 10 | 9,963,115 |
| 11 | 2,043,847 |
| 12 | 1,318,337 |
| 13 | 454,835 |
| 14 | 414,624 |
| 15 | 1,741,554 |
| 16 | 5,853,982 |
| 17 | 5,583,467 |
| 18 | 546,693 |
| 19 | 1,271,116 |
| 20 | 14,708,757 |

## Notes for the next agent
- Worker spec: `C:\AI-Work\Sacred-Rebel Ai\scripts\briefing\buildstack-worker-instructions.md`
- Per-video folders: `NN-slug/` containing `index.html` + `SKILL.md` + `source/`
- Extraction cache: `C:\AI-Work\Sacred-Rebel Ai\crv-out\yt-<VID>\` (reusable across restarts)
- Push after EACH video — never batch two videos into one commit
- Dup-check before starting any video: `grep -rl "<VID>" "Tools & Skills/"` and this folder
