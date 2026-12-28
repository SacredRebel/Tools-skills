---
name: prompting-agents-for-game-graphics
title: How to direct a coding agent to make graphics look real
description: A loop of small named steps, screenshots, a reference target and a separate critic for agent-built game visuals.
status: documented
captured: 2026-12-27
---
# How to direct a coding agent to make graphics look real

## Summary
Asking an agent for "realistic graphics" gives guesses. What write-ups repeat: give it eyes (screenshots), a fixed target, one change at a time, a rules file, and a judge that sees the picture and not the code.

## When to use
- Any graphics task handed to an agent.
- The agent says it improved something and you cannot see it.

## The working system
1. **Write the look**: a short LOOK.md with reference images, time of day, palette, camera and device.
2. **Name techniques**: ask for tone mapping, HDRI light, contact shadows, not just "better".
3. **One step per turn**: build, run, screenshot the same camera.
4. **Fresh critic**: a second agent scores screenshot against target, composition first, detail last.
5. **Prove it**: console clean, frame time, draw calls, before and after images.
6. **Keep traps**: record mistakes that cost time and the fix.

### How to build it
| Item | How | What to tell the agent |
|---|---|---|
| Rules file | pinned Three.js version, delta time, dispose resources, current API names | follow the project rules file and do not use removed APIs |
| Screenshot loop | Playwright or a capture script | run the game, capture this camera, open the image and list what still differs from the reference |
| Critic | no source access, latest image plus target | score shape first; do not polish detail while composition is wrong |
| Scope | explicit geometry, materials, lights, camera | here are the surfaces, colours, light types and camera distance |
| Toggles | every effect switchable | add a switch for this so I can compare |
| Honesty | no claim without an image | never say it is fixed until you have seen it in a capture |

## Tools
- `majidmanzarpour-threejs-game-skills` ready-made graphics and QA skills.
- `achimala-dream-loop` target image plus critic loop.
- `alphasignal-dream-loop-writeup` how that loop works.
- `threejsresources-vibe-code-guide` prompting and verification advice.
- `github-microsoft-playwright-mcp` browser control and screenshots.
- `cloudai-x-threejs-skills` Three.js reference skills.
- `gamedev-skills-awesome-gamedev-agent-skills` more game skills.

## Claims
| Claim | Verdict | Why |
|---|---|---|
| Screenshot feedback improves agent visual work | sound | Several independent guides and two skill packs rely on it |
| Small single-feature steps work better than one big prompt | sound | Repeated across many write-ups, though anecdotal |
| A critic that sees only the image judges better | partly | Argued by dream-loop and one other author; no measured comparison seen |
| An agent can reach AAA visuals with the right skill | misleading | Skill and repo wording; their own checks do not prove visual quality and taste stays with a person |
| There is a tested prompt recipe for photorealism | unverifiable | None found |

## Not seen
- Skill packs were not installed or run.
- dream-loop is reported as tested with one model and agent only.
- Screenshots from a machine without a GPU or from headless software rendering may differ from players' screens; my inference.
- No substantial Hacker News or Reddit discussion on this was retrieved.

## Agent instructions
1. Start by restating the target look and asking for a reference if missing.
2. Change one thing, capture, compare, keep or revert.
3. Report what you could not verify visually.
4. Do not use paid asset APIs without asking.

## Check
Before and after images from the same camera show the change named in the report, the console has no errors and frame time is stated.

## Sources
- https://threejsresources.com/blog/vibe-code-3d-browser-game-claude-three-js (guide, read on 2026-12-27)
- https://github.com/majidmanzarpour/threejs-game-skills (skill pack, read on 2026-12-27)
- https://alphasignal.ai/news/dream-loop-gives-coding-agents-a-gated-critic-loop-for-aaa-3d-visuals (critic loop, read on 2026-12-27)
- https://agihunt.info/en/p/1a213d708ff7b3f04f85e4f12c6 (title and teaser only of a 5-step workflow, read on 2026-12-27)
- https://gamesbyai.win/guides/threejs-with-ai-agents/ (guide, search summary seen on 2026-12-27)
