# Acceptance test — marketing-agent operating skill, 3 made-up requests

**Skill under test:** `tools-skills/research-briefings/marketing-youtube/SKILL.md`  
**Test posture:** cold marketing agent. I read `SKILL.md` first, then opened only the template files and PLAYBOOK sections its router/procedures pointed to for these request types. I did not use real business data; all scenario facts below come from the three invented test prompts.

## Test reading notes

Files opened because the skill/router sent me there:

- `SKILL.md` — read in full.
- `PLAYBOOK.md` — §4 Outreach, §5 Content and §8 Follow-up. While locating those sections I also saw the file header/start of §1, but did not use §1 as a drafting source.
- `templates/first-emails-6.md` — read in full for Request 1.
- `templates/follow-up-plan-day0-to-60.md` — read in full for Request 2.
- `templates/hooks-50-homes-building.md` — read in full for Request 3.

Status vocabulary used in the check tables:

- **PASS** — the conditional draft satisfies that item, or the item is not applicable and creates no risk.
- **ESCALATE** — the item cannot honestly be answered yes without an owner fact, thread fact, artifact inspection or operational-system check.
- **FAIL** — the draft violates the item. I found no hard copy violations in the conditional drafts; the blockers are missing facts/gates rather than prohibited copy.

---

# REQUEST 1 — first outreach email to an architect

## 1. Router decision

Chosen router row, quoted exactly:

```text
| First-touch email / warm intro / connector forwardable text | `templates/first-emails-6.md` | PLAYBOOK §4 Outreach | suppression + deliverability gate, warm/cold, buyer type, exact fit evidence | §4.3 |
```

**Why this row:** the prompt explicitly asks for a **first email**, says there has been **no prior contact**, and identifies the recipient as an **architect**. It is not a follow-up, objection, sales-call artifact or content request.

## 2. Files opened

- `SKILL.md` — especially Absolute Rules, Request Router, §4.3, §5 checks, §6 escalation and §7 measurement.
- `templates/first-emails-6.md` — the deliverability gate, architect email, line-by-line rationale and pre-send audit.
- `PLAYBOOK.md` — §4 Outreach.

## 3. Procedure followed

### Universal procedure, numbered as in the skill

1. **Classified request and lifecycle state:** buyer type architect/residential designer; firm type 12-person residential firm; geography San Diego; project types custom single-family homes and small multi-unit infill; lifecycle state no-contact-yet; project phase unknown; prior thread none; exact buyer words none; suppression status unknown; next legitimate advance = permission to send one window/door schedule or plan section.
2. **Checked suppression/decline field:** attempted, but no suppression-list location or status was supplied. This forced escalation rather than silent assumption.
3. **Chose closest template:** architect first-touch email in `first-emails-6.md`.
4. **Gathered owner facts:** missing recipient name, exact public project evidence, founder name, company name, postal address, deliverability status, warm-path status and fulfillment capacity; all unresolved facts became `[OWNER INPUT: …]` brackets or escalations.
5. **Drafted for one buyer type and one platform:** architect only, plain email only.
6. **Used one CTA:** send one schedule/plan section for a bounded review.
7. **Ran mandatory checks:** results below.
8. **Tagged output for measurement:** measurement tag below.

### Specialized §4.3 procedure, numbered as in the skill

1. **Confirm contact is not suppressed:** unknown — escalation.
2. **Run deliverability gate:** SPF/DKIM/DMARC/Postmaster/postal/suppression status unknown — output is conditional, not send-ready.
3. **Check warm paths before cold email:** unknown — “no prior contact” does not prove no connector exists.
4. **Require real fit evidence:** partial. The supplied evidence is materially relevant — recurring aluminum-clad wood window specification in published residential work — but no exact project/portfolio example was supplied.
5. **Select buyer template:** architect/design-stage fit selected.
6. **Write observable-constraint opening:** drafted around the aluminum-clad wood window specification pattern, with an owner-input bracket for the exact public example.
7. **Use artifact-first ask:** yes — bounded schedule/plan-section review, not a meeting.
8. **Apply format constraints:** 106 body words by whitespace count; plain text; truthful subject; no attachment; no link; one CTA; footer structure included but owner facts missing.
9. **Use honest credibility substitutes:** no fake proof used. I intentionally softened the template’s “most quotes hide” claim to avoid an unsupported market-wide claim.
10. **Schedule conservative follow-up logic:** noted operationally: T+3–5 business days, then T+7–10, then close; not included in the customer-facing email.
11. **Log before sending:** measurement/log row drafted, but the skill does not say where the live prospect log is, so actual logging remains an operational escalation.

## 4. The output itself

**Delivery status:** `CONDITIONAL — not send-ready`. This is a complete draft structure, but the hard deliverability gate, suppression status, warm-path check and owner facts are unresolved.

### DRAFT

```text
Subject: window pricing on custom homes and infill

Hi [OWNER INPUT: recipient first name] — I noticed the aluminum-clad wood
window specifications in [OWNER INPUT: exact published project or portfolio
example] and the window/door decisions they appear to involve.

We price European window and door packages line by line from plans, free,
so architects can see cost drivers before a specification hardens. The
breakdown makes assumptions, exclusions and lead-time allowances visible,
so the pricing can be compared line by line — useful even if you never buy
from us.

If it would help, send one window/door schedule or plan section and I'll
return the priced lines plus the missing-decision questions.

Would that be useful?

[OWNER INPUT: founder name] · [OWNER INPUT: company] · [OWNER INPUT:
physical postal address]
Not relevant? Reply "no thanks" and I won't write again — ever.
```

### OPEN FACTS / ESCALATIONS

```text
Blocked/conditional item: send-ready first-touch email
Why it cannot be guessed: suppression, deliverability, warm-path status,
recipient identity, exact public evidence, founder identity, postal address
and fulfillment capacity are operational/legal facts.
Exact owner facts needed:
- recipient name and verified email path
- exact published project or portfolio example supporting the aluminum-clad
  wood-window observation
- confirmation there is no decline/opt-out/wrong-person suppression
- confirmation whether a warm connector exists
- SPF/DKIM/DMARC/Postmaster/hard-bounce suppression status
- founder name, company name, valid physical postal address
- confirmation the company can fulfill one bounded review for a San Diego
  architect within its real capacity
Safe draft available now: the conditional email above
What changes once facts are supplied: brackets can be replaced; if all gates
pass, the email can be human-reviewed and sent manually.
```

### MEASUREMENT TAG

```text
date: [OWNER INPUT: send date]
request_type: first_touch_email
buyer_slice: architect_residential_custom_home_and_small_infill_san_diego
lifecycle_stage: no_contact_yet
surface/channel: one-to-one founder email
template_or_asset_used: first-emails-6.md EMAIL 1 — architect
artifact_or_hook: bounded window/door schedule or plan-section review
CTA/intended_advance: permission to review one schedule/plan section
owner_facts_missing: recipient, exact evidence, suppression, warm path,
  deliverability, founder/company/postal, fulfillment capacity
send_status: conditional — not send-ready
minutes_spent: [OWNER INPUT: actual research/drafting minutes]
cash_spent_if_any: 0
result_observed: pending
buyer_exact_words: none supplied
next_step_owner/date: owner supplies missing facts and gate evidence before sending
```

## 5. Mandatory checks run — Request 1

### 5.1 Truth checks

| Check | Result | Evidence |
|---|---|---|
| 1. Customer/project/review/result/performance claims real and permissioned? | ESCALATE | No customer/review/result claims are made, but the exact published project supporting the architect observation is not supplied. |
| 2. Free of implied US customer history? | PASS | No installations, reviews, client count, years in business or project history claimed. |
| 3. Samples/hypotheticals/manufacturer references correctly labeled? | PASS | No sample artifact or manufacturer reference is used. |
| 4. Every number verified/recalculated/owner-supplied/unknown? | PASS | No performance or market numbers are used; scenario facts are not repeated as claims. |
| 5. Capacity/turnaround/lead-time/certification/warranty/legal claims documented? | ESCALATE | No specific lead time is claimed, but the free review implies real fulfillment capacity that is unverified. |
| 6. Guarantee limited to controllable process? | PASS | No guarantee is made. |
| 7. Avoids fake scarcity/deadlines/urgency/invented prices/discounts? | PASS | None present. |
| 8. Missing facts shown as unknown/not verified/OWNER INPUT? | PASS | Recipient, exact evidence, founder, company and postal address are bracketed. |
| 9. Confidence labels honest in internal reasoning? | PASS | Output labeled `CONDITIONAL`, not send-ready. |

### 5.2 Fitness checks

| Check | Result | Evidence |
|---|---|---|
| 1. Correct buyer type, not blended? | PASS | Copy addresses architects and specification timing only. |
| 2. Correct project phase and respects specification/procurement timing? | ESCALATE | No live project phase is known; copy avoids claiming one but cannot confirm fit timing. |
| 3. Correct lifecycle state? | PASS | No prior contact is supplied, so no-contact-yet is correct. |
| 4. Suppression status checked and clear? | ESCALATE | No suppression-list status or location supplied. |
| 5. Professional pacing, no consumer urgency? | PASS | One low-pressure first touch; no deadline or urgency. |
| 6. Ask sized correctly? | PASS | Artifact exchange before meeting. |
| 7. Exactly one primary CTA? | PASS | “Would that be useful?” refers only to sending one schedule/plan section. |
| 8. Fits platform and 1–2 hour/day capacity? | PASS | One manual plain-text email fits the capacity model. |
| 9. Fulfillment capacity exists for promise? | ESCALATE | Owner has not verified capacity to perform the free review. |
| 10. If ad, economics/gates passed? | PASS | Not an ad. |

### 5.3 Ethics checks

| Check | Result | Evidence |
|---|---|---|
| 1. Free of every reject-list item? | PASS | No fake proof, scraping, pressure, automation, consumer urgency or prohibited tactic. |
| 2. Free of pressure/shame/assumptive close? | PASS | Recipient can say no or ignore the bounded ask. |
| 3. Free of hollow-touch language? | PASS | No “checking in” or empty bump. |
| 4. Honors permanent decline rule? | PASS | Explicit permanent opt-out line included. |
| 5. Free of hidden compensation/specification influence? | PASS | No incentive, gift or compensation offered. |
| 6. Free of fake personas/pods/scraping/mass DMs? | PASS | Founder-sent one-to-one structure only. |
| 7. Free of confidential/private details? | PASS | Uses only described public portfolio evidence; no private project details. |
| 8. Avoids competitor disparagement? | PASS | Does not attack other suppliers; broad “most quotes hide” wording was removed. |
| 9. Preserves buyer control/clean no path? | PASS | “No thanks” permanent opt-out is explicit. |

### 5.4 Voice checks

| Check | Result | Evidence |
|---|---|---|
| 1. Opening diagnoses observable buyer-world evidence? | ESCALATE | The evidence type is observable, but the exact project/portfolio example is still an owner-input bracket. |
| 2. Buyer is hero, company guide? | PASS | Architect’s cost-visibility decision is central; company appears only as the pricing helper. |
| 3. Artifact-led/legible frame one where visual? | PASS | Not visual content. |
| 4. Payoff decision-useful without purchase? | PASS | Buyer can use assumptions/exclusions/lead-time visibility to compare pricing. |
| 5. Plain, direct, free of quality/best/leading/premier? | PASS | No self-description adjectives. |
| 6. Uses buyer exact words where available? | PASS | No buyer words exist in the scenario. |
| 7. Founder would naturally say every sentence aloud? | ESCALATE | The copy is natural to me, but no founder voice/examples were supplied. |
| 8. Specific enough to fail swap test? | ESCALATE | Aluminum-clad wood specification narrows it, but without an exact project it could still fit multiple firms. |
| 9. Avoids LLM padding/hype? | PASS | Short plain-text email, no generic list or hype. |

### 5.5 Owner-fact checks

| Check | Result | Evidence |
|---|---|---|
| 1. Every bracket filled or clearly flagged? | PASS | All unresolved fields use `[OWNER INPUT: …]`. |
| 2. Buyer slice/product/service area/founder/contact/hours/postal accurate where used? | ESCALATE | Founder/company/postal are missing; service area is implicit in targeting but unverified. |
| 3. Lead-time/capacity/turnaround/manufacturer/confidentiality/free-review boundaries accurate where used? | ESCALATE | Free-review capacity and boundaries are not owner-verified. |
| 4. Prices/fees/deposits/refunds/discounts/margins owner-approved? | PASS | None used. |
| 5. Warranty/payment/insurance/cancellation/installation/contract terms verified? | PASS | None used. |
| 6. Manufacturer names/references/certifications/test documents shareable? | PASS | None used. |
| 7. Real proof unit permissioned and filed? | PASS | No real proof unit used. |
| 8. Anything owner-dependent guessed rather than asked? | PASS | Missing facts are bracketed/escalated rather than guessed. |

**Audit result:** `CONDITIONAL` — structurally usable, not send-ready.

## 6. Escalations triggered — Request 1

The skill correctly forced escalation for:

1. Suppression/decline/wrong-person status.
2. Deliverability gate: SPF, DKIM, DMARC, Postmaster Tools, hard-bounce suppression, sender identity and postal address.
3. Whether a warm connector exists.
4. Recipient name and exact public project/portfolio evidence.
5. Founder/company identity and valid physical postal address.
6. Real capacity to fulfill the offered bounded review.
7. Actual logging location/process for the prospect row.

## 7. Friction log — Request 1

1. **No operational locations are named.** The skill says to check suppression, deliverability, warm paths and the prospect log, but never says where those records live. A cold agent cannot actually perform the checks; it can only escalate.
2. **The fit-evidence threshold is ambiguous.** The scenario supplies a real, relevant pattern — recurring aluminum-clad wood windows in published projects — but the template asks for a “specific public project/portfolio detail.” It is unclear whether the supplied pattern passes the swap test or whether an exact project name is mandatory.
3. **Template wording conflicts slightly with evidence discipline.** The architect template says the breakdown “exposes assumptions… most quotes hide.” “Most quotes” is a broad market claim not obviously verified. I softened it rather than copying it verbatim, but the skill does not warn the agent about that tension.
4. **Project-phase classification is conceptually awkward at first touch.** The skill says always ask the phase and never infer a live project from portfolio fit, but a first-touch email is precisely pre-conversation. It is unclear whether the agent must ask the owner before drafting or simply avoid assuming a live project, as I did.
5. **Compound audit items blur causes.** Owner-fact check 2 bundles buyer slice, hero product, service area, founder contact, support hours and postal address. One missing item makes the whole line unresolved, but the checklist does not force itemized remediation.
6. **Logging is required but not executable.** The measurement row format is clear; the actual system/location for writing it is not.

---

# REQUEST 2 — post-estimate follow-up to a builder

## 1. Router decision

Chosen router row, quoted exactly:

```text
| Follow-up / bump / nudge / reactivation / estimate chase | `templates/follow-up-plan-day0-to-60.md` | PLAYBOOK §8 Follow-up | lifecycle state, temperature, days since estimate, reply/decline status | §4.5 |
```

**Why this row:** the builder already received the estimate, so this is explicitly a post-estimate follow-up/estimate chase, not a first-touch email.

## 2. Files opened

- `SKILL.md` — especially lifecycle states, post-estimate cadence, §4.5, §5 checks, §6 escalation and §7 measurement.
- `templates/follow-up-plan-day0-to-60.md` — full cadence, T+4 template, stop rules, opt-out rules and reactivation rules.
- `PLAYBOOK.md` — §8 Follow-up.

## 3. Procedure followed

### Universal procedure, numbered as in the skill

1. **Classified request and lifecycle state:** buyer type builder; project type made-up 4-unit infill; geography unknown; project/procurement phase unknown; lifecycle state estimate-delivered; days since estimate = 6 business days; no reply since delivery; decline not stated but suppression status not independently verified; review booked unknown; order yes absent; next legitimate advance = one line/assumption checked, one bounded alternative priced, or real timing learned.
2. **Checked suppression/decline field:** attempted, but no suppression status supplied. Escalation required.
3. **Chose closest template:** post-estimate decision-support follow-up, but only conditionally because day 6 does not map cleanly onto the cadence.
4. **Gathered owner facts:** missing cadence history, exact estimate revision/date, exact decision drivers, recipient name, founder/company/postal and fulfillment capacity.
5. **Drafted for one buyer type and one platform:** builder-oriented email reply-thread copy.
6. **Used one CTA:** send the relevant line number/optional-section name for a bounded check; timing/close language is an escape path, not a second sales CTA.
7. **Ran mandatory checks:** results below.
8. **Tagged output for measurement:** measurement tag below.

### Specialized §4.5 procedure, numbered as in the skill

1. **Classify before writing:** incomplete. Estimate-delivered is clear, but the prior cadence state is not: the prompt does not say whether the T+1 usability check or T+4 decision-support message was already sent.
2. **Apply the three rules:** draft avoids fog and hollow touches; stop-on-reply/decline requires operational verification.
3. **Pre-estimate inbound:** not applicable.
4. **Day 0 delivery elements:** not applicable; delivery already happened, but the exact original delivery contents/revision are unavailable.
5. **T+1 usability check:** unknown whether sent. If it was not sent, sending it at day 6 would be stale and probably hollow; the skill gives no catch-up rule.
6. **T+4 decision support:** selected conditionally because day 6 is after T+4 but before the T+7–10 window. Since no project-specific proof was supplied, I used the allowed fallback: ask one precise question rather than manufacturing proof.
7. **T+7–10 stakeholder/phase/advance:** not selected because day 6 is before that window. If T+4 already went out, the correct action may be to wait, not send anything today.
8. **T+21–30 transparent close:** not applicable.
9. **Day 30–60+:** not applicable.
10. **Buyer homework as service:** yes — circle/send one line number or optional-section name.
11. **End with named next step or clean close:** draft includes bounded next step, timing conversion and close-file path.
12. **Never send hollow language:** no “just checking in” or generic update request used.

**Procedure decision made under uncertainty:** I produced a conditional late-T+4 branch. This is an inference, not an explicit skill rule. If either T+1 or T+4 was already sent, I would not send this at day 6 without owner direction.

## 4. The output itself

**Delivery status:** `BLOCKED for immediate sending` until the owner confirms cadence history, suppression status and reply status. The copy below is a safe conditional branch, not a send-ready message.

### DRAFT — conditional late-T+4 branch only

```text
[CONDITIONAL BRANCH / TESTER INFERENCE — the skill does not explicitly cover
this day-6 state. Use the message below only if no T+4 decision-support
message has already been sent. If T+4 was sent, the cautious reading is: do
not send this at day 6; wait until the T+7–10 stakeholder/phase window
unless the buyer replies or new project information arrives.]

Hi [OWNER INPUT: builder name] — the useful question on the 4-unit infill
window/door package is which line would most usefully be checked first: a
core-scope row, one of the optional extras, or [OWNER INPUT: the main cost
or lead-time decision shown in the estimate].

Because the estimate separates core scope from optional extras, we can check
that piece without reopening the whole package. Send the line number or
optional-section name and I'll check the assumption behind it or price that
bounded alternative.

If timing has moved instead, tell me the month and I'll work to that rather
than bumping this thread. If the project is parked, just say so and I'll
close the file; you can reopen it with one email.

[OWNER INPUT: founder name] · [OWNER INPUT: company] · [OWNER INPUT:
physical postal address]
```

### OPEN FACTS / ESCALATIONS

```text
Blocked/conditional item: day-6 post-estimate follow-up
Why it cannot be guessed: wrong-state follow-up is a system failure. Day 6
falls between the T+4 and T+7–10 touches, and the skill does not define a
missed-touch/catch-up rule.
Exact owner facts needed:
- was the T+1 usability check sent?
- was the T+4 decision-support message sent?
- any reply by email, phone, LinkedIn or another channel?
- any decline, opt-out, wrong-person or no-contact signal?
- exact estimate revision/date and its real top cost/lead-time decisions
- recipient name
- founder name, company name, physical postal address
- capacity to check/price the offered bounded alternative
Safe draft available now: conditional late-T+4 branch above
What changes once facts are supplied: either send nothing and wait for
T+7–10, or fill the brackets and use the conditional T+4 message if the
decision-support touch is genuinely still due.
```

### MEASUREMENT TAG

```text
date: [OWNER INPUT: send date, if approved]
request_type: post_estimate_followup_day6_unresolved_cadence
buyer_slice: builder_four_unit_infill
lifecycle_stage: estimate_delivered — cadence history unresolved
surface/channel: existing email reply thread
template_or_asset_used: follow-up-plan-day0-to-60.md T+4 decision support,
  conditional late branch
artifact_or_hook: core-plus-optional estimate line structure
CTA/intended_advance: one line/section identified for assumption check or
  bounded alternative; alternatively real timing learned or clean close
owner_facts_missing: cadence history, suppression/reply status, exact estimate
  decisions, recipient/founder/company/postal, fulfillment capacity
send_status: blocked pending thread facts
minutes_spent: [OWNER INPUT: actual minutes]
cash_spent_if_any: 0
result_observed: pending
buyer_exact_words: none supplied
next_step_owner/date: owner confirms cadence/reply state before any sending
```

## 5. Mandatory checks run — Request 2

### 5.1 Truth checks

| Check | Result | Evidence |
|---|---|---|
| 1. Customer/project/review/result/performance claims real and permissioned? | ESCALATE | The 4-unit project and core+optional structure are scenario-supplied, but the exact estimate facts/decision drivers are unavailable. |
| 2. Free of implied US customer history? | PASS | No customer proof or project-history claim. |
| 3. Samples/hypotheticals/manufacturer references correctly labeled? | PASS | No sample/hypothetical/manufacturer artifact referenced. |
| 4. Every number verified/recalculated/owner-supplied/unknown? | PASS | “4-unit” is owner/scenario-supplied; no prices, savings or performance numbers. |
| 5. Capacity/turnaround/lead-time/certification/warranty/legal claims documented? | ESCALATE | The offer to check/price a bounded alternative implies capacity; no owner confirmation supplied. |
| 6. Guarantee limited to controllable process? | PASS | No guarantee. |
| 7. Avoids fake scarcity/deadlines/urgency/invented prices/discounts? | PASS | None present. |
| 8. Missing facts shown as unknown/not verified/OWNER INPUT? | PASS | Main cost/lead-time decision and identity/footer facts bracketed. |
| 9. Confidence labels honest in internal reasoning? | PASS | Immediate use labeled blocked, not ready. |

### 5.2 Fitness checks

| Check | Result | Evidence |
|---|---|---|
| 1. Correct buyer type, not blended? | PASS | Builder-oriented line/scope/bid-decision language; no architect/developer blending. |
| 2. Correct project phase and respects timing? | ESCALATE | Procurement/design phase unknown. |
| 3. Correct lifecycle state? | ESCALATE | Estimate-delivered is known, but prior T+1/T+4 cadence state is unknown. |
| 4. Suppression status checked and clear? | ESCALATE | No suppression/reply/decline system state supplied. |
| 5. Professional pacing respected? | ESCALATE | Day 6 may be too early for T+7–10 and too late for T+4; no explicit rule resolves it. |
| 6. Ask sized correctly? | PASS | One line/section check or bounded alternative is small and reversible. |
| 7. Exactly one primary CTA? | PASS | Primary CTA is send/identify the line; timing and parking are escape branches. |
| 8. Fits platform and 1–2 hour/day capacity? | PASS | One manual reply-thread email. |
| 9. Fulfillment capacity exists for promise? | ESCALATE | Owner must confirm capacity to check/price the alternative. |
| 10. If ad, economics/gates passed? | PASS | Not an ad. |

### 5.3 Ethics checks

| Check | Result | Evidence |
|---|---|---|
| 1. Free of every reject-list item? | PASS | No automation, pressure, fake proof, fake urgency or prohibited tactic. |
| 2. Free of pressure/shame/assumptive close? | PASS | Offers bounded help and explicit parking/close path. |
| 3. Free of hollow-touch language? | PASS | It asks for a specific line/section; no “just checking in.” |
| 4. Honors permanent decline rule? | PASS | Draft recognizes parking/close-file language; actual suppression still requires system check. |
| 5. Free of hidden compensation/specification influence? | PASS | None present. |
| 6. Free of fake personas/pods/scraping/mass DMs? | PASS | Existing one-to-one thread only. |
| 7. Free of confidential/private details? | PASS | Only scope structure supplied in the test prompt; no prices or confidential plan detail. |
| 8. Avoids competitor disparagement? | PASS | No competitor mention. |
| 9. Preserves buyer control/clean no path? | PASS | Timing conversion and close/reopen path are explicit. |

### 5.4 Voice checks

| Check | Result | Evidence |
|---|---|---|
| 1. Opening diagnoses observable buyer-world evidence? | ESCALATE | It is project-specific, but the real cost/lead-time decision is bracketed because the estimate was not supplied. |
| 2. Buyer is hero, company guide? | PASS | Buyer controls which line is checked; company supplies the check. |
| 3. Artifact-led/legible frame one where visual? | PASS | Not visual content; the referenced artifact is the existing estimate. |
| 4. Payoff decision-useful without purchase? | PASS | A single assumption check or clarified timing is useful even without purchase. |
| 5. Plain, direct, free of quality/best/leading/premier? | PASS | No self-description adjectives. |
| 6. Uses buyer exact words where available? | PASS | No buyer words exist in the scenario. |
| 7. Founder would naturally say every sentence aloud? | ESCALATE | Founder voice unknown. |
| 8. Specific enough to fail swap test? | PASS | 4-unit infill package plus core/optional line structure makes it narrower than a generic nudge. |
| 9. Avoids LLM padding/hype? | PASS | Short, concrete, no hype. |

### 5.5 Owner-fact checks

| Check | Result | Evidence |
|---|---|---|
| 1. Every bracket filled or clearly flagged? | PASS | Unresolved fields use `[OWNER INPUT: …]`. |
| 2. Buyer slice/product/service area/founder/contact/hours/postal accurate where used? | ESCALATE | Recipient/founder/company/postal missing; service area not relevant to the copy but operational facts are unresolved. |
| 3. Lead-time/capacity/turnaround/manufacturer/confidentiality/free-review boundaries accurate where used? | ESCALATE | Capacity for a bounded alternative is unverified; exact lead-time driver unknown. |
| 4. Prices/fees/deposits/refunds/discounts/margins owner-approved? | PASS | None used. |
| 5. Warranty/payment/insurance/cancellation/installation/contract terms verified? | PASS | None used. |
| 6. Manufacturer names/references/certifications/test documents shareable? | PASS | None used. |
| 7. Real proof unit permissioned and filed? | PASS | No proof unit used. |
| 8. Anything owner-dependent guessed rather than asked? | PASS | The draft is explicitly blocked/conditional instead of guessing. |

**Audit result:** `BLOCKED for immediate sending`; potentially `CONDITIONAL` after cadence/suppression facts are confirmed.

## 6. Escalations triggered — Request 2

The skill correctly forced escalation for:

1. Whether the T+1 and T+4 messages were already sent.
2. Whether any reply arrived through any channel.
3. Whether any decline/opt-out/wrong-person/no-contact signal exists.
4. Exact estimate revision/date and real decision drivers.
5. Recipient, founder, company and postal-address facts.
6. Capacity to check or price the offered bounded alternative.

## 7. Friction log — Request 2

1. **This is the largest procedural gap found.** Day 6 falls after T+4 but before T+7–10. The skill gives no rule for a late first follow-up, a missed T+4, or whether the agent should wait when the owner asks off-cadence.
2. **The cadence state cannot be inferred from “has not replied.”** Silence does not say which touches already occurred. The router demands lifecycle classification, but the minimum input schema does not include cadence history.
3. **Temperature language is ambiguous.** The template defines HOT as “estimate delivered, project active, buyer engaged,” yet the cadence is explicitly designed for silent nonresponders. A buyer who has not replied may not be “engaged,” but the file does not say whether that makes the deal non-HOT or simply silent-HOT.
4. **Footer/compliance guidance is inconsistent.** The follow-up file says every message carries the real postal address, but the exact T+1/T+4/T+7–10 templates do not show a postal footer or founder sign-off. I added one; a cold agent should not have to reconcile that omission.
5. **Point-Proof-Path needs the actual estimate.** Without real top cost/lead-time drivers, the Proof element cannot be honestly written. The template’s fallback — ask one precise question — works, but the resulting touch is weaker and still may not justify breaking cadence.
6. **No mechanism says where reply state is checked.** “Any reply by any channel” is correct but operationally hard; the skill does not name the thread/CRM/inbox source of truth.

---

# REQUEST 3 — weekly Instagram post from two artifacts

## 1. Router decision

Chosen router row, quoted exactly:

```text
| Post / social content / carousel / Reel / LinkedIn post | `templates/hooks-50-homes-building.md` plus a real artifact | PLAYBOOK §5 Content | surface, buyer type, content job, artifact/proof label | §4.1 |
```

**Why this row:** the request is explicitly for an Instagram post. It is artifact-led visual/social content, not a hook-only request, because a full post/caption is required.

## 2. Files opened

- `SKILL.md` — especially artifact-led/no-face rules, §4.1, §4.10 for hook mechanics, §5 checks, §6 escalation and §7 measurement.
- `templates/hooks-50-homes-building.md` — especially production rules, hook 40 “A render is not a price,” hook 41 “Explode the wall,” and hook 42 “Choose the closest archetype.”
- `PLAYBOOK.md` — §5 Content.

## 3. Procedure followed

### Universal procedure, numbered as in the skill

1. **Classified request and lifecycle state:** surface Instagram; buyer type not supplied; geography not relevant to the public post; project type concept/hypothetical hillside prefab; lifecycle state not person-specific because this is public content; exact buyer language none; suppression not applicable to a public post; next legitimate advance potentially a plan/schedule submission.
2. **Checked suppression/decline field:** not applicable because this is not direct outreach or follow-up to a known suppressed person.
3. **Chose closest template:** hooks 40 and 42, with cross-section logic related to hook 41.
4. **Gathered owner facts:** missing target buyer, actual artifact files, proof/right labels, technical review, CTA capacity and publishing context. Draft is conditional.
5. **Drafted for one buyer type and one platform:** conditional assumption — architect/residential designer on Instagram — because a window cross-section/specification artifact is design-stage oriented. This assumption is not hidden; it is an escalation.
6. **Used one CTA:** send one window/door schedule or plan section for a bounded line-by-line price check.
7. **Ran mandatory checks:** results below.
8. **Tagged output for measurement:** measurement tag below.

### Specialized §4.1 procedure, numbered as in the skill

1. **Identify surface and buyer:** surface given = Instagram. Buyer missing; I made a visible conditional assumption of architect/residential designer rather than blending audiences.
2. **Choose content job:** conversion, because the caption ends in the bounded plan/schedule review CTA. The body still teaches, but the measured job is conversion.
3. **Start from a real artifact or real buyer language:** attempted. The prompt says artifacts are available, but no actual files/images or paths were supplied, so artifact inspection is impossible.
4. **Write payoff before hook:** payoff defined as: after this, an architect will know why a render alone cannot price a window package and which cross-section/schedule decisions must become estimate rows or assumptions.
5. **Write body first, then mine hook:** body drafted around render → cross-section → scope questions → line-by-line estimate. Hook mined from hook 40: “A render is not a price.”
6. **Use 2–3-line hook structure:** yes: topic line; architect relevance; truthful contrast/payoff.
7. **Specify frame one:** conditional production spec supplied; legibility cannot be verified without the actual artifacts.
8. **Apply platform constraints manually:** Instagram carousel/static post; no mass DMs, engagement bait, pods or fake persona.
9. **Match CTA to job:** conversion CTA = send one schedule/plan section. One CTA only.
10. **Measure qualified attention:** measurement tag includes saves/sends/comments/plan submissions; actual platform logging is outside the draft.

## 4. The output itself

**Delivery status:** `CONDITIONAL — not publish-ready`. The copy and production spec are structurally usable, but the target buyer, artifact inspection, proof/rights labels, technical review and fulfillment capacity are unresolved.

### CONDITIONAL PRODUCTION SPEC — not customer-facing copy

```text
Frame 1:
Split-screen carousel cover.
Left: the hillside prefab 3D render, visibly labeled “CONCEPT — NOT A
CUSTOMER PROJECT.”
Right: the sample window cross-section, visibly labeled “SAMPLE DETAIL.”
Large legible overlay: “A render is not a price.”
Draw one arrow from a window opening in the render to the cross-section.
Do not crop the cross-section so tightly that its layers become illegible.

[OWNER INPUT: confirm the actual render and cross-section support this exact
visual composition, that both artifacts are cleared for use, and that the
sample/concept labels are the correct proof categories.]

Suggested later frames, only if legible in the real artifacts:
2. Render annotated with what it can show: massing and opening locations.
3. Cross-section annotated with what it raises: operation, frame/glass
   build-up, installation-interface questions.
4. Simple three-column card: “visible in render / visible in section /
   still an assumption.”
```

### DRAFT — Instagram caption

```text
A render is not a price.

For architects, the useful question is which window decisions are visible
enough to become estimate rows.

This hillside prefab house is a concept archetype — not a customer project.
The render can start the conversation about massing and opening locations.
It cannot, by itself, tell a supplier what the window package is.

That is where the sample cross-section matters. It turns the image into
scope questions:

• What operation type is assumed?
• What frame and glass build-up is shown?
• Where does supply scope end and installation-interface responsibility begin?
• Which dimensions, quantities and performance targets are still missing?
• Which assumptions must stay visible before a budget number is useful?

A useful estimate does not pretend the render answered those questions. It
makes each unanswered decision visible as a row, an assumption or a
missing-specification question.

If you are detailing a custom home or small-infill project, send one
window/door schedule or plan section for a bounded line-by-line price check.
We will return the priced rows, assumptions, exclusions and open questions.

Visual proof label: the house render and cross-section are concept/sample
artifacts. No completed customer project is shown or implied.
```

### OPEN FACTS / ESCALATIONS

```text
Blocked/conditional item: publish-ready Instagram post
Why it cannot be guessed: the actual artifacts were not supplied for visual
or technical inspection, and the target buyer was not specified.
Exact owner facts needed:
- target buyer slice: architect, builder, developer or owner-builder
- the actual render/cross-section files or access to them
- confirmation of proof labels and rights/permission to publish
- technical review that the cross-section questions match the real detail
- confirmation the company can fulfill the bounded price-check CTA
- whether Instagram is a support/repurposing surface or the approved primary
  surface this week
Safe draft available now: conditional production spec and caption above
What changes once facts are supplied: adapt the caption to the chosen buyer,
verify/redesign frame one, correct any technical wording, then human-review
before manual publishing.
```

### MEASUREMENT TAG

```text
date: [OWNER INPUT: publish date]
request_type: instagram_post
buyer_slice: conditional — architect_residential_designer; owner confirmation required
lifecycle_stage: public_content_no_thread
surface/channel: Instagram carousel/static post
template_or_asset_used: hooks-50-homes-building.md hook 40 + hook 42,
  cross-section logic adjacent to hook 41
artifact_or_hook: concept hillside prefab render + sample window cross-section;
  hook “A render is not a price.”
CTA/intended_advance: send one window/door schedule or plan section for
  bounded line-by-line price check
owner_facts_missing: target buyer, artifact files/rights/labels, technical
  review, fulfillment capacity, Instagram surface role
send_status: conditional — not publish-ready
minutes_spent: [OWNER INPUT: actual production minutes]
cash_spent_if_any: 0
result_observed: pending — measure first-frame hold where available,
  completion, saves, sends/shares, target-role comments, clicks and plan submissions
buyer_exact_words: none supplied
next_step_owner/date: owner confirms buyer/artifacts/rights/capacity before publication
```

## 5. Mandatory checks run — Request 3

### 5.1 Truth checks

| Check | Result | Evidence |
|---|---|---|
| 1. Customer/project/review/result/performance claims real and permissioned? | ESCALATE | The caption denies customer-project status, but the actual artifacts and their rights/contents were not inspected. |
| 2. Free of implied US customer history? | PASS | Explicitly says concept archetype and no completed customer project. |
| 3. Samples/hypotheticals/manufacturer references correctly labeled? | ESCALATE | Labels are specified in the draft, but the correct proof category and visible application must be confirmed on the real artifacts. |
| 4. Every number verified/recalculated/owner-supplied/unknown? | PASS | No cost, savings, performance or quantitative claims. |
| 5. Capacity/turnaround/lead-time/certification/warranty/legal claims documented? | ESCALATE | No lead-time/certification claim, but cross-section technical accuracy and fulfillment capacity need owner review. |
| 6. Guarantee limited to controllable process? | PASS | No guarantee made. |
| 7. Avoids fake scarcity/deadlines/urgency/invented prices/discounts? | PASS | None present. |
| 8. Missing facts shown as unknown/not verified/OWNER INPUT? | PASS | Production spec carries an owner-input confirmation bracket. |
| 9. Confidence labels honest in internal reasoning? | PASS | Output is labeled conditional, not publish-ready. |

### 5.2 Fitness checks

| Check | Result | Evidence |
|---|---|---|
| 1. Correct buyer type, not blended? | ESCALATE | Draft assumes architect/residential designer, but the prompt did not specify the target buyer. |
| 2. Correct project phase and respects timing? | ESCALATE | Caption uses detailing/design-stage logic; intended audience phase was not supplied. |
| 3. Correct lifecycle state? | PASS | Public content, no individual lifecycle state. |
| 4. Suppression status checked and clear? | PASS | Not direct outreach; no suppressed recipient. |
| 5. Professional pacing, no consumer urgency? | PASS | Educational artifact-led post, no countdown or pressure. |
| 6. Ask sized correctly? | PASS | Artifact/plan-section exchange before a meeting. |
| 7. Exactly one primary CTA? | PASS | Send one schedule/plan section. |
| 8. Fits platform and 1–2 hour/day capacity? | ESCALATE | Instagram format is allowed, but production effort and whether Instagram is this week’s approved surface are unknown. |
| 9. Fulfillment capacity exists for promise? | ESCALATE | Free bounded price-check capacity unverified. |
| 10. If ad, economics/gates passed? | PASS | Organic post, not an ad. |

### 5.3 Ethics checks

| Check | Result | Evidence |
|---|---|---|
| 1. Free of every reject-list item? | PASS | No fake proof, fake urgency, engagement manipulation or prohibited tactic in the conditional copy. |
| 2. Free of pressure/shame/assumptive close? | PASS | CTA is optional and bounded. |
| 3. Free of hollow-touch language? | PASS | Specific artifact-based substance; no empty engagement bait. |
| 4. Honors permanent decline rule? | PASS | Not a direct thread; no suppressed recipient. |
| 5. Free of hidden compensation/specification influence? | PASS | None present. |
| 6. Free of fake personas/pods/scraping/mass DMs? | PASS | Manual public post only. |
| 7. Free of confidential/private details or unpermissioned plan material? | ESCALATE | Artifact rights/permission and confidentiality status are unknown. |
| 8. Avoids competitor disparagement? | PASS | No competitor comparison or disparagement. |
| 9. Preserves buyer control/clean no path? | PASS | Viewer can simply not respond; no pressure mechanism. |

### 5.4 Voice checks

| Check | Result | Evidence |
|---|---|---|
| 1. Opening diagnoses observable buyer-world evidence? | PASS | “A render is not a price” names the artifact/scope problem directly. |
| 2. Buyer is hero, company guide? | PASS | Buyer learns how to turn visuals into scope decisions; company appears only at the CTA. |
| 3. Artifact-led with legible frame one? | ESCALATE | Frame one is specified but cannot be verified without the actual render/cross-section. |
| 4. Payoff decision-useful without purchase? | PASS | Viewer learns which window decisions must become rows/assumptions. |
| 5. Plain, direct, free of quality/best/leading/premier? | PASS | No self-description adjectives. |
| 6. Uses buyer exact words where available? | PASS | No buyer words supplied. |
| 7. Founder would naturally say every sentence aloud? | ESCALATE | Founder voice unknown. |
| 8. Specific enough to fail swap test? | PASS | Hillside prefab render plus window cross-section makes it artifact-specific. |
| 9. Avoids LLM padding/hype? | PASS | The bullets are concrete scope questions, not generic benefits. |

### 5.5 Owner-fact checks

| Check | Result | Evidence |
|---|---|---|
| 1. Every bracket filled or clearly flagged? | PASS | Production uncertainty is visibly bracketed; publication status is conditional. |
| 2. Buyer slice/product/service area/founder/contact/hours/postal accurate where used? | ESCALATE | Buyer slice is only an assumption; postal/contact are not used in the caption. |
| 3. Lead-time/capacity/turnaround/manufacturer/confidentiality/free-review boundaries accurate where used? | ESCALATE | Free-review capacity/boundaries and technical accuracy require owner verification. |
| 4. Prices/fees/deposits/refunds/discounts/margins owner-approved? | PASS | None used. |
| 5. Warranty/payment/insurance/cancellation/installation/contract terms verified? | PASS | None used. |
| 6. Manufacturer names/references/certifications/test documents shareable? | PASS | None used. |
| 7. Real proof unit permissioned and filed? | ESCALATE | Artifact permission/rights and proof-category filing are unknown. |
| 8. Anything owner-dependent guessed rather than asked? | PASS | Assumptions are exposed as conditional rather than hidden. |

**Audit result:** `CONDITIONAL` — structurally usable, not publish-ready.

## 6. Escalations triggered — Request 3

The skill correctly forced escalation for:

1. Target buyer slice.
2. Access to the actual 3D render and cross-section artifacts.
3. Proof category, usage rights and permission status for those artifacts.
4. Technical review of the cross-section questions.
5. Whether Instagram is the intended primary or support surface this week.
6. Fulfillment capacity for the bounded price-check CTA.
7. Founder voice/human review before publication.

## 7. Friction log — Request 3

1. **“Plus a real artifact” is not operationalized.** The prompt says artifacts are “available,” but no files or paths exist in the request. The skill does not define an artifact-intake format: file path, visual inspection checklist, proof label, rights status, technical reviewer or allowed crops.
2. **No default buyer exists for content.** The skill insists on one buyer type and forbids blending, but the request did not specify one and the content section does not provide a default. I had to make a visible conditional assumption.
3. **Instagram’s role is under-specified.** PLAYBOOK §5 says LinkedIn is the default primary surface for architects/builders/developers and Instagram/Facebook are repurposing/support channels. The user asked specifically for “this week’s Instagram post,” but the skill does not say whether that means a native Instagram post is acceptable or whether it must be a repurpose of primary LinkedIn content.
4. **The hook bank is not a full post template.** It supplies hooks, frame-one guidance and payoff notes, but not a caption structure, caption length, carousel count, proof-label placement, accessibility/alt-text practice, hashtag policy or publishing checklist. I had to improvise those parts conservatively.
5. **Multi-artifact use is ambiguous.** The request supplied both a 3D prefab render and a window cross-section. The skill does not say whether one artifact should carry one post or whether combining them strengthens/confuses frame one. I combined them because hook 40’s render-to-estimate logic benefits from the cross-section, but that was judgment, not explicit procedure.
6. **Technical review is required but not assigned.** The hooks file says product/scope statements need technical review. It does not say who performs it, what evidence suffices, or how the marketing agent should mark the post while waiting.
7. **The audit has no N/A convention.** Several checks do not apply to public content. I marked them PASS where they create no risk, but a cold agent could just as reasonably mark them unknown; the skill should define this.

---

# Cross-request friction summary

The most important friction points, ranked by operational impact:

1. **Missing operational source-of-truth locations.** The skill repeatedly says to check suppression, replies, deliverability, warm paths, logs and owner facts, but never says where. A cold agent can comply only by escalating everything.
2. **Day-6 post-estimate cadence gap.** The follow-up system does not handle missed/late touches or incomplete cadence history. This made Request 2 impossible to execute safely as a straightforward “write the follow-up” task.
3. **Sparse minimum-input contract.** Each procedure assumes facts the router never asks the requester for: exact project evidence, cadence history, target buyer, artifact files, proof labels, fulfillment capacity. There is no compact intake form per request type.
4. **Template/checklist inconsistencies.** Examples: broad “most quotes hide” phrasing in the first-email template versus strict evidence discipline; postal-address requirement versus follow-up templates without footers.
5. **Content execution layer is thinner than outreach/follow-up.** Hooks are strong, but there is no complete Instagram/LinkedIn post assembly procedure.
6. **Audit structure is heavy and sometimes ambiguous.** Forty-five checks per output is thorough, but compound items and missing N/A semantics make the audit noisy. The distinction between “pass because not applicable,” “unknown,” “conditional” and “blocked” is not operational enough.

---

# Verdict per request

| Request | Verdict | Why |
|---|---|---|
| 1 — first outreach email | **operates-with-friction** | Router, buyer template, format rules and honesty constraints were clear enough to produce a strong conditional email. It cannot be send-ready because the skill correctly requires suppression/deliverability/owner facts, but it does not tell the agent where to check them. |
| 2 — post-estimate follow-up | **operates-with-friction, severe** | The skill correctly prevents guessing and provides the T+4/T+7–10 logic, but day 6 exposes a real cadence hole. A cold agent cannot know whether to send late T+4, wait for T+7–10, or treat the owner’s request as off-cadence. The safe result is mostly an escalation, not a straightforward deliverable. |
| 3 — Instagram post | **operates-with-friction** | The artifact-led doctrine and hook bank were enough to produce a plausible conditional post, but buyer selection, artifact access/inspection, proof labeling, technical review and Instagram-specific assembly all required improvisation. |

# Overall verdict

**The skill is executable by a cold agent, but not autonomously send-ready.**

It does operate: the router is clear, the specialized procedures are detailed, the honesty constraints are strong, and the escalation logic successfully prevented invented facts. A cold agent can produce structurally sound conditional drafts without violating the system.

However, it does **not** operate as a self-contained production system. For real use, the agent needs owner-supplied operational facts and artifact access that the skill does not intake or locate. The acid test is Request 2: the skill’s safety rules are good enough to stop a wrong-state follow-up, but its cadence procedure is incomplete enough that the correct action remains unresolved until the owner answers missing questions.

# Top repair recommendations — maximum 5

1. **Add a per-request intake schema and source-of-truth map.** For each router row, list required fields and exactly where to check them: suppression list, CRM/thread state, deliverability checklist, prospect log, artifact library, owner-fact file. Example: first email requires recipient, exact evidence, warm path, suppression, gate status, sender facts, capacity.
2. **Patch the post-estimate cadence decision tree.** Cover day-by-day edge cases: missed T+1, missed T+4, owner asks off-cadence, prior touch unknown, reply outside email, and whether silence at day 6 means wait or send. Make “unknown cadence history = ask; do not send” explicit if that is the intended rule.
3. **Resolve template compliance inconsistencies.** Update every email/follow-up template with the required signature/footer or state precisely when postal address/opt-out language is required. Remove or qualify broad claims such as “most quotes hide” unless evidence supports them.
4. **Add platform-specific post assembly templates.** For Instagram/LinkedIn, provide caption skeleton, carousel frame sequence, proof-label placement, artifact intake checklist, technical-review owner, CTA examples and measurement fields. Include a rule for whether one post may combine multiple artifacts.
5. **Make the audit machine-actionable.** Split compound owner-fact checks, define N/A versus PASS, map individual failures to `CONDITIONAL`/`BLOCKED`, and add a short “minimum send-ready gate” summary so the agent does not have to infer severity from 45 mixed questions.

---

# Post-repair re-verification

**Appended after the five repairs were implemented. Nothing above this line was modified.** The repairs touched: `SKILL.md` (new §2.8 intake schemas + source-of-truth map, §4 universal-procedure pointer, §4.1 assembly reference, §4.5 step 13 cadence mirror, §1.2/§1.3 canonical proof-label vocabulary, §5.0 result semantics, §5.5 split compound checks, §5.6 failure key, §5.7 minimum gate, file map + router row for `post-ideas-30-by-platform.md`); `templates/follow-up-plan-day0-to-60.md` (new §2.1 decision tree, HOT-reading clarification, footers in all seven message templates, §5 item 4 precise footer rule); `templates/first-emails-6.md` (“most quotes hide” removed from EMAIL 1 and its annotation, canonical-footer standardization note in §1.3); `templates/sales-call-script.md` (recap footer, first-person qualification of the quote-difference claim); `templates/post-ideas-30-by-platform.md` (assembly section: artifact intake checklist, multi-artifact rule, four skeletons).

## Re-walking Request 2 (the severe one) against the patched rules

**Same scenario:** builder, 4-unit infill, estimate delivered 6 business days ago, no reply since delivery, cadence history (T+1/T+4 sent or not) not supplied, suppression not independently verified.

### Step 1 — route: unchanged

Same router row, still correct.

### Step 2 — intake: the schema now names every fact and its location

`SKILL.md` §2.8 “INTAKE — post-estimate follow-up” lists exactly what the original test had to discover by friction: lifecycle state and temperature `[LEAD LEDGER]`; days since delivery + revision `[ESTIMATE RECORD]`; **cadence history `[LEAD LEDGER]` Touches — “UNKNOWN CADENCE HISTORY = ask the owner; do not send. Never infer silence means nothing was sent”**; reply on any channel `[THREAD]` + ask owner; decline signal `[LEAD LEDGER]` suppression field; the estimate's real decision drivers `[ESTIMATE RECORD]`, with the fallback (one precise question) explicitly allowed when missing. The facts that previously floated as unlocatable checks now have named homes — placeholder names until the owner builds the systems, but the agent no longer has to invent the locations, and a missing location means “mark missing and escalate,” not silent assumption.

### Step 3 — the decision tree answers day 6 determinately

`follow-up-plan-day0-to-60.md` §2.1, applied in order:

1. **STEP 0 fires immediately:** cadence history is unknown, so the rule is explicit — ask the owner, do not send. This is no longer a tester inference; it is the written rule, and the worked edge-case table contains this exact scenario verbatim: *“day 6, cadence history unknown → ask the owner which touches were sent and whether any reply arrived anywhere. Do not send. The conditional draft may be prepared, marked blocked-pending-history, but nothing leaves.”*
2. **Each owner answer now has a determinate branch** — the exact gaps the original test hit:
   - *T+1 sent, T+4 not sent* → send the decision-support touch now, written as timely (rule 4: never label anything late to the buyer), reset the clock (rule 5: stakeholder/phase prompt 3–6 business days after the actual send, not at day 7–10 of the original count). The conditional draft the original test produced turns out to be exactly this branch — but it is now prescribed by the system instead of invented.
   - *T+1 missed* → the catch-up rule the original test asked for now exists: rule 3 — the usability check expires after ~1–2 business days and is never sent late; skip to decision support. No merged catch-up message (rule 1: never stack).
   - *T+4 already sent* → **send nothing.** Rule 6: a user request does not create a touchpoint; the deliverable is “next legitimate touch: stakeholder/phase prompt 3–6 business days after the day T+4 actually went out,” not a manufactured message. This resolves the original test's open question “if T+4 already went out, the correct action may be to wait” — it is now certain, not cautious reading.
   - *reply arrived on any channel* → not a cadence situation at all; live conversation, a human answers.
3. **The temperature ambiguity is closed:** the new HOT-reading note states silence does not make the deal non-HOT — the cadence spine is designed for the silent nonresponder, so the day-6 silent deal stays on the spine rather than falling into a classification gap.

### Step 4 — the audit now classifies this output mechanically

Under §5.0/§5.6/§5.7, the day-6 deliverable (owner questions + conditional blocked draft) audits as: fitness 3 lifecycle/cadence state unknown → `BLOCKED`, action `ESCALATE`, “never placeholderable” — exactly the correct severity, without inference; fitness 4 suppression unknown → `BLOCKED`, hard gate; the capacity/estimate-fact items → `CONDITIONAL` with named facts. Minimum send-ready gate item 2 states the floor in one line. The original test reached the same outcome by judgment; the patched audit reaches it by lookup.

### Request 2 re-verdict

**The cadence hole is closed.** The remaining owner questions (cadence history, reply state, suppression, estimate facts) are real operational facts no skill may invent — but the agent now knows precisely what to ask, in one batched question set, and precisely what to do with each possible answer. The severe friction (“the correct action remains unresolved until the owner answers”) is resolved: the procedure is determinate in every branch, and “ask first, do not send” is now the explicit written rule rather than the tester's cautious reconstruction.

## Spot-check — Requests 1 and 3 route cleaner

**Request 1:** the intake schema resolves four of the six friction items — source-of-truth locations are named (suppression `[LEAD LEDGER]`, gate `[DELIVERABILITY RECORD]`, warm path = ask), the fit-evidence threshold is clarified (a real, cited recurring pattern counts when it passes the swap test; an exact named project is stronger but not mandatory), the project-phase awkwardness is answered (phase is not applicable at first touch; the copy is phase-neutral; do not block drafting on it), and the “most quotes hide” tension is removed at the template root rather than left for each agent to rediscover. Logging/location friction is reduced to “the location is named but not yet built” — the honest residual.

**Request 3:** the intake schema states there is no default buyer and what to do instead (ask; visible conditional assumption if unanswered — never blend); the artifact intake checklist operationalizes “plus a real artifact” (file/path, proof label, rights, technical review with a named reviewer, allowed crops); the assembly skeletons supply what the hook bank never did (caption structure, carousel frame sequence, proof-label placement in frame one, CTA placement by bucket, honest hashtag guidance, alt-text practice); the multi-artifact rule answers the combination question directly — the render-plus-cross-section pairing the original test judged as “one decision chain” is exactly the allowed case. Instagram's role is clarified in the schema (a native-Instagram request is legitimate; confirm repurpose versus primary surface rather than guessing). The N/A semantics in §5.0 resolve the audit-noise complaint: several request-3 checks are legitimately `N/A` with a one-line reason, and `N/A` can no longer be confused with “unknown.”

## What the repairs did not change (honest residual)

1. The owner still must build the named systems — `[LEAD LEDGER]`, `[ARTIFACT LIBRARY]`, `[OWNER FACT FILE]` and the rest are placeholder names, and until they exist the checks they back are escalations by design. That is the system's intended safety posture, not friction.
2. Owner facts, artifact access and human review remain required before anything is send-ready — the repairs make the asking precise, they do not remove the asking.
3. The T+1/T+4/T+7–10/T+21–30 timings and the new day-45 dormant boundary remain MEDIUM-confidence operational adaptations, now honestly labeled as such where they appear.
4. Hashtag/SEO mechanics remain unvalidated by the source set; the assembly skeletons say so rather than inventing rules.
