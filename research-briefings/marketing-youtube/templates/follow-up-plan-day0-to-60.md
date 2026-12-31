# follow-up-plan-day0-to-60.md — the post-estimate follow-up system

**What this is:** the complete follow-up operating plan for the 60 days after a free line-by-line estimate is delivered — exact message templates per touchpoint, the buyer-homework artifacts, the opt-out mechanism, the legitimate-advance definitions per stage, and the reactivation triggers that govern dormancy.

**Who it is for:** the owner's marketing agent (an LLM) drafting follow-ups and the founder approving them. Every message is human-reviewed before sending; nothing in this file authorizes automation that survives a reply.

**How to use:** day 0 is the day the estimate is delivered. Classify the opportunity's temperature before any touch. Follow the cadence table unless the buyer's behavior changes the state — any reply moves the deal out of cadence and into live conversation, and every live interaction must end with a named, dated, owned next step. When the cadence ends, it ends: dormancy is a state, not a failure.

**Where this fits:** after estimate delivery, before any order commitment. First contact lives in `first-emails-6.md`; the live review conversation in `sales-call-script.md`; after the yes, `onboarding-checklist.md` takes over and marketing follow-up stops.

---

## 1. THE FRAME — read before any message

### 1.1 What this cadence is not

The source material for cadence timing comes from consumer home-services teaching (four touches in 72 hours, "schedule filling fast") that is **lethal if transferred literally** to professional buyers on 6–24-month project cycles. The translation rule from v10: compress the first response, stretch everything later (HIGH — v10 hunsaker-follow-up translation table). No consumer urgency appears anywhere in this file — no countdowns, no scarcity, no "spots filling." The only deadlines allowed are real ones: stated quote validity windows, real lead-time constraints, the buyer's own dates (HIGH — spec reject list).

### 1.2 Temperature classification — mandatory before cadence decisions

```text
HOT   estimate delivered, project active, buyer engaged
      → the T+1 / T+4 / T+7–10 / T+21–30 spine below
WARM  timing known — "we price in Q3", "permit expected in spring"
      → close the active loop; check in at THEIR stated month/phase, not before
COLD  dormant, no stated timing
      → trigger-based reactivation only; nothing else
ANY   decline, opt-out, wrong person, request not to be contacted
      → permanent suppression, logged same day — no exceptions, ever
```

(HIGH — v11 bensman-followup temperature translation; v10 consent classification.)

### 1.3 The three rules that outrank every template

1. **Never end in fog.** Every live interaction — call, meeting, substantive email thread — closes with the next step named, dated and owned, and known to the buyer. A deal whose next step is "let us know" is in the worst-practice state by definition. Weekly fog audit target: zero (HIGH — v11).
2. **No hollow touches.** Every message must answer a question, reduce uncertainty, deliver an artifact, or close a loop honestly. "Just checking in" is banned in every wording, forever — convergent across three independent sources (HIGH — v10, v11, v12).
3. **Stop on reply.** Any reply by any channel pauses all cadence immediately; a human answers. Any decline in any wording is permanent suppression — the owner's absolute rule, predating and overriding everything else (HIGH — v9, v10, v11).

### 1.4 Point-Proof-Path — the quality bar for every message

Every cadence message below is built so that each touch carries at least one of — preferably all three of (MEDIUM — v25 selling-to-rich-people):

- **Point** — the actual open business issue in one sentence, in the buyer's own project terms;
- **Proof** — one real, relevant observation they may not have: a line-comparability gap, an open decision that moves cost, a lead-time exposure. Never a fake case study, never borrowed status;
- **Path** — one small next step with an easy out, often two real time options plus explicit permission to close the file.

A message with none of the three does not get sent. Proof must pass the anyone-else test: if the observation could apply to any project, it is not proof — rewrite it from what this buyer actually told you (HIGH — v12's 10-people test).

---

## 2. THE MASTER CADENCE TABLE (day 0–60)

| When | Touch | Purpose | Core content | Legitimate advance sought | If silent |
|---|---|---|---|---|---|
| Day 0 | Estimate delivery | make the estimate usable and the next step small | line-by-line breakdown, assumptions/exclusions, top cost decisions, buyer homework #1, the out | reply referencing any line, decision or question | → T+1bd |
| T+1 business day | Usability check | remove format friction | format question, line-number invitation | file opened, format confirmed, first line questioned | → T+4bd |
| T+4 business days | Decision support | advance the decision without pressure | the 2–3 decisions that move cost/lead-time most + one bounded alternative offer | one decision answered, one alternative priced, one assumption corrected | → T+7–10bd |
| T+7–10 business days | Stakeholder/phase prompt | surface the hidden process | the four-option menu + one smokescreen question | stakeholder named, phase/month learned, review scheduled | → T+21–30d |
| T+21–30 days | Transparent close | end the active loop honestly | close-the-loop message, estimate-as-reference, reopen conditions | clean close OR timing learned → WARM state | dormant |
| Day 30–60 | NOTHING by default | dormancy is a state, not neglect | no touches without a trigger | — | — |
| Any day 0–60, trigger only | Reactivation | serve real timing, never manufacture it | one trigger-specific message | refresh of affected lines, revived review | stays closed |

Confidence on the spine itself: the T+1/T+4/T+7–10/T+21–30 shape is an adaptation built from v10's principles plus the long-cycle translation — it is practitioner-plausible, not measured law (MEDIUM — v10; the series is explicit that these exact timings are adaptation, not Hunsaker's advice). What is HIGH confidence is the convergence behind its rules: stop-on-reply (v10, v11), transparent close (v9, v10, v11), no hollow touches (v10, v11, v12), suppression permanence (v9, v10, v11, owner rule).

---

## 3. THE TOUCHPOINTS — exact templates

### DAY 0 — ESTIMATE DELIVERY (the touch everything else attaches to)

An estimate delivery that only says "attached is your quote" creates weak follow-up (HIGH — v10 Step 3). The delivery must include, every time:

```text
1. scope priced and scope not priced
2. assumptions and exclusions
3. line-by-line breakdown — core scope separated from optional lines
4. lead-time range and what drives it
5. freight/logistics assumptions
6. alternatives not yet priced
7. the 2–3 decisions that most change cost or risk
8. one small next advance
```

The core-plus-extras structure is not optional: price optional work separately, list what is included and what costs extra, and write the buyer's key promise line in their own words where one emerged (HIGH — v12 Step 5 estimate reformat).

**Delivery template:**

```text
Subject: [project/scope] — line-by-line pricing + assumptions

Hi [Name] — attached is the line-by-line pricing for [exact scope].

The core scope and the optional lines are separated so you can see what is
fixed versus variable. Freight, lead-time allowances and assumptions are
their own lines — nothing is bundled invisibly into the totals.

The decisions with the biggest cost or lead-time effect appear to be
[decision 1], [decision 2] and [decision 3]. [One sentence each on why,
only if true.]

One thing worth watching as you compare this against anything else:
whether other quotes carry freight-to-site and lead-time allowances as
visible lines or fold them into the totals.

Useful homework while you review: if any line looks wrong or surprising,
circle the line number — one line number is enough for me to check the
assumption behind it.

I'll keep this moving with you — and if priorities change or the project
parks, just say so and I'll close the file. You can reopen it any time
with one email; the estimate stays a valid reference as of [date].

Thanks for the trust so far —
[Founder name] · [Company] · [phone]
```

**WHY the key parts exist:**

- **"core scope and optional lines separated"** — the v12 essential/extras weapon: it makes scope-down possible later without re-quoting, and makes competitor comparison possible now (HIGH — v12).
- **"freight, lead-time allowances and assumptions are their own lines"** — the supplier-specific honesty move: imported materials fail buyers exactly here; surfacing it pre-empts the most corrosive objection (HIGH — v12, v23).
- **"the decisions with the biggest effect"** — decision support is the service; a naked total is not (HIGH — v10 Step 3 item 7). If you cannot name real decision drivers, do not invent them — ask one precise question instead (HIGH — v10).
- **The comparison-watching line** — buyer homework that serves them inside competitors' processes you cannot see, keeps you present in absentia, and pre-loads the next conversation's agenda (MEDIUM — v11 buyer-homework device). It also arms them against the most common hidden-exclusion wound — which happens to be the wound our format does not inflict.
- **"circle the line number"** — the smallest possible buyer task with a real output: a circled line is something they use, not surveillance (MEDIUM — v11). It also converts vague "too expensive" risk into a specific checkable question (HIGH — v10 Step 3 failure fix).
- **The out paragraph** — the explicit permission frame, offered once, early: what you will do, how stopping works, how reopening works (HIGH — v11 §5.3 professional out). Honor it absolutely.

### T+1 BUSINESS DAY — USABILITY CHECK

```text
Hi [Name] — confirming the estimate opened correctly. Is the format usable
for your review, or would a spreadsheet/PDF breakdown by [windows / doors /
floors / tile / facade / package] be easier?

If one line looks off, send the line number and I'll check the assumption.
```

Purpose: remove file/format friction fast, while delivery is fresh — this is the one touch that stays compressed because freshness genuinely matters here (HIGH — v10 translation table: compress the first response). It also re-invites the line-number reply path, the lowest-friction response a busy professional has.

### T+4 BUSINESS DAYS — DECISION SUPPORT (Point-Proof-Path in full)

```text
Point: Hi [Name] — the open question on [project/scope] is still which of
the big three decisions lands first: [decision 1], [decision 2], [lead-time/
performance/finish driver].

Proof: one thing worth flagging — [the real, project-specific observation:
e.g. "the finish choice on the three large openings moves both price and
lead time, so comparing totals before that decision means comparing
uncertainty, not prices"].

Path: if any of the three is still open, I can price one bounded alternative
rather than redoing the whole set. Which one is closest to the current
decision? Or if timing has moved, tell me the month and I'll work to that
instead of bumping this thread.
```

**Rules:**
- the Proof sentence must be project-specific. If nothing project-specific exists, do not manufacture it — ask one precise question instead (HIGH — v10, v12).
- "price one bounded alternative" is the advance offer: small, useful, reversible — the correct size of ask at this stage (HIGH — v10 T+4 template).
- the timing escape hatch ("tell me the month") is deliberate: surfacing real timing is itself a legitimate advance, and it converts silent fog into a WARM state with a calendar date (HIGH — v11's not-now-with-timing terminal state).

### T+7–10 BUSINESS DAYS — STAKEHOLDER / PHASE / ADVANCE PROMPT

```text
Hi [Name] — should this stay active? If yes, the practical next step is one
of these:

1. a 15-minute review of the assumptions — even if the answer ends up being
   that this doesn't fit;
2. price one bounded alternative;
3. a short comparison note you can forward to whoever else is deciding;
4. refresh only the affected lines when the next plan revision arrives.

If purchasing isn't active this month, tell me the expected phase or month
and I'll check back then instead of bumping this thread.
```

Then — in the same message or the live reply it produces — the one smokescreen question, asked once, without pressure (MEDIUM — v11 §3.5):

```text
So I follow up usefully instead of generically — where does this sit in your
project timeline? And is anyone else weighing in on the materials decision?
```

**WHY this shape:**
- the menu is the backup-offer ladder in written form: each rung is concrete, named and small — never "I'll wait to hear from you" (MEDIUM — v11 §3.4).
- option 3 is the stakeholder artifact — the forwardable comparison note — designed for the person whose boss/client/committee will blame them if the supplier fails. Professionals cannot always say "I need to convince someone"; give them the artifact that does it (MEDIUM — v24 internal-reputation-owner mapping).
- one smokescreen question, then silence, then take the answer at face value. Never argue with it. If they do not want to say, that itself is the answer — close the loop cleanly (MEDIUM — v11).

### T+21–30 DAYS — TRANSPARENT CLOSE OF THE ACTIVE LOOP

```text
Hi [Name] — I'm closing the active follow-up loop on [project/scope] for
now; I won't keep nudging.

The estimate remains a budget reference as of [date]. Freight, factory and
lead-time assumptions may need a refresh when procurement nears. If the
project becomes active again, reply with the updated plan or schedule and
I'll refresh only the affected lines rather than starting over.
```

**Rules:** end the active sequence without pretending the relationship is dead; never threaten expiry unless a real, stated validity window exists (HIGH — v10 Step 4). Two independent practitioner sources converge on transparent loop-closing as conversion optimization, not softness (HIGH — v10, v11). A closed loop stays closed until a real timing event reopens it — no "one more thing" after this message (HIGH — v11 mistake 7).

**Branch:** if the reply to this message reveals timing ("we price in Q3"), the deal is NOT closed-file — it moves to WARM: calendar their stated month, confirm it in one line ("I'll check in early Q3 unless you tell me otherwise"), and touch nothing before then. A dated reactivation is not a ghost (HIGH — v11 §5.4).

---

## 4. THE BUYER-HOMEWORK ARTIFACTS (pre-build these four)

Buyer homework converts follow-up from interruption into service: it serves the buyer inside processes you cannot see, keeps you present in absentia, and pre-loads the next interaction's agenda (MEDIUM — v11 §4.2 — the single most sophisticated move in the follow-up source material). Fake homework — "just think about it" dressed as a task — is banned: homework must produce something the buyer uses (HIGH — v11 failure table).

| Artifact | What it is | When deployed | The buyer's output |
|---|---|---|---|
| Circle-one-line | the line-number reply path built into delivery | day 0 onward | one circled line number |
| Send-the-revision | refresh-only-what-changed offer | T+7–10 onward | the updated window/door schedule or plan section |
| Forward-the-stuck-question | "if a question about the package is stuck internally, forward it — I'll answer it in writing" | T+4 onward, especially when stakeholders appear | the forwarded question |
| Comparison note | a short, neutral-format note: what makes two material quotes comparable — visible freight, lead-time allowances, exclusions, core/extras structure — written so the buyer can forward it to a co-decider without exposing our pricing | T+7–10 menu option 3; stakeholder situations | a forwardable internal artifact |

Rules for all four: project details only, never private-life details about a professional contact — what reads as attention in a kitchen reads as surveillance in a studio (HIGH — v11 §4.4 intimacy dial). Everything forwardable must be client-safe: factual, neutral in tone, free of pressure, because architects and builders forward artifacts into their own client relationships (HIGH — v28 rule 9).

---

## 5. THE OPT-OUT MECHANISM (explicit, early, permanent)

1. **Offered once, early** — in the day-0 delivery message: "if priorities change or the project parks, just say so and I'll close the file. You can reopen it any time with one email" (HIGH — v11 §5.3).
2. **Trivially easy to use** — any wording counts: "no thanks," "not now," "wrong person," a bare "no," or silence after the transparent close. There is no magic-word requirement (HIGH — v9, v10).
3. **Honored permanently** — logged same day in the suppression field with the reason; never re-mailed, never reactivated, no exceptions. Suppression survives CRM migrations and staff changes (HIGH — v9, v10; owner's absolute rule).
4. **CAN-SPAM floor** — the legal outer bound is honoring opt-outs within 10 business days; our standard is same-day. Every message carries the real postal address; sender identity and subjects stay truthful throughout the cadence (HIGH — v9, v10 — legal overlay).
5. **Never resent non-response.** Nobody owes a reply. Silence after the transparent close means file closed — it is information about timing, not a verdict to appeal (HIGH — v9 Step 8 rule 5).

---

## 6. LEGITIMATE ADVANCES — what "progress" means per stage (v13)

The close is redefined: in professional materials sales, the best close is a legitimate advance, not a signature (HIGH — v13 thokey-close final rule). Measure advances, not touches. Per stage of this cadence:

| Stage | Legitimate advances (any one counts) | What does NOT count |
|---|---|---|
| Day 0–T+4 | file confirmed usable; one line questioned or corrected; one missing decision answered; one assumption refined | "they opened the email" — opens are unreliable and meaningless here |
| T+4–T+10 | one bounded alternative priced; review call scheduled or held; stakeholder named; the forwardable artifact requested | a polite "thanks, we'll look" — unfound information, not an advance |
| T+10–T+30 | comparison reconciliation started; spec/shortlist movement; sample/mockup requested; real timing learned (WARM conversion); clean honest close | keeping the thread "active" with no dated next step — that is fog, not pipeline |
| Dormant 30–60 | reactivation answered; refresh requested; referral or forward of the artifact | any touch without a trigger — there is no legitimate proactive touch in this window |
| Any stage | honest disqualification — a clean no preserves reputation and is a successful ethical outcome | dragging an unfit deal forward to protect a close metric |

Denominator discipline applies when reporting any of this internally: a conversion percentage is meaningless without the population, stage, numerator, time window and exclusions written down (HIGH — v13 denominator card). Never write "we close X%" anywhere external.

---

## 7. REACTIVATION TRIGGERS (day 30–60+ — the only keys that reopen a closed file)

Dormancy is a state, not neglect. The file reopens only on a real trigger (HIGH — v9 Step 8 rule 3, v10 Step 6, v11). The legitimate triggers:

| Trigger | How detected | Why it is legitimate |
|---|---|---|
| Permit issued / project milestone public | public permit or project records where lawful, buyer's public announcements | real phase change — procurement nears |
| Project resurfaces | buyer replies, sends a revision, new inquiry from the same firm | buyer-initiated — always legitimate |
| Buyer's stated month/phase arrives | the WARM-state calendar entry | their own timing, permissioned in advance |
| Plan revision received | buyer sends it | refresh-only-affected-lines offer was pre-agreed |
| Lead-time/freight assumption materially changes | internal operations fact | real information value they asked implicitly by engaging |
| Seasonal construction-window approach | calendar — ONLY where the buyer's project type genuinely has seasonal timing AND the file closed with relevant context | weakest trigger — use once per season at most, never as a naked excuse |

**Seasonal caution:** "spring is coming" sent to every dormant contact is a manufactured excuse and fails the anyone-else test. The seasonal trigger is legitimate only when the original thread established real seasonal timing — e.g., the buyer's own schedule was weather- or season-dependent (LOW — extrapolation from v10's trigger principles; use with eyes open).

**Reactivation template — trigger-based:**

```text
Hi [Name] — I noticed [truthful trigger: "the permit for [project type]
cleared" / "your office posted the project restart"] and remembered the
open pricing question on [scope].

If the project is entering [phase], I can refresh only the affected lines
rather than starting over — freight and lead-time assumptions have [changed/
not changed] since [month].

If it's still parked, no need to reply; I'll leave the file closed.
```

**Reactivation template — their stated month arrives (WARM conversion):**

```text
Hi [Name] — when we priced [scope] in [month], you said procurement was
likely around [their month]. Checking as promised: if timing is real, I'll
refresh the affected lines so the numbers are current rather than historic.
If it moved again, one line with the new month is enough — I'll work to
that instead.
```

Rules: send once. If silent, do not re-reactivate monthly — wait for a materially new phase or buyer-initiated contact. Never use creepy surveillance language; reference public/permissioned triggers plainly and without flourish (HIGH — v10 Step 5–6). If the dormant thread never had mutual project substance, do not use "Have you given up on X?" style reopeners at all — Voss's own boundary: without a real prior thread it is a manipulative trap (HIGH — v14 chris-voss script #4 context rule).

---

## 8. STOP RULES AND AUTOMATION TESTS (non-negotiable)

1. Any reply by any channel pauses all cadence immediately — a human answers (HIGH — v10, v11).
2. Any decline, negative, wrong-person, opt-out or request not to contact = permanent suppression, same day (HIGH — v9, v10, owner rule).
3. A booked review moves the person into the live-conversation flow (`sales-call-script.md`); marketing cadence stops.
4. An order commitment moves the person into `onboarding-checklist.md`; all sales follow-up stops — onboarding communication replaces it entirely.
5. A refreshed plan revision supersedes old assumptions — never send copy based on obsolete scope (HIGH — v10 stop rule 5).
6. Business-hours sending windows only; the legal outer boundary for calls is 8am–9pm local, and the professional default is narrower. No SMS unless the buyer explicitly asked for text updates; no automated SMS without prior express written consent — and the safer default for this business is no SMS automation at all (HIGH — v10 §2 compliance boundary).
7. Monthly test: run a test lead through the workflow, reply from it, verify every automation stops. A CRM that marks a reply but keeps a parallel sequence running is a known failure mode — consolidate stage logic so any meaningful reply is a global kill-switch (HIGH — v10 Step 7).

---

## 9. WEEKLY MEASUREMENT (20 minutes)

```text
estimates delivered this week                     __
T+1 usability replies                             __
line-number questions received                    __
decisions answered / alternatives priced          __
stakeholders named / phases learned               __
reviews scheduled or held                         __
WARM conversions (timing learned, month calendared) __
clean transparent closes                          __
reactivations answered vs sent                    __
deals in fog (no dated, buyer-known next step)    __  ← target zero
declines suppressed same-day                      __  ← target 100%
spec/shortlist/sample/trial/PO events             __
```

Measure advances and clean terminal states, never touches sent. SMEI's warning applies to the whole cadence: persistence statistics count only closed sales and cannot prove extra touches caused wins — the company's own won/lost/dormant comparison is the only honest benchmark (HIGH — v10 evidence grading). Track losses with reason codes: `lost_price_like_for_like`, `lost_lead_time`, `lost_supplier_trust`, `not_now_budget_phase`, `not_now_project_delayed` — the reason codes are how the cadence improves (MEDIUM — v13 reason-code list).

---

## 10. THE ETHICAL CENTER

Persistence means staying useful long enough for the buyer's real timing — it never means overpowering silence (HIGH — v10, v11 convergent). The transparent close is not a concession; it is the mechanism that makes reopening safe, and for a supplier with zero US reviews, every honored boundary is a deposit in the only trust account the company has. The mission sentence, which is either true or a tactic and buyers can tell which: helping the buyer make a decision they are comfortable with — even if it is not with us (MEDIUM — v11). With zero proof, it must be true.
