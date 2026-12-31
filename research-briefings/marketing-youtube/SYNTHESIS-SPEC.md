# SYNTHESIS-SPEC.md — shared conventions for all synthesis workers

This file is the binding contract for PLAYBOOK.md, SKILL.md (marketing agent), templates/, and FIRST-30-DAYS.md. Every synthesis worker reads this first. It exists so four parallel workers produce ONE coherent system, not four divergent documents.

## WHO IT IS FOR (verbatim from the owner)

A small California company supplying European windows, doors, floors, tiles, facades and prefab houses. Offer: "Send your plans, get them priced line by line, free." Buyers: architects, builders, developers, owner-builders. We have landing pages, 3D houses, a product catalogue, and new Instagram and Facebook pages. We have no US customers yet, no reviews and almost no ad budget. The goal is the first paying clients, then steady leads.

## Hard constraints that shape every deliverable

1. **Zero US proof** — no customers, no reviews, no case studies. Nothing may imply otherwise. Proof substitutes allowed: manufacturer references, product certifications, sample/anonymized estimates clearly labeled as samples, process proof, transparent documentation.
2. **Almost no ad budget** — organic and founder-time first. Video 22 established paid Meta at tiny budget is tuition not acquisition; any ads appear only as a capped, later probe.
3. **No face on camera** — artifact-led content only: plans, redlines, estimate tables, 3D houses, product cross-sections, screen captures. Artifacts must be legible in frame one.
4. **B2B professional buyers** — architects, builders, developers, owner-builders with project cycles of months. Consumer urgency tactics do not transfer literally.
5. **California** — all-party consent for call recording, CSLB-adjacent rules, SB 1001 bot disclosure where relevant.
6. **Small company** — 1-2 hours/day of marketing effort available in the first 30 days. No volume playbooks that need a team.

## The reject list (absolute — nothing in the synthesis may recommend)

- Fake reviews or review gating
- Invented scarcity or false capacity claims
- Pressure tricks (assumptive-close presumption, close-on-the-spot exploitation)
- Bought contact lists
- Automated cold calls or texts
- Made-up results, invented case studies, fabricated testimonials
- Fake personas, astroturfing, engagement pods, mass scraping
- Hidden compensation/affiliate relationships in recommendations
- Keyword-stuffed business names, virtual-office GBP abuse

## Confidence grades — use exactly these three

Every recommendation in every deliverable carries one of:

- **HIGH** — convergent evidence: multiple independent videos agree, or externally verified data supports it, or it is arithmetic/logic
- **MEDIUM** — single-source but credible practitioner teaching, coherent with the rest of the system
- **LOW** — speaker's own claim only, anecdote-tier, or extrapolated; use with eyes open

Format: `(HIGH — v6, v7)` after the recommendation, citing source videos by number.

## Citation format

Videos are cited as `v1`–`v30`. Where a claim comes from a specific document section, add the folder: `(v12 horton-three-estimates)`. Never cite a video for something it did not teach — check the video's SKILL.md and index.html Blueprint first. The mapping:

| # | Folder | One-line relevance |
|---|---|---|
| 1 | 01-yc-first-10-customers | Sequence: warm network → manual unscalable → automate only after proof; per-buyer-type channel maps |
| 2 | 02-moremozi-offers-that-sell | Offer construction, honest guarantees, proof-from-zero loop, tier spacing, value equation |
| 3 | 03-hormozi-customers-fast | Costed capped free work, founder-led first 50, proof assets before volume; consent-design rejection |
| 4 | 04-carly-meyers-lead-magnets | Lead magnet must produce quick win, sort lead, route to next step; scorecards/templates/calculators |
| 5 | 05-futur-package-your-service | Packaging, tiering, anchoring of services |
| 6 | 06-mark-mitchell-sell-architects | Architect psychology, specification process, Mini-Sky-City correction, 40 graded claims |
| 7 | 07-venveo-getting-specified | Specification as friction management, ungated assets, junior-researcher path |
| 8 | 08-greence-ai-visibility-specifications | AI visibility for building products, citation-source reality, 43%-statistic debunk |
| 9 | 09-yc-cold-emails | Founder-sent manual email, deliverability overlay, 100-targeted beats 1000-broad, funnel arithmetic |
| 10 | 10-hunsaker-follow-up-system | Compliance mechanics, cadence skeleton, evidence-laundering catch (391% stat) |
| 11 | 11-bensman-followup-worst-vs-best | Never end in fog, buyer homework, next-step discipline, translation table |
| 12 | 12-horton-three-estimates-response | "How will you decide?" master question, scope-down arithmetic, line-item format as weapon |
| 13 | 13-thokey-close-65-percent | Denominator discipline, close redefined as legitimate advance, 9 rejected tactics |
| 14 | 14-chris-voss-negotiation-tips | "What makes you ask?", "How am I supposed to?", calibrated questions, governance on give-up lines |
| 15 | 15-storybrand-donald-miller | Customer-as-hero, guide positioning, empathy+authority, truth constraint on origin stories |
| 16 | 16-jobtread-endless-customers | They-Ask-You-Answer, 75%-seller-free refinement (research yes, purchase no), ungated cost content |
| 17 | 17-kallaway-hooks | Two-to-three-line hook construction, delay-diagnostic chain, artifact-legibility rule, 50 draft hooks |
| 18 | 18-pat-flynn-instagram-from-zero | Multisensory first frames, SHARE checklist, faceless validated, cadence realism, high-ticket boundary |
| 19 | 19-orenmeetsworld-viral-playbook | Hidden-world positioning, division of labor across content library, relevance over virality |
| 20 | 20-diandra-linkedin-strategy | Four-bucket intent portfolio, extraction-over-invention, body-first hooks, human-profile requirement |
| 21 | 21-google-business-profile-checklist | GBP conditional eligibility gate — probably ineligible if remote-only; honest redirect |
| 22 | 22-ben-heath-facebook-ads-small-budget | Paid Meta negative at tiny budget — the math; zero-budget prerequisites mapped |
| 23 | 23-construction-client-onboarding-wilkes | Supplier order-onboarding backbone, anti-silence OS, joint sales-to-fulfillment handoff |
| 24 | 24-luxury-client-experience-referrals | Certainty-made-visible luxury translation, indirect referral-environment design |
| 25 | 25-selling-to-rich-people-codie-sanchez | Certainty-against-consequence, diagnose-don't-describe, price-once, Point-Proof-Path |
| 26 | 26-cgn-6-step-marketing-strategy | 6-step sequencing with decay rates, featured plan-pricing page, AI-matchmaker buyer model |
| 27 | 27-bathroom-remodeling-9m-to-101m | Scaling case study — what NOT to copy yet; compliance flags; growth arithmetic |
| 28 | 28-30x40-architecture-clients | Buyer-side intelligence: how architects win work; become input to their trust machine |
| 29 | 29-pinterest-keyword-board-drip | Pinterest channel tactics (pending — orchestrator integrates) |
| 30 | 30-mike-andes-top-1-percent-playbook | Unit-economics/tracking discipline (pending — orchestrator integrates) |

## Cross-file linking convention

- PLAYBOOK.md lives at collection root and links INTO templates/ files by relative path.
- templates/ files cross-link each other only when load-bearing.
- FIRST-30-DAYS.md references both but stands alone day-by-day.
- The agent SKILL.md lives at collection root as `SKILL.md` (distinct from per-video SKILL.md files inside video folders).
- All files start with a short "What this is / who it is for / how to use" block.

## Voice and honesty rules

1. Imperative, direct, no marketing fluff. Write for the owner's marketing agent (an LLM) to execute.
2. Numbers must be the recalculated ones from the video docs, never the inflated originals.
3. Where teachers disagree, show both positions with citations, then pick one with a one-sentence reason.
4. Never invent the owner's facts: no fake company history, no invented years-in-business, no fabricated projects. Use placeholder brackets like `[your region]` where the owner must fill in.
5. Public repo — never include real lead/client/partner names, real prices, addresses or internal files.
6. Guarantees must be honest and operationally deliverable — capacity limits stated truthfully.
7. Where the correct answer is "we do not know," write that. LOW confidence is not a defect; false confidence is.
