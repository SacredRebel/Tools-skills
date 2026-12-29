---
name: content-two-gate-quality-loop
title: Two quality gates for AI-made content
description: A research, judge, write and re-judge loop for short posts with Claude, taken from a spoken whiteboard reel, with a teardown of the reel and a runnable skill.
status: documented
captured: 2026-12-29
---
# Two quality gates for AI-made content

## Summary
Randa Carrabba's point is that an AI asked straight for content produces rubbish, and research alone does not fix it. The fix is written standards applied twice: once to the research before anything is written, and again to the finished draft. She draws the judge as a "short form director" that can say no, approve, or send corrections back. She does not show the standards themselves, which are the part that decides the quality.

## When to use
- Making a steady stream of short posts that should attract buyers, not just views.
- Turning someone else's post that worked into your own version without copying it.
- Any AI output where a first draft tends to be generic.

## The working system
1. **Brief**: say what you want and for whom, for example content that attracts buyers.
2. **Research**: collect what has worked, both other people's posts and your own.
3. **Judge the idea**: a director role scores it against your standards and says yes or no before any writing.
4. **Create**: write the post only for ideas that passed.
5. **Judge the draft**: the same director checks the draft against the standards and lists corrections.
6. **Revise**: send it back, fix, and check again.
7. **Post**: publish only what passed both gates.

### Her four levels
| What you do | Her verdict |
|---|---|
| Ask Claude for content | triple garbage |
| Claude researches, then writes | still triple garbage |
| Research, then quality standards, then writes | double garbage |
| Research, standards, writes, then the draft is checked against standards | money |

### What the caption adds
| Point | Meaning |
|---|---|
| Borrowed idea, own version | She credits therealbrianmark, who built his on Grok; hers is on Claude |
| Flag and filter | Posts worth studying are flagged, run through her messaging and creation standards, and given a green light or a no |
| Explain why it works | The system breaks down the reason before rebuilding it for her buyer |
| Tie to an offer | Content is traced back to something she sells |

### The reel as a piece of content
| Beat | What happens | Job |
|---|---|---|
| First second | On-screen line promising followers and views from a Claude content skill | Result first |
| Opening words | Says using Claude for content gives garbage | Challenges what the viewer already does |
| Ladder | Four versions of the process, each a little less bad | Keeps people watching for the last rung |
| Proof | Follower chart laid over the whiteboard | Backs the claim |
| Simple retelling | Stick figure, explained as if to a ten-year-old | Makes it feel doable |
| Ask | Comment a word for a free live class on January 22 | One clear action |

The props do work too: a pink room, a marker board, a fluffy pointer and one presenter. It looks hand-made and is easy to recognise.

## Tools
No tool is needed beyond the assistant you already use. The runnable version is in [the two-gate skill](../skills/04_content-two-gates/SKILL.html), with a [standards template](../skills/04_content-two-gates/standards-template.md) to fill in.

## Claims
| Claim | Verdict | Why |
|---|---|---|
| A written standard and a second review pass beat a bare prompt | sound | A clear bar and a separate check remove generic and unsupported lines; the size of the gain is not measured here. |
| 50,000 new followers in 90 days | partly | The on-screen dashboard shows 49,627 net followers over 90 days; it cannot be verified, and nothing shows the loop caused it. |
| 3.5 million views in 7 days, 9.7 million in 90 days | unverifiable | Spoken, written and overlaid; no views dashboard is shown. |
| This system gets you followers and money | unverifiable | No before-and-after comparison, and no revenue is shown. |

## Not seen
- Her standards, scoring rules, prompts and skill file. They are presumably taught in the class.
- The class itself; nothing was signed up for.
- The original post by therealbrianmark.
- The skill in this repo is our own build of the drawn loop. The scorecard, hard fails, revision limit and results log are our additions.

## Agent instructions
1. Read the owner's standards file before anything else. If it is empty, fill it in with them first; do not invent their buyer, offer or numbers.
2. Run the judge as a separate agent or a fresh chat that sees only the standards and the work, so the writer does not grade itself.
3. Let the judge refuse. Report refused ideas with the reason.
4. Borrow the structure and the reason a post worked, never its wording or footage, and credit the source.
5. Reject any number, testimonial or result the owner cannot show.
6. Draft only. Never post, comment or send without the owner's yes.

## Check
Each post has a written yes from both gates, every factual line has a source the owner accepts, borrowed ideas name their origin, and the owner approved it.

## Sources
- https://www.instagram.com/reel/Dhg4_AVN6a0/ (randacarrabba, seen 2026-12-29: caption, sampled frames and transcribed speech)
