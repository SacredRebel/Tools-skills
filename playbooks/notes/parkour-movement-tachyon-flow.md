---
name: parkour-movement-tachyon-flow
title: Flowing third-person parkour, broken down into moves
description: A 56 second parkour gameplay reel broken into moves with game movement theory and the clips and kits that can rebuild them.
status: documented
captured: 2026-12-27
---
# Flowing third-person parkour, broken down into moves

## Summary
The reference is a reel of Tachyon Flow, a third-person parkour runner in development. The character never stops: each move ends where the next one can begin, and the camera explains what the body is doing. The move-by-move data, with timestamps and a stick figure for each move, is in [the move lab](../movement-db/index.html) and [MOVES.md](../movement-db/MOVES.md).

## When to use
- A character moves stiffly, stops between actions or feels like it slides
- Planning which animation clips to get for running, walls, vaults and flips
- Briefing an agent that will build or tune a character controller

## The working system
1. **Keep one running home state**: sprint is where every move starts and ends, at speed.
2. **Read the obstacle early**: check what is ahead (height, depth, ceiling, wall angle) before the body touches it.
3. **Pick the move from the world, not from a button per move**: jump near a wall becomes a wall run, crouch at speed becomes a slide.
4. **Commit the body before contact**: tilt toward a wall, reach for an edge, drop the hips before the overhang.
5. **Protect momentum**: each move keeps most of the speed; a landing may cost some, never all.
6. **Forgive the input**: accept a jump slightly after a ledge or slightly before the ground.
7. **Let the camera tell the story**: roll away from walls, pull in under ceilings, widen with speed, hold the horizon during flips.
8. **Hide the seams**: blend or warp clips to the real edge and carry leftover speed into the next clip.

## Tools
- `leta-gamedev` for free three.js parkour code and CC0 clips (no side wall run)
- `quaternius-universal-animation-library-2` for wall run, vault and slide clips; part of it is paid
- `ewer22-parkour-animation-pack` for a paid pack of parkour clips
- `virtuanista-parkour-template` for a third-person three.js starting point with wall run
- `starknightt-parapet` for reading a small first-person parkour game
- `godot-noshot-controller` for first-person parkour in Godot
- `dragon-fish-parkour-game` for tuning numbers only, because of its AGPL license
- `cinevva-animation-library` for previewing and retargeting free clips
- `cmu-motion-capture-library` for raw flips and vaults
- `100style-dataset` for walk and run personality, with credit
- `html-anything` for the move lab's page layout

## Claims
| Claim | Verdict | Why |
|---|---|---|
| The reel shows a playable third-person parkour runner | partly | The footage looks like gameplay and the reel asks for Steam wishlists; we did not play it |
| Free clips are enough to rebuild this feel | partly | The free file we read has slide, roll, climb and jump but no wall run; other wall run clips may be in paid tiers |
| Better clips alone will make movement smooth | misleading | The flow also depends on reading obstacles, keeping speed, forgiving input and the camera |

## Not seen
- The game's code, animation files, control scheme and real physics numbers
- Frames between samples: 0.5 second steps overall, 0.1 second steps around six fast moves
- Comments and any linked material
- The input names, starting values and stick figure poses are our own suggestions

## Agent instructions
1. Load `../movement-db/moves.json`; take the moves the game needs, starting with sprint, hurdle jump, slide and landing.
2. For Lemuria, read `../../workflows/character-movement-standard.md` first: research before code, and the owner approves a plan.
3. Check each clip's license at its source before downloading. Ask the owner before buying or installing anything.
4. Never extract models, animation or textures from someone else's game or video.

## Check
The move plays on a test course at speed with no visible stop between it and the next move, the feet do not slide, and the owner plays it and says yes.

## Sources
- https://www.instagram.com/reel/Df_YR0yzQNw/ (seen 2026-12-27, frames sampled in a browser)
- https://80.lv/articles/tachyon-flow-parkour-game-just-got-even-smoother (names the developer, search result read 2026-12-27)
- https://github.com/Lahmacunbey1/Leta-gamedev (parkour guide and clip file read 2026-12-27)
