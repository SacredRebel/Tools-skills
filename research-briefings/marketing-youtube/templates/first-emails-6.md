# first-emails-6.md — six first-touch emails + the deliverability gate

**What this is:** the first-contact email library for the outreach program — four first-touch emails (architect, builder, developer, owner-builder) and two follow-up variants for non-responders, each annotated line by line with why every sentence exists, plus the deliverability prerequisites that must exist before a single email is sent.

**Who it is for:** the owner's marketing agent (an LLM) drafting and the founder sending. Every email is founder-sent, hand-researched, one-to-one. Nothing here is a mail-merge template.

**How to use:** complete the deliverability gate first — it is a hard gate, not advice. Build prospect rows by hand (10–25 at a time) with real evidence of fit. Pick the matching buyer-type email, then rewrite every bracketed placeholder with true, researched facts. If a bracket cannot be filled truthfully, delete the sentence — do not fill it with adjectives. Read the final email aloud; rewrite anything you would not say to a person. Send from the founder's personal name. Never automate, never blast, never follow up after a decline.

**Where this fits:** first contact only. The moment a reply exists, this file stops applying — post-estimate follow-up lives in `follow-up-plan-day0-to-60.md`; the review conversation lives in `sales-call-script.md`.

---

## PART 1 — THE DELIVERABILITY GATE (hard prerequisite, before any sending)

The sending domain is an irreplaceable asset. Sending volume without authentication can burn it permanently. This block is not in the source video — it is a mandatory overlay from official Google/Microsoft/FTC guidance (HIGH — v9 yc-cold-emails).

### 1.1 Technical checklist — all boxes must check before send one

```text
□ SPF record present and correct on the sending domain
□ DKIM signing active (2048-bit preferred, 1024 minimum)
□ DMARC record present (at minimum p=none monitoring; strengthen over time)
□ TLS for transmission; valid forward/reverse DNS on any dedicated infrastructure
□ Google Postmaster Tools registered for the domain — check weekly;
  the spam rate reported there must stay BELOW 0.3%
□ Hard-bounce handling: hard bounces suppressed immediately and permanently
□ Suppression list field exists in the CRM/spreadsheet and is never re-mailed
□ Sender identity truthful: real founder name, real domain, no impersonation
```

If any box cannot be checked, stop and fix it. This is not optional polish — unauthenticated cold sending is the single most common way small companies destroy their primary domain (HIGH — v9).

### 1.2 Warm-up and volume caps

There is no official universal safe daily number. The binding constraints are consistency and reputation, not a numeric target (HIGH — v9):

1. **Slow, consistent volume.** Google warns that increasing volume too quickly creates delivery problems. Never spike. If the domain is new or has never sent outreach, start with a handful of emails per day and increase only on clean evidence.
2. **The honest capacity ceiling is research quality, not infrastructure.** Real research-led email takes 10–20 minutes per prospect. Fifty truly researched emails a day would be 8+ hours — impossible inside the owner's 1–2 hour/day marketing budget. The working range is single digits to low dozens per day at most, and quality collapses before quantity helps (HIGH — v9).
3. **The 5,000/day bulk-sender thresholds at Google and Microsoft are compliance boundaries, not targets.** A healthy program operates orders of magnitude below them.
4. **Increase volume only after clean evidence:** no bounce pattern, no spam complaints, no hostile "how did you get my email" replies, and some positive or neutral replies (MEDIUM — v9).

**Circuit breakers — pause all sending and diagnose if any appear** (HIGH — v9):

- any spam complaint, or Postmaster Tools movement toward 0.3%;
- a hard-bounce pattern (bad data source or unverified address guessing);
- repeated "how did you get my email" or irrelevant-fit replies (targeting failure);
- copy/paste sameness creeping in (research-quality failure).

### 1.3 CAN-SPAM honest-footer note (applies to every email in this file)

CAN-SPAM covers all commercial email including B2B — there is no B2B exemption (HIGH — v9, v10). Every email in this file must carry, in the signature block or footer:

```text
[Founder name] · [Company] · [real physical postal address]
Not relevant? Reply "no thanks" and I won't write again — ever.
```

**This is the canonical footer format for the whole system.** The postal-address line (`[Founder name] · [Company] · [real physical postal address]`) is mandatory in **every** commercial email the company sends — first touch, every post-estimate follow-up touch, every reactivation, every sales-call recap — because CAN-SPAM covers all commercial email, not only cold email. The opt-out *line* adapts to the thread state: the "no thanks — ever" form belongs to cold/first-contact mail, where the recipient owes us nothing; inside a live post-estimate thread or after a call, the close-file permission already embedded in those templates ("if priorities change or the project parks, just say so and I'll close the file…" / "if this is no longer a fit, tell me and I'll close the file cleanly") is the opt-out mechanism, and adding the cold line there would be noise. What never changes in either context: any decline in any wording, once received, means permanent same-day suppression. (HIGH — v9, v10 — legal overlay)

Rules behind the footer (HIGH — v9, v10):

- truthful From/To/Reply-To — the founder's real name, never the company name alone, never "info@";
- truthful subject line that reflects the content — no fake "re:", no fake reply chains;
- a valid physical postal address in every message;
- any decline in any wording — "no thanks," "not interested," "remove me," a terse "no" — means permanent suppression, logged the same day, never re-mailed. The 10-business-day legal outer limit is not the standard here; same-day is. This is also the owner's absolute rule, which predates and overrides everything in this library;
- penalties run per-email and are severe (the FTC guide cites fines up to $53,088 per violating email). This is operational guidance, not legal advice — have counsel review before scaling.

### 1.4 Format rules that protect both deliverability and trust (HIGH — v9)

- plain, simple email — no attachment on first touch, at most one link (or none — the ask can be "reply with a plan section");
- no image-heavy signature, no tracking-pixel dependence — opens are not a reliable metric; replies, plan permissions and plans received are the real conversion evidence;
- 60–120 words of body text — phone-readable, long enough to prove the research;
- one focused goal per email — one ask, as its own final paragraph before sign-off.

---

## PART 2 — THE SHARED SKELETON

Every email below is built on the same six-part skeleton. The annotations explain the skeleton once here; the per-email annotations then cover only what is specific to that buyer type.

| Part | Rule | Source |
|---|---|---|
| Subject | short, truthful, specific to their project type — never clickbait | (HIGH — v9) |
| Line 1–2 | proof of real research — one observable constraint in THEIR world, never self-description | (HIGH — v9, v25) |
| Middle | what we do, framed as the answer to that constraint — one sentence, no adjectives | (HIGH — v9) |
| Credibility | honest proof substitutes only: manufacturer documentation/certifications, a sample estimate clearly labeled as a sample, transparent process. Never fake history, logos, reviews or years-in-business | (HIGH — v9; zero-proof constraint, spec) |
| The ask | one bounded, low-friction permission — the free line-by-line estimate on ONE plan section or schedule, not a meeting | (HIGH — v9) |
| Sign-off | founder's name + CAN-SPAM footer | (HIGH — v9, v10) |

**The observable-constraint rule** — the core discipline. Codie Sanchez's distinction: amateur sellers describe themselves with adjectives; premium sellers diagnose something observable in the buyer's world (MEDIUM — v25 selling-to-rich-people). In a first email this means: the first two lines reference a constraint visible in the recipient's public work — a project type whose cost drivers are real, a design decision visible in their portfolio, a phase their projects typically reach — never "we are a high-quality supplier" and never interchangeable flattery. The video's own test: if you are only swapping a few words between emails, it is not specific enough (HIGH — v9).

**The zero-proof rule.** We have no US customers, no reviews, no case studies. Nothing in any email may imply otherwise. That does not mean confessing weakness in the first touch — it means never claiming strength we do not have. The credibility sentence uses what does exist: the manufacturers' documentation, the sample artifact, the transparent process, the founder's direct accountability (HIGH — spec constraint 1; v9 Step 4 principle 5).

**The ask is permission, not a meeting.** "Send one window/door schedule, get it priced line by line, free" is a bounded artifact exchange the buyer controls. A meeting ask at first touch raises the cost of yes for a stranger with zero proof. The artifact IS the credibility demonstration — v24's principle: treat the free estimate itself as the first service experience, so the buyer thinks "if this is how they handle a free estimate, the paid order will probably be controlled" (MEDIUM — v24 luxury-client-experience).

---

## PART 3 — THE FOUR FIRST-TOUCH EMAILS

### EMAIL 1 — ARCHITECT (design-stage fit)

```text
Subject: window pricing on [project type, e.g. hillside custom homes]

Hi [Name] — I noticed [specific public evidence: the project type or detail
decision visible in their portfolio, e.g. "the large-format glazing in your
[project name/type] work"] and the window/door decisions it involves.

We price European window and door packages line by line from plans, free,
so architects can see cost drivers before a specification hardens. The
breakdown makes assumptions, exclusions and lead-time allowances visible
as their own lines, so the pricing can be compared line by line — useful
even if you never buy from us.

If it would help, send one window/door schedule or plan section and I'll
return the priced lines plus the missing-decision questions.

Would that be useful?

[Founder name] · [Company] · [physical postal address]
Not relevant? Reply "no thanks" and I won't write again — ever.
```

**WHY each sentence exists:**

1. **Subject — "window pricing on [project type]"**: the inbox decision happens on sender name + subject + first-line preview; all three must be human, truthful and specific (HIGH — v9). A project-type subject passes the relevance test without clickbait.
2. **"I noticed [specific evidence]… and the window/door decisions it involves"**: the observable-constraint rule — proof of research in the first two lines, framed around THEIR design decisions, not our company (HIGH — v9, v25). Fill only with real portfolio evidence. If nothing specific exists, this prospect does not qualify — do not send.
3. **"so architects can see cost drivers before a specification hardens"**: names the architect's real constraint — specification timing. The best engagement window is schematic design through early design development; cost visibility before the spec hardens is the actual service (HIGH — v6, v7). This is diagnosis of their world, not self-description (MEDIUM — v25).
4. **"makes assumptions, exclusions and lead-time allowances visible as their own lines, so the pricing can be compared line by line"**: differentiates on the artifact's structure, which is true and demonstrable — not on unverifiable quality claims (HIGH — v12 horton-three-estimates: line-item format as weapon). Also plants the comparison-usefulness seed for later. An earlier version of this sentence read "…most quotes hide" — do not restore it. "Most quotes" is an unverified market-wide claim and borders on competitor disparagement; the artifact's own visible structure is the claim, and it is the stronger one because it can be demonstrated (HIGH — spec voice rules 2, 7).
5. **"useful even if you never buy from us"**: explicit disinterest lowers the cost of yes — agreeing to serve their process even if the outcome is someone else (MEDIUM — v11 bensman-followup). Must be true, not a tactic — with zero US proof, it has to be true.
6. **"send one window/door schedule or plan section"**: the bounded ask — one artifact, not a project, not a meeting (HIGH — v9). Architects think in schedules and plan sections; naming their artifact format lowers friction (MEDIUM — v7 venveo-getting-specified).
7. **"plus the missing-decision questions"**: pre-frames the deliverable as decision support, not just numbers — the pricing is most accurate when sizes, performance, finish and lead-time assumptions are visible, and the questions expose what is still open (HIGH — v10 hunsaker-follow-up).
8. **"Would that be useful?" as its own final paragraph**: the standalone CTA rule — a scanning reader understands the ask in seconds (HIGH — v9). A yes/no question they can answer in one word.
9. **Sign-off with postal address + opt-out line**: CAN-SPAM compliance and the owner's permanent-suppression rule (HIGH — v9, v10).

**Architect-specific notes:** never imply knowledge of a live private project when all you have is general portfolio fit (HIGH — v9). Do not send product brochures or gated assets; if you reference resources they must be ungated — architects abandon gated manufacturer collateral (HIGH — v7). Do not pitch speed: European import lead times are long, so sell planning clarity, not velocity (HIGH — v7). Respect that they may be bound by NCARB/AIA rules — never offer compensation or gifts for specification (HIGH — v28 30x40-architecture-clients).

---

### EMAIL 2 — BUILDER (bid-cost clarity)

```text
Subject: line-item pricing for [project type, e.g. custom home bids]

Hi [Name] — I saw [specific public evidence: their active/recent project type,
e.g. "the custom homes you're building in [area]"] and thought the pricing
problem might be familiar: imported windows, doors, floors and tile are hard
to budget honestly before a bid is real.

We turn plans into free line-by-line European-material pricing — each line
separated, with freight, lead-time allowances and exclusions visible, so a
bid number doesn't carry hidden assumptions.

Open to sending one plan section or window/door schedule for a bounded
review?

[Founder name] · [Company] · [physical postal address]
Not relevant? Reply "no thanks" and I won't write again — ever.
```

**WHY each sentence exists:**

1. **"the pricing problem might be familiar: imported materials are hard to budget before a bid is real"**: the observable constraint for a builder — bid risk. Builders carry the number they commit to; a quote with hidden exclusions becomes their loss later. This names their exposure, not our product (MEDIUM — v25; HIGH — v9).
2. **"each line separated, with freight, lead-time allowances and exclusions visible"**: the builder's specific wound — supplier quotes that exclude freight, hide lead time, or mismatch scope. The line-by-line format exists so comparisons are possible and nothing is silently missing (HIGH — v12).
3. **"so a bid number doesn't carry hidden assumptions"**: connects the artifact to the builder's consequence — the bid they sign. Consequence-against-price framing: the cost of the wrong number exceeds the cost of the material (MEDIUM — v25).
4. **"bounded review"**: signals the scope is limited and their time is respected — one section, not a project commitment (HIGH — v9, v10).
5. **The ask is a yes/no question**: same standalone-CTA logic as the architect email (HIGH — v9).

**Builder-specific notes:** builders respond to schedule and scope-gap language — if evidence shows they are mid-bid on something public, reference the phase honestly, never fabricate intimacy (MEDIUM — v6 mark-mitchell-sell-architects: map contractor motivations separately from architects). Do not use consumer urgency of any kind; a builder bidding months out reads "act now" as noise (HIGH — spec constraint 4, v10 translation table).

---

### EMAIL 3 — DEVELOPER (option comparison before commitment)

```text
Subject: cost clarity before [project type] decisions lock

Hi [Name] — I noticed [specific public evidence: their project/pipeline,
e.g. "the [multifamily/custom spec] projects in [area]"]. For projects like
those, window, door, floor, tile and facade choices move cost long before
procurement feels urgent — and the cheapest time to compare options is
before the design freezes.

We price European material packages line by line from plans, free, so you
can compare real options with assumptions and lead-time effects visible —
before committing to anything.

Would one plan section or window/door schedule be worth a free review?

[Founder name] · [Company] · [physical postal address]
Not relevant? Reply "no thanks" and I won't write again — ever.
```

**WHY each sentence exists:**

1. **"choices move cost long before procurement feels urgent"**: the developer's observable constraint — decisions with large cost consequences get made early and casually, then become expensive to reverse. This is consequence framing in their language: carrying cost and redesign exposure, not product features (MEDIUM — v25).
2. **"the cheapest time to compare options is before the design freezes"**: the project-phase timing truth — after freeze, substitution requires a real incumbent failure; before freeze, comparison is nearly free (HIGH — v6, v7, v9 Step 9). This sentence earns the email's relevance even when the project is months out.
3. **"compare real options with assumptions and lead-time effects visible"**: developers compare scenarios; the artifact serves option analysis, and the lead-time line is the honest disclosure that imported materials carry schedule consequences — stated up front because hiding it is how trust dies (HIGH — v7, v23).
4. **"before committing to anything"**: control preservation — the developer keeps every option; the artifact demands nothing (MEDIUM — v25: control as one of the four currencies).

**Developer-specific notes:** developers often serve end clients with high visible expectations — the double-relevance problem; artifacts that help them look competent to investors/lenders/buyers matter (MEDIUM — v25). Keep language commercial, not design-cultural: budget logic, comparables, risk. No investor-bait superlatives anywhere (HIGH — spec voice rules).

---

### EMAIL 4 — OWNER-BUILDER (guided clarity, least insider register)

```text
Subject: what [European windows / your project type] actually cost, line by line

Hi [Name] — I came across [specific truthful evidence: their public project
post, permit record where lawful, forum/community post, or referral context —
never fabricated]. Owner-builders usually get one of two things from
suppliers: a lump-sum total with no explanation, or a price that changes
later.

We do it differently for one reason: you can't evaluate what you can't see.
Send us one plan section or window/door schedule and we'll price it line by
line, free — every assumption, exclusion and lead-time note visible, in
plain language, so you can compare it against anything else you're quoted.

Would that help at this stage?

[Founder name] · [Company] · [physical postal address]
Not relevant? Reply "no thanks" and I won't write again — ever.
```

**WHY each sentence exists:**

1. **"one of two things: a lump-sum total with no explanation, or a price that changes later"**: the observable constraint for an owner-builder — they are least equipped to audit a quote and most exposed to its hidden structure. This is empathy with evidence, not flattery (MEDIUM — v25; HIGH — v12's before/after lump-sum rewrite).
2. **"you can't evaluate what you can't see"**: the one-sentence plain-language thesis of the whole offer — clarity as the product, legible to a non-professional (MEDIUM — v25 certainty-against-consequence).
3. **"in plain language"**: owner-builders are not insiders; promising comprehension addresses their real anxiety — being snowed by jargon (MEDIUM — v13 thokey: owner-builder roleplay persona — "confused by European sizing, lead times and scope exclusions").
4. **"so you can compare it against anything else you're quoted"**: invites comparison rather than suppressing it — the comparison-friendly posture is a trust signal and costs nothing because the format genuinely is comparable (HIGH — v12, v13 Step 6).
5. **"at this stage"**: acknowledges their phase may be early without judgment — owner-builders often approach suppliers long before purchase; the project-timed posture applies (HIGH — v10 translation table).

**Owner-builder-specific notes:** this is the closest-to-consumer buyer type but still a months-long project-cycle buyer — no consumer urgency, no countdown energy (HIGH — spec constraint 4). Expect more education per interaction; budget the time or narrow the targeting (MEDIUM — v13 roleplay persona 4). Never exploit their inexperience — the educate-don't-pitch rule applies at double strength (HIGH — v6).

---

## PART 4 — THE TWO FOLLOW-UP VARIANTS (non-responders only)

**A teacher disagreement, resolved.** v9 allows two or three follow-ups spaced 3–5 business days over roughly two weeks before closing the file (HIGH — v9 Step 8). v7's architect-specific outreach protocol is more conservative: confirm receipt at 2 business days, one useful follow-up at 7 days, then stop unless the recipient responds (MEDIUM — v7 venveo-getting-specified §12 — application protocol, not video teaching). **Picked: the conservative end of v9's range — exactly two follow-ups, the two variants below — because every touch in this system must carry new useful content (the missing-decision reframe, then the sample artifact), and two useful touches is the maximum that stays honest; a third cold touch would have nothing new to say.** For architect prospects specifically, the v7 caution applies at double strength — if the second follow-up produced nothing, do not improvise a third; architects read persistence-without-content as the exact vendor behavior they filter (HIGH — v6, v7 on architect friction sensitivity).

Follow-up rules that govern both: maximum two follow-ups, spaced 3–5 business days apart, inside roughly two weeks total; each touch must add something useful — never "just bumping this"; no response after the final touch means close the file; a decline in any wording means permanent suppression (HIGH — v9 Step 8). The 10-people test applies to every follow-up: if the message could go to ten different buyers with only the name swapped, rewrite it (HIGH — v12).

### EMAIL 5 — FOLLOW-UP 1 (T+3–5 business days): the missing-decision reframe

```text
Hi [Name] — quick follow-up on the plan-pricing offer. The reason I wrote
specifically to you was [repeat the specific truthful detail from email 1 —
never a generic restatement].

Even if a full estimate is premature, the more useful first step is often
smaller: a short missing-decision review. When sizes, performance, finish,
quantities or lead-time assumptions are still open, any quote — ours or
anyone's — looks more certain than it really is.

Send one section or schedule if useful; otherwise no need to reply.

[Founder name] · [Company] · [physical postal address]
Not relevant? Reply "no thanks" and I won't write again — ever.
```

**WHY each sentence exists:**

1. **"The reason I wrote specifically to you was [detail]"**: re-proves the research rather than repeating the pitch — the second touch must pass the same specificity bar as the first (HIGH — v9). Repeating the exact original detail is deliberate: it signals the email was never a blast.
2. **"the more useful first step is often smaller"**: lowers the ask rather than raising the pressure — the correct direction of movement for a non-responder (MEDIUM — v11 backup-offer logic: downgrade the commitment, never to zero).
3. **"any quote — ours or anyone's — looks more certain than it really is"**: adds new information, which is the license to re-appear in the inbox. This is the missing-decision insight as a gift: useful even if they never reply, and true regardless of supplier (HIGH — v10 T+3–5 message logic; MEDIUM — v25 proof-without-pitch).
4. **"otherwise no need to reply"**: the permission-based out, courtesy form — reduces the social cost of the thread. Note: this is courtesy language, never a substitute for honoring opt-outs — any decline still means permanent suppression (HIGH — v9 Step 6 compliance note).

### EMAIL 6 — FOLLOW-UP 2 (T+7–10 business days): the proof artifact, then close

```text
Hi [Name] — one more useful thing, then I'll close the loop.

This is what a line-by-line European window/door estimate actually looks
like: [link to the sample estimate artifact — clearly labeled as a sample].
Notice the structure: core scope separated from optional lines, freight and
lead-time allowances as their own lines, exclusions written down. Whatever
supplier you use, that structure is what makes two quotes comparable.

If a bounded review of one plan section would help, send it over. If the
timing's wrong, no need to reply — I won't keep following up.

[Founder name] · [Company] · [physical postal address]
Not relevant? Reply "no thanks" and I won't write again — ever.
```

**WHY each sentence exists:**

1. **"one more useful thing, then I'll close the loop"**: transparent loop management — names the end of the sequence up front, which is both honest and the strongest remaining reason to read (HIGH — v9 Step 8; v10 tone progression: friendly → useful → transparent close).
2. **"clearly labeled as a sample"**: zero-proof discipline — the sample estimate is a legitimate proof substitute ONLY when labeled as a sample; unlabeled it becomes fabricated proof (HIGH — spec constraint 1).
3. **"Notice the structure: core scope separated from optional lines…"**: teaches the artifact instead of linking it cold — the buyer gets the core insight (essential/extras format, visible exclusions) even if they never click; this is educating before selling (HIGH — v6; v12 estimate-format rules).
4. **"Whatever supplier you use, that structure is what makes two quotes comparable"**: explicit disinterest again — arms them for comparing ALL quotes including competitors', which is the trust position that survives having no reviews (MEDIUM — v11, v13 invite-comparison).
5. **"I won't keep following up"**: the close-file commitment, stated and then honored — re-check months later only when public timing or project phase actually changes; silence usually means "no active project," not "never" (HIGH — v9 Step 8 rule 3).

**After email 6:** close the file. Record the outcome in the prospect row. The only legitimate re-openings are real triggers — their project resurfaces publicly, a permit issues, their stated timing arrives — handled per `follow-up-plan-day0-to-60.md` reactivation rules. Never a third cold nudge (HIGH — v9, v10).

---

## PART 5 — PRE-SEND AUDIT (run on every single email)

```text
□ Deliverability gate (Part 1) fully checked and current?
□ Prospect row has real evidence of fit — would survive "how did you get my email"?
□ First two lines reference something only a real researcher would know?
□ Zero self-description adjectives ("quality", "best", "leading", "premier")?
□ Zero fake proof — no implied customers, reviews, years, projects?
□ Any sample artifact labeled as a sample?
□ One ask only, as its own final paragraph?
□ 60–120 words of body text?
□ No attachment, at most one link, plain text?
□ Truthful subject, founder's real name, postal address, opt-out line?
□ Read aloud — every sentence something you would say to a person?
□ The swap test — is this email useless for any other prospect? (It should be.)
□ Time-zone-appropriate send time within business hours?
```

## Confidence summary

| Element | Grade |
|---|---|
| Deliverability gate, CAN-SPAM footer, volume discipline | HIGH — v9 (official-source overlay) |
| Founder-sent manual one-to-one, targeting over volume, bounded ask | HIGH — v9 |
| Observable-constraint-first writing over self-description | MEDIUM — v25 (single-source, coherent with v9's research principles) |
| Artifact-first low-friction ask over meeting ask | HIGH — v9, v24 convergent |
| Disinterest lines lowering cost of yes | MEDIUM — v11 (homeowner source, structurally sound, professional translation unproven) |
| Word counts (60–120), follow-up spacing (3–5bd) | MEDIUM — v9 practitioner convention, not measured law |
| Exact positive-reply expectations | none exist — no honest benchmark for this market; build the company's own (HIGH — v9) |

**Honest bottom line:** nothing in this file manufactures trust — it borrows none either. The first emails work, if they work, because the research is real, the constraint named is real, the artifact offered is real, and the founder keeps every small promise the email implies. A company with zero US proof cannot afford a single broken one.
