---
name: browser-farm-games-to-study
title: Cozy games to study for a browser game
description: Browser farm games with public code, and larger games worth studying for one idea each, with what each one adds to a cozy exploration game and whether its code may be reused.
status: documented
captured: 2026-12-28
---
# Cozy games to study for a browser game

## Summary
A companion to the Arcadian Days function list, for a browser game built without an engine. The browser games below publish their code and use Three.js. Only two have an MIT licence file; treat the rest as something to play and read, not to copy.

## When to use
- Looking for more functions to add to a cozy browser game
- Checking how someone else built a system in plain web code
- Do not copy code or art from a repo with no licence

## The working system
1. **Play it**: spend twenty minutes and write down one function you want.
2. **Check the licence**: decide whether you may copy or only learn.
3. **Read one system**: find the file for that function.
4. **Write your own spec**: what it does, data it keeps, how you test it.
5. **Build and playtest**: one function at a time.

## Browser games with public code
| Game | Study it for | Reuse code? |
|---|---|---|
| [Hollowbrook](https://wolfxxx.github.io/farming/) | Seasons, fishing, mine, cooking, villagers, festivals | No licence file; ask the author |
| [Sunnybrook Farm](https://max-2004-123.github.io/Cozy_Meadow_Farm/) | First-person view, animals, lighting, sound | No licence file |
| [Harness Hollow](https://github.com/KrasimirKralev/harvest-hollow) | Two players on one farm, tests | Yes, MIT |
| [Meadowlight Farm](https://meadowlight-farm-3d.vercel.app) | Game state you can test and replay | No licence file |
| [Talons Farm](https://github.com/muammeryldrm42/farm-game) | Production chains, orders, offline progress | No licence file |
| [Sunny Acres](https://github.com/stickn6/farmgame) | Rules kept apart from drawing | No licence file |
| [Harvest Haven](https://github.com/carlomigueldy/harvest-haven-threejs) | A small complete farm loop | Yes, MIT |

## Larger games to study
These are commercial games with no code to read; study the design. The ideas come from general knowledge and a similar-games list, not from playing them here.

| Game | One idea to take |
|---|---|
| A Short Hike | A small dense world with one clear far goal |
| Eastshade | Quests driven by looking and painting instead of combat |
| Caravan SandWitch | Exploration that upgrades your way of getting around |

## Staying without an engine
1. Keep game rules and state in modules that never draw anything.
2. Put items, crops and quests in data files.
3. Save one versioned object and write a migration when it changes.
4. Test the rules without a browser.
5. Reuse Three.js for drawing and add a library only when you meet its problem.

## Tools
`wolfxxx-hollowbrook-farming`, `krasimirkralev-harvest-hollow`, `max-2004-123-cozy-meadow-farm`, `0xel1yahu-meadowlight-farm`, `muammeryldrm42-farm-game`, `stickn6-sunny-acres`, `carlomigueldy-harvest-haven`

## Claims
| Claim | Verdict | Why |
|---|---|---|
| These games have the listed functions | partly | Taken from each README and not played |
| Public code is free to reuse | misleading | Without a licence, reuse is not granted |

## Not seen
- None of the games were played or run
- Code quality was not reviewed; most repos are a few weeks or months old

## Agent instructions
1. Ask whether the user's game is 2D or 3D and read its code first.
2. Copy only from repos with a licence, and keep the notice.
3. Add one function at a time and test it.

## Check
- Each borrowed idea has a short spec and a test
- Any copied code has its licence notice

## Sources
- https://github.com/wolfxxx/farming
- https://github.com/KrasimirKralev/harvest-hollow
- https://github.com/max-2004-123/Cozy_Meadow_Farm
- https://github.com/0xEl1yahu/meadowlight-farm
- https://github.com/muammeryldrm42/farm-game
- https://github.com/stickn6/farmgame
- https://github.com/carlomigueldy/harvest-haven-threejs
- https://gamebrain.co/games-like/arcadian-days
