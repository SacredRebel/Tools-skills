---
name: character-movement-fifteen-words
title: Fifteen words that make a game character move properly
description: The fifteen movement terms from a Wukong comparison video, what each means, and which the Lemuria game already has.
status: documented
captured: 2026-12-29
---
# Fifteen words that make a game character move properly

## Summary
A video shows the same monkey warrior twice: a first AI attempt, and one improved in fifteen named steps. Asking for smoother movement gives an AI little to act on, while each of these words names one thing that can be built, switched on and checked.

## When to use
- A character glides, pops between moves or lands like a statue.
- You want parkour or combat that reads as weight and intent.

## The working system
1. **Keep a copy**: leave one unchanged character beside the new one.
2. **Add one word**: build only that behaviour, with a switch.
3. **Record**: capture both from the side and from behind.
4. **Measure**: note frame time on the weakest target device.
5. **Keep or drop**: keep it only if the difference is visible.

### The fifteen
| Word | What you see | What to tell the agent |
|---|---|---|
| Gait | a real stride, heel then toe | pick walk, jog and run by speed and keep the legs in step when blending |
| Foot locking | each foot stays where it lands | pin a planted foot and solve the leg to it |
| Counter-rotation | shoulders twist against hips | turn chest opposite to hips during the stride |
| Overlapping action | feathers and cape arrive late | drive cape, hair and tail with springs that lag the body |
| Additive lean | the body tips into turns | layer lean from turn rate and acceleration over the clip |
| Stride warping | steps lengthen with speed | stretch foot placement along the movement direction |
| Anticipation | a crouch before the jump | play a short wind-up and apply lift at its end |
| Hang time | a float at the top | lower gravity while vertical speed is near zero |
| Landing recovery | knees absorb the landing | dip the hips by fall speed, then ease back up |
| Motion warping | a dive fits the rail it clears | bend the clip's root path so it ends on the target |
| Surface normal | a wall becomes the floor | align the body to the surface it runs on |
| Hand IK | hands meet the thing touched | solve the arm to the contact point |
| Inertialization | one move melts into the next | switch clips at once and fade out the pose difference with a spring |
| Kinetic chain | a swing starts at the foot | time foot, hips, chest, arm, weapon in that order |
| Active ragdoll | the body folds around a hit | physics joints pulled toward the animation pose |

### In the Lemuria game (read at commit cbe6fa8, not run)
| Word | Found in code |
|---|---|
| Gait | yes: speed-picked clips, phase matched (`avatar-pack/gait.ts`, `person-body.ts`) |
| Foot locking | yes (`avatar-pack/body-layer.ts`) |
| Additive lean | yes, into starts, stops and turns (`body-layer.ts`) |
| Hand IK | yes, two-bone reach (`body-layer.ts`) |
| Surface normal | feet only; no whole-body wall alignment found |
| Landing recovery | a `jumpLand` state exists |
| Anticipation | a `jumpStart` clip exists, but plays after lift-off; no wind-up found |
| Stride warping | not found; playback rate follows speed instead |
| Hang time | not found in `worlds/living-earth/movement.ts`; gravity is constant |
| Inertialization | not found; clips crossfade |
| Motion warping, active ragdoll | not found |
| Counter-rotation, overlapping action, kinetic chain | not checked; may be inside the captured clips |

The game also has late-jump and early-jump forgiveness, which the video does not mention.

## Tools
- `orangeduck-spring-it-on` springs and the idea behind inertialization.
- `orangeduck-motion-matching` choosing the best captured frame for the movement asked.
- `dimforge-rapier` physics joints for ragdoll.

## Claims
| Claim | Verdict | Why |
|---|---|---|
| Naming the behaviour gets better results than asking for smoother | sound | Each word describes something specific that can be built and tested. |
| The same character improves through fifteen steps with only movement changed | unverifiable | Seen as video; no build was available. |
| The video was made with Opus 5.6, Blender, a picture-to-3D tool and motion capture | unverifiable | Stated in the creator's caption. |

## Not seen
- The fifteen full prompts are sent to people who comment; they were not collected.
- The audio was not transcribed.
- The "What to tell the agent" column is my own advice, not the creator's prompts.

## Agent instructions
1. Start with the gaps in the game table, not the ones already built.
2. Order by how often players see it: hang time, anticipation, inertialization, then cape springs.
3. Hang time and anticipation change how jumping feels, so ask the owner first.
4. One switch per word; show a before and after recording.

## Check
Each added word has a switch, is visible in a side-by-side recording, keeps feet from sliding and holds frame time on the weakest device.

## Sources
- https://www.instagram.com/reel/DhibK6mTDEv/ (caption and frames read on 2026-12-29)
