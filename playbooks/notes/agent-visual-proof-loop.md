---
name: agent-visual-proof-loop
title: Proving a realism change: critic loop, image diff and frame cost
description: How an agent captures, compares and judges screenshots and frame times so a realism change is shown rather than claimed, including on a PC without a graphics card.
status: documented
captured: 2026-12-27
---
# Proving a realism change: critic loop, image diff and frame cost

## Summary
Two different checks are needed. A pixel diff shows that something changed or broke; a fresh judge looking at current against target shows whether it got better. Frame cost is a third number and only counts on real hardware.

## When to use
- Any graphics change an agent claims as an improvement.
- Realism work that has stalled.

## The working system
1. **Make capture repeatable**: fixed viewport, camera pose, seed and time; wait for assets to settle.
2. **Record the renderer**: read the WebGL renderer string so software rendering (SwiftShader) is never mistaken for a GPU.
3. **Diff for regressions**: compare untouched views against baselines.
4. **Judge for quality**: a fresh subagent gets current, target, previous shot and previous verdict.
5. **Score with gates**: shape up to 3, light and colour up to 5, materials up to 7, fine detail up to 9; no tier opens until the one below passes.
6. **Change course on a stall**: no one-point gain in two rounds means change lighting model, asset strategy or composition, not more tweaks.
7. **Measure cost**: frame time and draw calls on the target device; optimise if the look passes but the speed does not.

### How to build it
| Item | How | What to tell the agent |
|---|---|---|
| Headless capture without GPU | Chrome flags `--use-angle=swiftshader --enable-unsafe-swiftshader` | use software rendering to judge looks, never speed |
| Blank captures | some setups return white from page screenshots; then read the canvas in the same task as the render | test both capture paths once and keep the one that works |
| Baselines | Playwright `toHaveScreenshot`, `threshold` default 0.2, `maxDiffPixels` | make baselines and runs on the same machine and browser |
| Judge output | score, highest tier passed, landed/partial/not done, blocking items, at most four directives with sizes | reject vague notes such as looks fake |
| Frame capture | stats-gl or r3f-perf report; Spector.js to open one expensive frame | log p95 frame time and draw calls with every screenshot |

## Tools
- `achimala-dream-loop` the gated critic loop as a skill.
- `microsoft-playwright` capture and baselines.
- `microsoft-playwright-tohavescreenshot` snapshot options.
- `paprika3d-headless-guide` no-GPU flags and renderer detection.
- `paprika3d-blender-match` reference difference map with region grid.
- `dmitriygolub-threejs-devtools-mcp` live tweaking and frame capture.
- `mapbox-pixelmatch` small pixel diff.
- `dmtrkovalenko-odiff` fast diff.
- `nvlabs-flip` perceptual difference.
- `renaudrohlinger-stats-gl` timings.
- `utsuboco-r3f-perf` timings in R3F.
- `babylonjs-spector-js` draw call capture.

## Claims
| Claim | Verdict | Why |
|---|---|---|
| A fresh-context judge beats the builder judging itself | sound | Both dream-loop and the OpenEyes Blender skills are built on it; it is a design practice, not a measured result. |
| A score of 8 means the work is done | partly | It is dream-loop's stop rule and depends on the judge model. |
| Software-rendered frame rates predict real ones | misleading | SwiftShader runs on the CPU. |

## Not seen
- dream-loop's own SKILL.md (404 at the guessed path); the ladder comes from the Hermes Agent copy of its docs.
- No tool here was run.

## Agent instructions
1. Never report an improvement without the two images and the judge's verdict.
2. Keep baselines, rounds and verdicts in one folder outside the shipped build.
3. Say which renderer drew each shot.
4. Revert only the change that caused a drop of a point or more.

## Check
Rerunning the capture script on an unchanged build gives a near-zero diff; every claimed gain has a score rise and a stated frame cost.

## Sources
- https://hermesagent.com/docs/user-guide/skills/optional/creative/creative-dream-loop (loop, gates and stop rules, read on 2026-12-27)
- https://github.com/achimala/dream-loop (overview and requirements, read on 2026-12-27)
- https://paprika3d.com/docs/guides/run-threejs-headless-chrome-without-gpu (flags, read on 2026-12-27)
- https://playwright.dev/docs/test-snapshots (snapshot behaviour, read on 2026-12-27)
- https://github.com/ben-hockley/GTA-Newport/issues/3 (blank-screenshot report, seen as a search summary on 2026-12-27)
