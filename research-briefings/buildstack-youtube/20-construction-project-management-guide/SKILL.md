---
name: construction-project-management-operating-system
description: Run a construction project profitably from tender to handover using Tim Fairley's two-phase control-loop system — bottom-up estimating, six-step scheduling with implementation, contract risk transfer, ITP-based quality, and weekly project-controls feedback. Use when preparing construction bids, planning delivery of a build, setting up cost/schedule/quality tracking, rescuing a project that is drifting, or building estimating/scheduling templates. Distilled from the 8h57m course "The COMPLETE Guide to Construction Project Management" (youtu.be/wFGouP9ubcg).
---

# Construction Project Management Operating System

The whole method is one loop. **Phase 1: secure a contract you can make money on.** **Phase 2: deliver it profitably** by repeating — plan baselines → execute → measure actuals → compare to baseline → forecast completion → correct → close out. Estimating sets the cost baseline, scheduling the time baseline, contracts the risk baseline, quality the acceptance baseline; project controls is the feedback mechanism. The doctrine that matters most: **"bad news isn't always a problem — bad news delivered late is."** With functioning controls you spot a blowout at 5–10% of the work; without them you find it at 80%.

## When to use

- Pricing or reviewing a construction bid/estimate (any size, house to civil works)
- Turning a signed contract into an executable delivery plan
- Setting up cost codes, schedule tracking, quality records or a site diary on a live project
- Diagnosing why a project is leaking margin (estimating miss vs productivity vs scope creep vs subcontractor failure)
- Building reusable estimating/scheduling/QA templates for a construction or property-development business

## Prerequisites

- Project documents: drawings, specification, draft contract, any client program or milestone requirements
- A spreadsheet tool (Excel/LibreOffice/Google Sheets all sufficient — the source course uses Excel + Smartsheet; nothing in the method requires enterprise software)
- Your own historical productivity and rate data where available; supplier/subcontractor quotes where not
- For US use: re-localize the statutory artifacts — the course is Australian-context (SWMS, superannuation, AS/NZS standards, bank guarantees/retention). The methods transfer; the compliance artifacts do not.

## Phase A — Win the right contract

### Step 1 · Bid/no-bid and document review
1. Read the draft contract BEFORE pricing. List every clause you cannot accept as written — that is your **departures list**.
2. Extract the scope completely: what is included, what is excluded, what is ambiguous. Ambiguity is risk — decide now whether you price it or qualify it.

### Step 2 · Build the bottom-up estimate
1. **WBS first.** Decompose the project into work packages/activities. The WBS is the skeleton everything else hangs on — cost codes, schedule activities, quality ITPs. Never skip it.
2. **Quantities per activity** from the drawings/model, each with a visible formula and source.
3. **Direct costs per activity:**
   - Labour: `unit labour cost = (crew-hours per shift × on-costed rate) ÷ daily output`
     - `on-costed rate = base hourly rate × (1 + on-cost %)`, on-costs typically **25–40%** (superannuation/payroll taxes, workers comp, leave, allowances). Example: $50/h × 1.30 = $65/h.
     - Worked example: trenching crew 30 crew-hours/shift at $65/h advancing 50 m/day → `(30 × 65) ÷ 50 = $39/m`.
     - **Use daily, not hourly, productivities** — hourly rates pretend non-productive time does not exist.
   - Plant: hired plant at the hire rate (check wet/dry hire terms); owned plant must still be charged — `depreciation = (capital cost − final sale price) ÷ asset lifetime` plus financing, servicing, fuel. **Allocate plant for the full shift** when it drives the activity, even if used half the time.
   - Materials: quantities × rates + freight + wastage.
   - Subcontract packages: write the scope of works with explicit inclusions/exclusions; **do your own quantity takeoff of their work**; get **3–6 quotes**; gap-analyze exclusions; first-principles check big packages; **take the middle price, not the cheapest**.
4. **Indirect costs (prelims)** — the costs not on any drawing. First establish program duration, because most prelims are time-driven (a 40-week vs 30-week program moves time-driven prelims ~33%):
   - supervision/management salaries (on-costed) × duration
   - site establishment & facilities (compound, offices, toilets, crib rooms, fencing, security)
   - temporary works SHARED across trades (task-specific temporary works belong in that task's direct cost instead)
   - utilities, consumables, waste disposal
   - permits, insurances, compliance, financing of security/retention
   - mobilization/demobilization (one-off, priced like a direct cost)
   - Have someone who has delivered this exact project type review the list — prelims are invisible on drawings, so experience is the detection system.
5. **Overhead recovery:** `markup = annual corporate overhead ÷ annual revenue` (video example: $2M ÷ $20M = 10% on all revenue).
6. **Profit is a separate, explicit business decision** — never blend it into cost. Drivers: how much you want the work, market competitiveness, risk carried, backlog. Doctrine: "what is the maximum we can bill and still secure the work?" High-risk work demands higher margin.

### Step 3 · Risk strategy — qualify rather than price
- Best risk treatment in estimating is **exclusions and qualifications**, not contingency padding: a priced risk makes you uncompetitive; a clear exclusion costs nothing.
- Where risk must be carried, add explicit, visible contingency (video example band 5–10%), never hidden padding scattered through rates.
- Watch the named estimating risks: material/supplier price escalation between quote and contract (~70% of project cost is typically outsourced); productivity overestimation; subcontractor insolvency; latent site conditions (rock, groundwater, contamination); incomplete design.

### Step 4 · Review the estimate (non-negotiable loop)
1. **80/20 detailed review:** ~80% of cost sits in a handful of items — re-build those line by line. Targets: major cost items, subcontractor quotes, productivity assumptions, risk allowances, indirect costs.
2. **High-level sanity benchmark:** total cost ÷ key unit (per m², per m, per watt) vs past accurate estimates.
3. **Scope-completeness check:** does the WBS cover the entire scope? "People tend to price things correctly. The issue they have is that they miss scope."
4. **Program-vs-estimate reconciliation:** man-hours implied by the tender program must reconcile with the bottom-up estimate.
5. **Independent review without explanation:** someone else finds what you cannot. This is why the estimate must be templated, annotated and repeatable — anyone in the business can pick it up and audit it.

### Step 5 · Qualify and submit
Ship with every offer: pricing schedule + **letter of offer** (scope summary, key exclusions, assumptions, commercial terms — payment terms, validity, escalation) + supporting docs (bill of quantities, program) + clarification contacts.
**Align price to contract terms:** "If the contract changes, your price must change. Always align your price to your commercial terms or you risk pricing for one thing and being forced to deliver something else."

### Step 6 · Formation discipline before signing
1. Negotiate the departures list — post-award you have no leverage.
2. **Agree the construction program as a contract document** (access dates, client dependencies) — it is the measuring stick for every future delay claim. Never sign heavy liquidated damages without it.
3. Negotiate payment terms: shorter cycles, interest on late payment, mobilization payments, early-cost items in the payment schedule. Cash flow kills more construction businesses than profitability does.
4. **Back-to-back risk transfer:** before signing the head contract, set up subcontracts so subcontractors carry everything the head contract demands of you — same scope, program dates, quality standards, notice obligations. Be ready to sign them the day you sign the head contract.

## Phase B — Plan the delivery

### Step 7 · Schedule in six steps
1. **Activities** from WBS + construction methodology (method choices change the activity list itself — precast vs in-situ is the classic fork).
2. **Sequence:** build MANDATORY logic first (physical necessity), then layer discretionary/resource logic. Doing both at once corrupts the network with false constraints — the named big mistake.
3. **Durations:** bottom-up productivity for self-perform (`duration = quantity ÷ crew production rate`, e.g. trench metres ÷ 40 m/shift); subcontractor program input for subcontracted work; convert working days vs calendar days honestly.
4. **Model** in software (Smartsheet/MS Project/Primavera/Excel — the tool matters less than the loop).
5. **Optimize:** check constraints, finish date, resource clashes; stakeholder review.
6. **IMPLEMENT — "the one that everybody ignores":** decompose the master program into short-range look-aheads (3-week or 3-month), pull-plan backwards from what must finish, focus on enablers (people, materials, access, information, approvals), convert the Gantt into a literal weekly **to-do list**. "The only value a plan has is when it's followed."

### Step 8 · Align the baselines
Cost baseline, schedule baseline and scope baseline (WBS) must share one structure. If cost codes don't map to schedule activities, variance measurement is impossible. Lock the baselines; revisions only through change control.

### Step 9 · Risk register
1. **Context first:** define project-specific thresholds in safety/cost/schedule with low-medium-high scales calibrated to project size.
2. **Identify** risks as cause-event-impact sentences: "As a result of [cause], an uncertain event may occur, which would lead to [impact]." If it doesn't fit the sentence, it's a problem or a cause, not a risk.
3. **Rate:** `Risk Rating = Probability × Impact` on the project scales.
4. **Treat** with the response menu: accept / mitigate (reduce likelihood or impact) / investigate further / avoid / transfer-or-share (contracts and insurance are transfer devices) / reduce-or-enhance.
5. **Every treatment becomes a project task:** scope, duration, budget, completion criteria, deadline, responsible person. A risk response without an owner and deadline is not a response.
6. Iterate on a fixed rhythm — weekly/fortnightly risk meeting, review treatment effectiveness, scan for new risks in every change.

### Step 10 · Safety
1. Hierarchy of controls, descending effectiveness: **eliminate → substitute → isolate/engineer → administer → PPE**. Elimination is cheapest in design — safety in design before construction.
2. High-risk work requires a safe-work-method artifact before starting: work sequence → hazards → risks → controls → responsible person.
3. Doctrine: "If the job can't be done safely, we don't do it."

### Step 11 · Quality system before construction
1. Extract product AND process requirements from spec and contract — including what evidence the client can audit.
2. Stand up document control so everyone builds from the current revision.
3. **WBS decomposition** — quality coverage is per-activity, so no WBS means no systematic quality.
4. Write an **Inspection and Test Plan per activity**, CLIENT-APPROVED BEFORE construction. ITP structure: pre-work / construction / closeout sections; every inspection point classified as **hold point** (work cannot proceed without sign-off), **witness point** (client may attend), or **review point** (documents verified). Reference example: conduit installation — excavation permit and current drawings pre-work; bedding sand, 600 mm cover, marker tape, compaction + mandrel testing, surveyor depth checks every 20 m during construction; delivery dockets attached to the ITP at closeout.
5. Define completions and QA requirements **in the contract at tender stage** — "it needs to be defined during the tender stage like any other project task."

## Phase C — Deliver, measure, correct

### Step 12 · Weekly controls rhythm
1. **Quantities:** record production per activity against target rates. Normalize mixed items into one production unit (the course example: pits = 20 m and footings = 60 m of conduit-equivalent; 7,350 equivalent-metres ÷ 75 shifts = 98 m/day required rate). Tracker columns: total quantity · planned daily · planned cumulative · actual daily · actual cumulative · remaining · % complete.
2. **Milestone tasks** (procurement, approvals): use **rules of credit** agreed in advance — e.g. tender package ready = 10%, issued = 20% — never vibes.
3. **Costs per cost code:** committed (POs/subcontracts) + actual (invoices/payroll/materials); adjust budget for approved variations.
4. **Forecast — the output that matters:**
   - `forecast cost to complete = quantity to complete × rate to complete` (re-estimated honestly, not assumed equal to remaining budget)
   - `cost at completion = actual to date + cost to complete` → gain/loss vs adjusted budget, with a written explanation per variance
   - `estimated completion date = elapsed time + (work remaining ÷ actual production rate)`
5. **Schedule:** update actual start/finish dates and percent completes (cross-checked against subcontractor payment claims — trust but verify); re-derive the critical path — it changes during the project; treat anything with ≤5–10 days float as critical; distinguish resource-driven critical activities (can crash: 1 crew → 4 crews) from fixed-duration ones (20-week fabrication lead time cannot be split — these carry the real risk).
6. **EVM when useful:** `PV` = budgeted cost of work scheduled, `EV` = budgeted cost of work performed, `AC` = actual spend. `SPI = EV ÷ PV` (<1 behind schedule), `CPI = EV ÷ AC` (<1 over budget). Worked example: plan 500 m³ @ $400 → PV $200k; poured 400 m³ → EV $160k; spent $180k → SPI 0.80, CPI 0.89.
7. **Cash flow:** time-phase the cost plan into the S-curve; model payment-term lag explicitly — a month of work billed at month-end on 30-day terms means two months of cost funded before the first dollar returns.

### Step 13 · Correct early
- Treatments: **crashing** (add resources — cost↑) or **fast-tracking** (overlap activities — risk↑), and ONLY on critical-path activities — accelerating float activities buys nothing.
- Reporting rule: never present a problem without solutions; dashboards must drive action — too much data = no action.
- Re-forecast continuously. The schedule is a guide, not a bible.

### Step 14 · Commercial administration continuously
1. Payment claims **early and often** — even a test claim at project start so the process is proven before large sums flow.
2. **Never do additional work without a written, priced, approved variation.** Once the work is done you have no negotiating power.
3. Variations small and specific — what changed, why, cost impact, documentation. Never bundle 10 changes into one mega-claim.
4. Notices within contractual timeframes (EOT especially — miss the notice period, absorb the cost).
5. Subcontractors: onboarding (insurances, safety method statements, inductions), coordination meetings tied to the program, progress claims assessed against physical verification, variations tracked in real time. "Don't let and forget. Trust but verify."
6. **Site diary every day:** crew hours by cost code, plant, materials, deliveries, subcontractors present, work performed, weather, access, instructions received. This is the evidence engine that substantiates variations, EOT claims and disputes months later — memory does not.

### Step 15 · Closeout
1. Defects: categorize by cause (design/methodology/materials/equipment) and type (incomplete vs incorrect). Beware the 80/20 — many small defects consume closeout disproportionately; the last 10% of work can hide months of rectification (the 90%-complete trap).
2. NCRs for significant non-conformances: identify → root cause → resolution (rework to original standard — no approval needed / accept as-is / repair with concession — latter two need client + designer approval) → prevention (process improvement, e.g. update the ITP).
3. Completion types: **substantial** (operational use, minor defects) / **final** (no punch list — triggers final payment) / **conditional** / **partial**. Know which one your contract pays on.
4. Assemble paperwork progressively — certificates, test results, as-builts from red-line markups, warranties — never leave it to the end. Handover walks, punch list closure, then final payment.

## Failure modes and fixes

| Failure mode | Fix |
|---|---|
| Estimate keeps losing money on won jobs | Run the step-4 review loop; 90% of the time the miss is scope completeness or productivity assumptions, not arithmetic |
| Schedule exists but site ignores it | You skipped implementation (step 7.6). Build the 3-week look-ahead to-do list this week — the master program is not the execution tool |
| Cost report arrives when nothing can be fixed | Measurement rhythm too slow or no forecasting. Weekly quantity + cost measurement with cost-to-complete; the point is detection at 5–10% of work |
| Client dispute over extra work | No written variation before the work. Stop-work on unwritten instructions; submit the variation first |
| Delay claim rejected | No agreed baseline program or program not maintained weekly, or contractual notice period missed |
| Cash crisis on a profitable job | Payment terms mismatch — you are financing the project. Renegotiate terms, claim early/often, model the two-month funding gap in the cash-flow forecast |
| Closeout drags for months | Quality paperwork left to the end; completions requirements never defined at tender; defects not categorized/attacked progressively |
| Subcontractor failure becomes your loss | No back-to-back risk transfer before head-contract signing; let-and-forget administration. Verify performance physically and early |
| "90% complete" forever | Measure quantity remaining, not percent-feeling; check what the tail actually consists of (defects, punch list, commissioning) |

## Mistakes to avoid (the course's own list, consolidated)

1. Focusing on price over terms and conditions — read the qualifications before comparing any two numbers.
2. Trusting relationships over writing — personnel change; the contract remains.
3. Signing liquidated damages without an agreed program.
4. Accepting harsh payment terms unchallenged.
5. No back-to-back risk transfer with the supply chain.
6. Additional work before written variation approval.
7. Not claiming payment early and often.
8. Bundling variations into one big messy claim.
9. Not maintaining the construction program weekly.
10. Let-and-forget subcontracting — trust but verify.
11. Mandatory and discretionary schedule logic built at the same time.
12. Treating the schedule as bible rather than guide; never re-forecasting.
13. Pricing risk instead of qualifying it; buying work at a loss because overhead pressure demands revenue.
14. Taking the cheapest subcontractor quote; accepting quotes without your own quantity takeoff.
15. ITPs written after construction instead of approved before; paperwork left to the end.
16. Risk responses without owner, deadline and budget.
17. Dashboards that document failure instead of driving action.

## Statistics hygiene (from the forensic briefing — do not repeat uncorrected)

- The KPMG figure is: only 31% of projects within 10% of budget, 25% within 10% of deadline (2015 survey) — NOT "69% fail on time" as the video misquotes.
- McKinsey megaproject figures: 98% cost overruns >30%, 77% at least 40% late — megaprojects only, not all construction.
- The "McKinsey 2017 poor contract management costs 5–15%" claim could not be located — do not cite it. The verified figure is WorldCC ~9% contract value erosion (8.6% in the 2022 Deloitte update).
- Margin tiers (7–10%/10–15%/20%) are project-margin folklore, not net margins — never use as underwriting inputs.
- The solar example's "$120 per watt" is a speaker slip — the arithmetic is $1.20/W.

## Blueprint — how we apply this (distilled)

- **Estimates from house plans** (`workflows/06_estimate`): the full estimating anatomy lands directly — WBS-first, direct+prelims+overhead+explicit-profit structure, program-duration-driven prelims, and the two automatic error checks (program-vs-estimate man-hours; scope completeness). Generate letter-of-offer assumption/exclusion blocks with every client-facing estimate.
- **Floor plans / 3D concept houses** (`workflows/02_plan-to-house`, `04 Assets/Gabriel Immo USA/3d/`): treat generated plans as quality artifacts — hold/witness/review gates between generation stages, and emit the element WBS at generation time so 3D pipeline, quantity register, estimate and schedule share one structure (the controls module's baseline-alignment rule).
- **3D product shop** (`workflows/05_products-3d`): run suppliers through the procurement loop — scope-normalized quote comparison, never auto-cheapest, back-to-back customer-facing terms, subcontract-administration-style performance tracking.
- **Investor numbers** (`pipeline/underwrite`): prelims scale with program duration; cash-flow tabs must model payment-term lag; margin folklore stays out of proformas. NOI/reverse underwriting remain finance-owned — this skill sharpens the construction-cost, duration-risk and cash-timing cells only.
- **LA lot search/zoning**: no bearing — nothing in this course about parcel prospecting.
- The meta-lesson for the whole stack: every artifact is a project task — owner, deadline, budget, completion criteria, and a feedback loop comparing actuals to baseline. Bad news delivered late is the real problem.
