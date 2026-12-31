# onboarding-checklist.md — the order-onboarding operating system

**What this is:** the operational checklist for everything after a customer says yes — order confirmation through proof capture — for a small California supplier of European windows, doors, floors, tiles, facades and prefab houses. Per stage: what the customer receives, what happens internally, the communication cadence, and the artifacts that must exist.

**Who it is for:** the founder and the marketing/operations agent (an LLM) running order coordination. At this company's size the same person may hold every role — the roles are still written separately because the handoffs must still happen, even if they happen inside one person's week.

**How to use:** one order file per order. Run the stages in order; the invariant is not the exact day count — it is the absence of unexplained silent gaps (HIGH — v23). Where a bracket appears, fill with true operational facts before the first real order. Never improvise contract, insurance or warranty terms — counsel reviews those once, before they are needed.

**Where this fits:** the moment any yes artifact exists, this file replaces everything in `follow-up-plan-day0-to-60.md` — all sales cadence stops permanently and onboarding communication replaces it entirely. The two systems never run in parallel.

**The core principle** (HIGH — v23 wilkes-onboarding): silence after commitment is not neutral. If customers cannot see truthful progress, they fill the gap with doubt. In a materials supply chain, invisible work is indistinguishable from neglect — a truthful tracker and disciplined communication are part of the product. And the v24 extension: for professional buyers, memorable luxury is the absence of avoidable uncertainty — delivered visibly, documented cleanly, corrected quickly (HIGH — v24). Not champagne. Certainty, made visible.

---

## 0. BEFORE THE FIRST ORDER — one-time setup (6–10 hours)

```text
□ Define THE YES: which artifact starts onboarding — signed PO, signed
  contract, cleared deposit, proforma paid, or written approval. Verbal
  interest, "looks good" and unsigned drafts do NOT count (HIGH — v23 Step 1)
□ Define THE FINISH LINE per product type: delivery acceptance /
  installation-support handoff / warranty registration
□ Build the spreadsheet tracker — fields: milestone | owner | planned date
  or range | confidence | dependency | status | evidence link |
  customer-visible? | last update | next update | exception notes
□ Build the decision-freeze register — fields: decision | options | owner |
  due date | consequence of lateness | status | final written decision |
  revision affected
□ Build the responsibility matrix — supplier / buyer / architect-specifier /
  installer / receiver: who owns what, in writing
□ Write the templates: order confirmation, kickoff invitation, milestone
  update, bad-news format, change-control rule, delivery-readiness
  checklist, warranty handoff sheet (copy blocks below and in §2–§10)
□ Run one hypothetical order end-to-end on paper: who confirms production?
  who knows freight status? who owns damage claims? where does warranty
  registration live? Fix every missing answer NOW (HIGH — v23 first
  implementation plan)
□ Contract review with counsel: cancellation, deposit, quote validity,
  change control, delivery, damage, installation boundary, warranty —
  exact terms, never vague imported language. Note: do not copy any
  generalized "cooling-off period" language into US B2B terms (HIGH — v23)
□ Confirm what freight insurance actually covers, which legs, whose
  responsibility — written, not assumed
```

Total cost of the first version: one spreadsheet, email, discipline. No portal, no software purchase — a portal cannot fix missing facts or dishonest dates (HIGH — v23 cost note).

---

## THE OPERATING CHAIN

```text
yes defined
→ STAGE 1  order confirmation (same business day)
→ STAGE 2  welcome packet (T+1 business day)
→ STAGE 3  joint sales-to-fulfillment kickoff (T+2–3 business days)
→ STAGE 4  approvals and decision freeze
→ STAGE 5  production status
→ STAGE 6  QC and packing
→ STAGE 7  freight and customs tracking
→ STAGE 8  delivery coordination and acceptance
→ STAGE 9  installation-support boundary
→ STAGE 10 warranty handoff
→ STAGE 11 proof capture
```

There is no single "in progress" status. Do not collapse milestones into one vague state — the collapsed state IS the silence the system exists to prevent (HIGH — v23).

---

## STAGE 1 — ORDER CONFIRMATION (same business day as the yes)

**Why it exists:** "payment received" then silence is the failure mode the entire system is built against (HIGH — v23 failure table). The confirmation reframes the relationship: this is the start of execution, not the end of the sale.

**What the customer receives:**

```text
Subject: Order confirmation and next steps for [project/package]

Hi [Name],

Thank you for approving [package/reference]. We are treating this as the
start of order execution, not the end of the estimate.

Confirmed today:
- scope/reference: [exact quote revision + date]
- commitment status: [PO/deposit/contract status — without unnecessary
  financial detail]
- currently confirmed: [items actually confirmed]
- still estimated or dependent: [lead-time/freight/items not yet confirmed]
- decisions still open, with freeze dates: [decision list]

Next step: a [30/45]-minute order kickoff — [two real time options].
[Sales/estimating person] and [order coordinator] will both be there so
nothing is lost in handoff. We will confirm responsibilities, approval
deadlines, delivery contacts, communication channel and change approval.

After the call you will have one written milestone tracker. If something
slips later, we will tell you what happened, what it changes, what does
not change, the available options, and when the next update will arrive.
```

**Internal actions:**

```text
□ order file opened ONLY on the defined commitment artifact — never before
□ internal owner for fulfillment/order coordination named — one name
□ exact estimate revision locked and referenced — revision control starts now
□ confirmed-vs-estimated facts separated in writing (this split is the
  system's honesty backbone — never blur it)
□ kickoff scheduled
```

**Communication cadence:** same business day as the yes. Non-negotiable.
**Artifacts:** order confirmation email; order file; locked revision reference.

---

## STAGE 2 — WELCOME PACKET (T+1 business day)

**What the customer receives** — the complete packet, as PDFs/spreadsheets. It does not need to be beautiful before it is truthful (HIGH — v23 Step 3):

```text
1. order confirmation reference
2. scope/revision index
3. assumptions and exclusions summary
4. milestone tracker (customer-visible version)
5. decision-freeze register
6. responsibility matrix
7. communication and boundary sheet:
   "Routine order questions: [channel], monitored [days/hours/time zone].
   We normally respond within [real response target]. Binding decisions,
   approvals and changes are recorded in [system of record].
   Urgent delivery/site emergency: [define emergency] → [phone/route].
   Messages outside office hours are reviewed the next business day
   unless they meet the emergency definition."
8. change-order form/route:
   "After the approval freeze, product, finish, quantity, dimension,
   delivery or timing changes need written confirmation before execution.
   We will respond with the effect on price, production time, freight,
   documents and dependent decisions. Work proceeds only after written
   approval of that revision."
9. delivery-readiness checklist (preview — completed at stage 8)
10. escalation chain: order coordinator → operations lead → owner
11. warranty/care/claims handoff sheet (preview — activated at stage 10)
```

**Internal actions:** separate customer-visible tracker from internal commercial notes — hide margin, supplier-sensitive commercials, irrelevant internal discussion (HIGH — v23 Step 6). Never expose the tracker unless someone is accountable for keeping it current — a stale tracker is worse than none: it is a dated proof of neglect.

**Communication cadence:** one delivery email, no noise.
**Artifacts:** the 11-item packet.

**Certainty-made-visible note (v24):** the packet IS the luxury. Its quality — correct names, working links, readable tables, consistent revisions — is the buyer's evidence that the company runs on documents rather than memory. The buyer should be able to forward any piece of it to their own client, boss or committee without embarrassment. That forwardability is the design standard for every artifact in this file (HIGH — v24 §1/§16 referral-safety standard).

---

## STAGE 3 — JOINT SALES-TO-FULFILLMENT KICKOFF (T+2–3 business days)

**Why joint:** the single most important operational insight in the source material — the salesperson/estimator and the fulfillment coordinator must BOTH hear the handoff live. A written note alone does not expose contradictory interpretations of what was promised (HIGH — v23 Step 5). In a small company where one person holds both roles, the kickoff still happens — the modes are separated honestly: the commercial promises made during the sale are read aloud and converted into operational facts in front of the customer (MEDIUM — v24 honest-mode-separation adaptation).

**Required attendees:** the person who ran the sale/estimate; the person who will run the order; the customer's decision owner or written delegate. Invite architect/specifier, installer or receiving contact when interfaces require them.

**Agenda (fixed — print it):**

```text
1. scope and revision control — which exact document is the truth
2. assumptions/exclusions that could cause misunderstanding — read the
   important ones aloud
3. production/freight/delivery milestones and their uncertainty —
   ranges where reality is uncertain, never invented precision
4. open decisions: owners, due dates, consequences of lateness
5. responsibilities: supplier / buyer / architect-specifier / installer /
   receiver
6. communication channel and system of record
7. response hours, time zones, emergency definition
8. change approval route
9. complaint/escalation chain
10. next scheduled update — exact date or exact trigger
```

**Internal actions afterward:** minutes/action log sent same day; every open item has owner and date; tracker updated with whatever the kickoff corrected.

**Communication cadence:** kickoff meeting + same-day written minutes.
**Artifacts:** minutes/action log; updated tracker; freeze register with owners confirmed live.

---

## STAGE 4 — APPROVALS AND DECISION FREEZE

**What the customer receives:** the freeze register as a working document, with reminders before each due date — framed as protection, never as pressure:

```text
"These decisions freeze on the dates shown because fabrication slots and
lead times depend on them. A decision that slips moves the downstream
milestones — the consequence column shows exactly what each one costs in
time. After freeze, changes are still possible, but they route through
written revision with cost/lead-time effects stated before you approve."
```

Typical decision rows for this business (HIGH — v23 Step 7): window/door profile, color, glazing/performance option, hardware; flooring species/grade/length/finish/pattern; tile format/color/finish/quantity/waste allowance; facade package scope/interfaces; prefab scope boundaries and connection/interface responsibilities.

**Internal actions:**

```text
□ every open decision logged with owner, due date, consequence
□ reminders sent before freeze dates — the register is the early-warning
  system, not a gotcha
□ after freeze: zero informal substitutions — every change through written
  revision, every revision priced with effects on production time, freight,
  documents and dependent decisions before approval
□ freeze completion or missed freeze is a milestone update either way
```

**Communication cadence:** reminder cadence per register; milestone update at freeze completion.
**Artifacts:** freeze register; written change revisions as they occur.

---

## STAGE 5 — PRODUCTION STATUS

**What the customer receives:** milestone updates at real events only — factory order confirmation, production slot confirmed, production start, a midpoint no-news checkpoint for long production cycles, production completion. Each update answers five questions (HIGH — v23 Step 9):

```text
1. what changed?
2. what did not change?
3. what happens next?
4. does the customer need to decide anything?
5. when is the next update?
```

**The no-news rule:** if nothing changed but the promised checkpoint arrived, say so. A truthful no-news update is better than silence — it is proof the clock is being watched (HIGH — v23 Step 9). Factory and freight partners often cannot give exact dates: use ranges plus next-update times; never invent precision (HIGH — v23 Step 2 fix). False precision is a lie with extra steps.

**Internal actions:** production-slot chase documented; dependencies tracked; exception notes written as they happen, not reconstructed later.

**Communication cadence:** at each real production event + the promised checkpoints. Never noise.
**Artifacts:** updated tracker; factory confirmations where obtainable.

---

## STAGE 6 — QC AND PACKING

**What the customer receives, pre-dispatch:**

```text
□ packing list
□ batch/serial references where they exist
□ QC evidence/photos where available
□ the documents package status — what ships physically, what already
  arrived digitally
□ the damage/inspection instructions IN ADVANCE (not after delivery)
```

**Internal actions:** packing specification verified against the product's real vulnerabilities; container loading documentation where obtainable; photos filed to the order record as claims evidence (HIGH — v23 pre-dispatch row).

**Communication cadence:** one pre-dispatch update.
**Artifacts:** packing list, batch/serial records, QC photos, damage instructions.

**Certainty-made-visible note (v24):** QC and packing photos are the v24 "permissioned photos" in their professional form — inspection evidence, not theater. For a buyer who cannot visit a factory, dated photos of THEIR order being packed are certainty made visible — the artifact-level competence that substitutes for reputation (HIGH — v24 §8).

---

## STAGE 7 — FREIGHT AND CUSTOMS TRACKING

**What the customer receives:** status at freight events — dispatch, vessel/container movement, ETD/ETA ranges, customs/local transfer where applicable, delay alerts. Responsibility boundaries stated in writing: who insures which leg, who owns the customs process, where supplier responsibility ends and buyer/carrier responsibility begins [owner: true incoterms structure — counsel-verified].

**Internal actions:**

```text
□ freight tracking separated from delivery readiness — a shipment can be
  "on time" and still fail at the curb (HIGH — v23 Step 11)
□ delay detected → bad-news format within [owner: commitment, e.g. one
  business day] of confirmation — never held while hoping it resolves
```

**The bad-news format — use for factory delay, missing component, damaged packing, customs/freight delay, product error, cost/surcharge change or wrong quantity** (HIGH — v23 Step 10):

```text
Subject: [Order/project] schedule impact and recovery options

Hi [Name],

I need to flag a schedule impact early rather than wait until the next
routine update.

What happened: [specific factual event]
What it changes: [date/cost/quantity/document impact — or "no cost change
currently confirmed"]
What does not change: [scope/production/delivery elements unaffected]
What we are doing: [recovery action already started]
Options:
1. [option + consequence]
2. [option + consequence]
Decision needed from you by: [date/time — only if a decision is truly needed]
Next update: [exact date/time or trigger]

I am sorry for the disruption. We will keep the facts and the recovery
path visible rather than letting this sit quietly.
```

**Rules:** early, paired with a solution, never blame-before-facts, never overpromise recovery, never let the customer discover the problem themselves, never use the incident to sell something unrelated (HIGH — v23 Step 10). The speed between problem discovery and customer notification is a measured metric — see §11.

**Communication cadence:** at freight events; immediately on confirmed exceptions.
**Artifacts:** tracker with ETD/ETA ranges and confidence labels; bad-news updates as needed.

---

## STAGE 8 — DELIVERY COORDINATION AND ACCEPTANCE

**What the customer receives** — the delivery-readiness confirmation sequence at T-7, T-2, T-1 (HIGH — v23 cadence table):

```text
□ site/receiving contact and phone
□ delivery address and access constraints
□ receiving hours
□ forklift/crane/curbside/hand-unload requirements — whose equipment, whose cost
□ storage and weather-protection requirements
□ inspection window — how long, what to photograph
□ damage/missing-item documentation process — already sent at stage 6,
  resent with the T-1 confirmation
□ re-delivery risk and cost responsibility — whose, written
□ acceptance signature process — what signing means, what noting exceptions means
```

**Delivery day + T+1:** receipt confirmation, exception documentation (photos, quantities), claim owner named, claim route restated.

**Internal actions:** every T-minus checkpoint actually executed — the checklist exists because delivery failures are memory failures, not knowledge failures.

**Communication cadence:** T-7, T-2, T-1, delivery day, T+1. This is the one stage where cadence compresses — physical delivery justifies it.
**Artifacts:** completed delivery-readiness checklist; receipt/acceptance record; exception photos if any.

---

## STAGE 9 — INSTALLATION-SUPPORT BOUNDARY

**What the customer receives** (within the supplier's TRUE scope — never imply the supplier warrants installation unless the contract truly includes it — HIGH — v23 Step 12):

```text
□ correct installation/care documents for the actual delivered products
□ the written boundary: supplier support vs installer workmanship — one
  page, unambiguous
□ the technical clarification route: channel, hours, realistic response
  commitment [owner: true capacity]
□ installer-interface notes where they exist
```

**Internal actions:** the boundary document is where future finger-pointing dies — when a failure appears months later, this document decides in advance whose problem it is, protecting the customer AND the relationship. Never promise emergency response or support beyond actual capacity (HIGH — v23 boundary rules).

**Communication cadence:** T+2–7 post-delivery as scoped; then responsive-only within the stated commitment.
**Artifacts:** boundary sheet; installation documents; clarification log.

---

## STAGE 10 — WARRANTY HANDOFF

**What the customer receives, within 2 business days of the trigger:**

```text
□ warranty registration/activation confirmation
□ warranty certificate/terms — full terms, exclusions visible
□ care instructions
□ the claims route: one door, one named contact, the process in writing
□ batch/serial/packing/order evidence consolidated — so year-three claims
  don't require archaeology
```

**Internal actions:** registration actually executed with the manufacturer, not just promised; evidence bundle filed to the permanent order record.

**Communication cadence:** one handoff package + confirmation.
**Artifacts:** warranty handoff sheet; registration confirmation; consolidated evidence bundle.

---

## STAGE 11 — PROOF CAPTURE (only after real value — in strict order)

**The sequence is fixed and the order matters** (HIGH — v23 Step 13):

```text
1. FIRST — ask what should be corrected or improved:
   "What went well about this order process? What, if anything, was
   memorable or unusually clear? What makes the biggest difference to
   you in a supplier? What would make you use us again? What should we
   fix before the next one?"   (HIGH — v24 §6 feedback questions)
2. resolve legitimate issues — correction before any ask
3. THEN, and only then — ask permission to use feedback, images, project
   name or case-study details — every word and image approved in writing
   by the customer before any use
4. LAST — the referral/review ask, only after value is real
```

**The closeout binder — assembled without being asked** (HIGH — v24 §12): final approved line-item schedule; revision/change log; manufacturer documents, warranties, care instructions; packing list and delivery evidence; installation-support notes where in scope; claim/defect resolutions; final contacts and escalation path. The "surprise and delight" for a professional buyer is not swag — it is that they never have to reconstruct the project. The binder is forwardable by design: when the buyer's client, partner or lender asks about the materials, the buyer forwards a page and looks competent. That is the referral engine in its professional form — referrals happen when recommending you makes the referrer look safer and smarter, never when they were merely entertained (HIGH — v24 bottom line).

**The closeout review** — 20–30 minutes, offered after meaningful outcome (HIGH — v24 §11): what was ordered and what changed; pricing/scope accuracy; documentation and communication quality; delivery condition and exceptions; what the supplier should fix; warranty/service handoff confirmation; whether the buyer is willing to be a reference later.

**Forbidden absolutely** (HIGH — v23 Step 13, spec reject list): fake reviews or fabricated project names; incentives for positive reviews; telling customers what rating or wording to use; asking before delivery when the company has zero proof; undisclosed gift inducements. The first case study must be earned, permissioned and real.

**Communication cadence:** closeout review once; the five feedback questions once; permissioned asks once each. Never a recurring ask-campaign.
**Artifacts:** closeout binder; feedback capture in the customer's exact words; written permissions; the first real case-study artifacts.

---

## THE MASTER CADENCE TABLE

| When | Milestone | Customer receives | Internal action |
|---|---|---|---|
| T+0 same business day | yes defined | order confirmation: revision, confirmed-vs-estimated, open decisions, kickoff invitation | order file opened on commitment artifact only; owner named |
| T+1 business day | welcome packet | all 11 packet documents | tracker/customer-visible split verified |
| T+2–3 business days | joint kickoff | meeting + same-day minutes/action log | both roles hear handoff live; interpretations reconciled |
| before production | freeze gate | freeze reminders; written confirmation of finishes/quantities/documents/delivery assumptions | decisions closed or consequences logged; no informal substitutions |
| factory confirmation | production slot | confirmed slot/range, dependencies, next update | slot chase documented |
| production start/mid/end | production status | event updates; truthful no-news checkpoint if long | exception notes written as they happen |
| pre-dispatch | QC/packing | packing list, batch/serials, QC photos where available, damage instructions | evidence filed to order record |
| freight legs | tracking | ETD/ETA ranges, responsibility boundaries, delay alerts | bad-news format on any confirmed exception |
| T-7, T-2, T-1 | delivery coordination | readiness confirmations, access/equipment/storage/inspection plan | every checkpoint executed, not assumed |
| delivery day + T+1 | acceptance | receipt confirmation, exception docs, claim owner/route | acceptance record filed |
| T+2–7 as scoped | install-support boundary | correct documents, technical route, written supplier/installer boundary | boundary sheet delivered |
| within 2 business days of trigger | warranty registration | confirmation, care docs, serial/batch record, claims route | registration executed with manufacturer |
| after meaningful outcome | proof capture | correction-first questions, then permissioned asks | closeout binder assembled unasked; closeout review held |

---

## WEEKLY METRICS (the system is operational only if it changes when reality disproves it)

```text
days without customer-visible progress per active order     __  ← watch for silent gaps
promised updates sent on time                               __%
freeze dates missed — and by whom                           __
undocumented/informal change attempts                       __  ← target zero
time between problem discovery and customer notification    __  ← the honesty metric
delivery exceptions/damage claims                           __
complaint resolution time                                   __
warranty registrations completed                            __%
closeout binders delivered                                  __
permissioned artifacts/references earned                    __
```

(HIGH — v23 Step 14, v24 §18 — convergent measurement doctrine: count risk reduction, evidence and corrections, never activity.)

---

## NON-NEGOTIABLE BOUNDARIES (absolute — v23 policy list + spec)

- onboarding is never a pressure mechanism: no obscuring cancellation rights, no manufactured sunk cost;
- never imply a deposit locks price, production slot, freight or availability unless written terms actually do so;
- no alcohol/gifts as default procurement gestures — follow customer policy and anti-bribery rules; for professional buyers the artifact and the working session replace hospitality entirely (HIGH — v24 boundaries);
- no exposure of customer project details, pricing or freight documents publicly without written permission;
- no manufactured social proof — the first case study is earned;
- chat apps are fine for logistics convenience ONLY if decisions and files are copied into the system of record — chat is never the contractual change channel;
- never promise emergency response, installation support or warranty coverage beyond actual capacity and written terms.

**The honest bottom line:** the first version is intentionally unglamorous — one truthful tracker, one joint handoff ritual, disciplined templates, early bad news. That IS the trust asset (HIGH — v23). For a company whose first customers are betting on a supplier with no US history, the onboarding system is not back-office hygiene. It is the product they are actually buying: certainty, made visible, one milestone at a time.
