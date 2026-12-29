# Game research: Roblox, Arcadian Days, farm games and the multiplayer worlds library

2026-12-28. For an agent picking up the game work. Start with the [multiplayer worlds library](../playbooks/notes/multiplayer-worlds-library.md). The catalog holds 3737 entries; this session added 36 in the first push (listed below) and 13 more for [powers](#added-later-elemental-and-spirit-powers), all `unverified-active`. Read upstream code before installing, and check the license before copying.

## The game
`SacredRebel/lemuria-worlds`, read at commit `cbe6fa8` and not changed. Three.js, React Three Fiber and Rapier. Online rooms, chat and voice are built, but `community/live-acceptance.json` says `accepted: false` and `docs/design/live.md` says closed, with no voice relay set up. Follow that repo's `AGENTS.md`.

## What landed
| Playbook | What it gives |
|---|---|
| [multiplayer-worlds-library](../playbooks/notes/multiplayer-worlds-library.md) ([page](../playbooks/notes/multiplayer-worlds-library.html)) | 25 movement types, 115 actions, 30 co-op missions, 18 quest shapes, 12 worlds, open code, free assets and a build order |
| [browser-farm-games-to-study](../playbooks/notes/browser-farm-games-to-study.md) ([page](../playbooks/notes/browser-farm-games-to-study.html)) | Browser farm games close to the owner's game, with license status |
| [arcadian-days-game-functions](../playbooks/notes/arcadian-days-game-functions.md) ([page](../playbooks/notes/arcadian-days-game-functions.html)) | The functions of the Arcadian Days game, to rebuild as our own |
| [roblox-game-with-claude-code](../playbooks/notes/roblox-game-with-claude-code.md) ([page](../playbooks/notes/roblox-game-with-claude-code.html)) | Building a Roblox game with Claude Code, from a Threads post |

Data for agents: [game-library.json](../playbooks/demos/game-library/game-library.json), built by [make_library.py](../playbooks/demos/game-library/make_library.py). The reel log has the two new social posts.

## Do next
1. Finish the live acceptance list in the game: two real accounts, outsider denied, blocking, rate limits, reconnect, voice relay.
2. Add ping, emotes and item handover between two players.
3. Build one co-op mission, Barn raising, and make it survive a disconnect.
4. Get the owner's approval before opening online rooms or voice.

## New tools: multiplayer, movement and quests
| id | Use it when | License |
|---|---|---|
| [levy-street-world-of-claudecraft](https://github.com/levy-street/world-of-claudecraft) | Use to study how to share one rules core between client, server and tests. | MIT |
| [iercann-notblox](https://github.com/iErcann/Notblox) | Use to study synced physics and entities in a browser game. | MIT |
| [voxelize-voxelize](https://github.com/voxelize/voxelize) | Use for shared block-building worlds. | MIT |
| [ill-inc-biomes-game](https://github.com/ill-inc/biomes-game) | Use to study the architecture of a large browser world. | MIT |
| [mozilla-browserquest](https://github.com/mozilla/BrowserQuest) | Use as a short, readable example of a web MMO. | MPL-2.0 (code; see licence file) |
| [kaetram-kaetram-open](https://github.com/Kaetram/Kaetram-Open) | Use to study MMO systems such as quests and items. | MPL-2.0 |
| [veloren-veloren](https://github.com/veloren/veloren) | Use for design ideas on travel and groups; copying its code requires GPL. | GPL-3.0 |
| [norio-ecctrl-vrm](https://github.com/norio/ecctrl-vrm) | Use to move custom humanoid avatars in React Three Fiber. | MIT |
| [qusaialbonni-three-sails](https://github.com/QusaiAlbonni/three-sails) | Use to study sailing movement. | MIT |
| [leeboardtools-bythelee](https://github.com/leeboardtools/bythelee) | Use for reference on wind and sail forces. | Apache-2.0 |
| [pawas-shrivastava-paraglider-sim](https://github.com/pawas-shrivastava/paraglider_sim) | Use to study gliding feel; read only, no licence. | unknown |
| [steffendx-gonorth](https://github.com/steffendx/GoNorth) | Use to organise many storylines and quests. | MIT |
| [boardgameio-boardgame-io](https://github.com/boardgameio/boardgame.io) | Use for table and card games inside a larger game. | MIT |
| [statelyai-xstate](https://github.com/statelyai/xstate) | Use to model quest, mission and creature states. | MIT |
| [justynroberts-mmo-world](https://github.com/justynroberts/mmo-world) | Use to study server tick, parties and load testing; read only, no licence. | unknown |
| [chenho1998-game-dev-skills](https://github.com/chenho1998/game-dev-skills) | Use to brief a coding agent on a Three.js game stack. | MIT |

## New tools: browser farm games
| id | Use it when | License |
|---|---|---|
| [wolfxxx-hollowbrook-farming](https://github.com/wolfxxx/farming) | Use to study how many life-game functions fit in a browser game without an engine. | unknown |
| [krasimirkralev-harvest-hollow](https://github.com/KrasimirKralev/harvest-hollow) | Use to study shared-world farming, saving and browser tests for a game. | MIT |
| [max-2004-123-cozy-meadow-farm](https://github.com/max-2004-123/Cozy_Meadow_Farm) | Use to study first-person farming, lighting and sound in the browser. | unknown |
| [0xel1yahu-meadowlight-farm](https://github.com/0xEl1yahu/meadowlight-farm) | Use to study testable game state, saving and replay. | unknown |
| [muammeryldrm42-farm-game](https://github.com/muammeryldrm42/farm-game) | Use to study economy, crafting queues and offline timers. | unknown |
| [stickn6-sunny-acres](https://github.com/stickn6/farmgame) | Use as a small, readable example of splitting game rules from drawing. | unknown |
| [carlomigueldy-harvest-haven](https://github.com/carlomigueldy/harvest-haven-threejs) | Use as a small licensed starting point for a browser farm loop. | MIT |

## New tools: Roblox
| id | Use it when | License |
|---|---|---|
| [chrrxs-robloxstudio-mcp](https://github.com/Chrrxs/robloxstudio-mcp) | Use when Studio's built-in MCP server lacks the debugging or profiling tools you need; try it on a test place. | MIT |
| [frrazer-roblox-game-boilerplate](https://github.com/frrazer/roblox-game-boilerplate) | Use to start a Roblox game from a structured base after rewriting its author-specific AGENTS.md. | Unlicense |
| [msayib-roblox-dev-skill](https://github.com/MSayib/roblox-dev-skill) | Use so a coding agent writes current Luau and checks engine APIs before using them. | MIT |
| [rojo-rbx-rojo](https://github.com/rojo-rbx/rojo) | Use when the whole project should live in Git or be built in CI, beyond what Script Sync covers. | MPL-2.0 |
| [madstudioroblox-profilestore](https://github.com/MadStudioRoblox/ProfileStore) | Use to save player progress without two servers writing the same profile. | Apache-2.0 |
| [tabooharmony-roblox-brain](https://github.com/TabooHarmony/roblox-brain) | Use when an agent already writes Luau but trips on Roblox-specific limits and defaults. | MIT |
| [kampfkarren-selene](https://github.com/Kampfkarren/selene) | Use to catch code mistakes before running a Roblox or Lua game. | MPL-2.0 |
| [johnnymorganz-stylua](https://github.com/JohnnyMorganz/StyLua) | Use to keep agent-written and hand-written Lua consistent. | MPL-2.0 |
| [johnnymorganz-luau-lsp](https://github.com/JohnnyMorganz/luau-lsp) | Use for autocomplete and type errors when editing Roblox code outside Studio. | MIT |
| [dphfox-fusion](https://github.com/dphfox/Fusion) | Use to build Roblox menus, shops and HUDs from state. | MIT |
| [upliftgames-wally](https://github.com/UpliftGames/wally) | Use to install and pin shared Luau packages. | MPL-2.0 |
| [rojo-rbx-rokit](https://github.com/rojo-rbx/rokit) | Use so every machine and agent runs the same Rojo, selene and Wally versions. | MIT |
| [1axen-blink](https://github.com/1Axen/blink) | Use when remote events cost too much bandwidth or need typed validation. | MIT |

## Added later: elemental and spirit powers
Read [elemental-and-spirit-powers](../playbooks/notes/elemental-and-spirit-powers.md) ([page](../playbooks/notes/elemental-and-spirit-powers.html)): 8 elements with 40 moves, 12 energy arts, 16 spirit and mind powers, 10 combos and an unlock path. Data: [powers-library.json](../playbooks/demos/powers-library/powers-library.json).

Build in this order: one energy bar and one ability as data with a test, then telekinesis on a stone two players both see, then telepathy (a blocked player must not reach you), then water plus fire for steam, then waypoint teleport. The server must treat teleport as a granted jump, or a speed or distance check may reject it. Powers are our own design: use original names, characters and art. Not run: any of these projects.

| id | Use it when | License |
|---|---|---|
| [achrefelouafi-avatarcastingabilitiesthreejs](https://github.com/achrefelouafi/AvatarCastingAbilitiesThreeJS) | Use as a starting point for elemental powers. | MIT |
| [achrefelouafi-linearabiltycastingthreejs](https://github.com/achrefelouafi/LinearAbiltyCastingThreeJS) | Use for aimed line and area spells. | MIT |
| [achrefelouafi-handcastabilitythreejs](https://github.com/achrefelouafi/HandCastAbilityThreeJS) | Use to study casting from the hand. | MIT |
| [achrefelouafi-abilitycastingthreejs](https://github.com/achrefelouafi/AbilityCastingThreeJS) | Use for ultimate abilities. | MIT |
| [achrefelouafi-waterthreejs](https://github.com/achrefelouafi/WaterThreeJS) | Use for water worlds and water powers. | MIT |
| [majidmanzarpour-threejs-vfx](https://github.com/majidmanzarpour/threejs-vfx) | Use to pick spell effects for many schools of magic. | MIT |
| [humpalumps-ultra-elements](https://github.com/Humpalumps/ultra-elements) | Use when spell effects must run on phones. | MIT |
| [waitlens-elemental-arena](https://github.com/waitlens/elemental-arena) | Use to see spell effects inside a game loop. | MIT |
| [parshvcrafts-naruto](https://github.com/ParshvCrafts/Naruto) | Use for optional webcam gesture casting. | MIT |
| [bunkerapps-jutsu-hero](https://github.com/bunkerapps/Jutsu-Hero) | Use to study seal timing; no commercial use. | PolyForm-Noncommercial-1.0.0 |
| [abrahamkong-chidori](https://github.com/AbrahamKong/chidori) | Use to study seal sequences; read only, no licence. | unknown |
| [tranek-gasdocumentation](https://github.com/tranek/GASDocumentation) | Use to design abilities, costs, cooldowns and status effects. | MIT |
| [vfxmake-vfx-threejs](https://github.com/vfxmake/vfx-threejs) | Use to play authored effects after reading the licence terms. | PolyForm-Shield-1.0.0 |

## Also pushed on 2026-12-28, before this handoff
| Commit | What |
|---|---|
| `818b2cc` | Game realism research: playbooks and 295 tools |
| `b8a95ff` | [Drawing-engine demo](../playbooks/demos/drawing-engine/README.md): 3D model to plans, sections and elevations |
| `5da9ab2` | Playbooks for [story as call to action](../playbooks/notes/story-as-call-to-action.md), [MotionBricks](../playbooks/notes/motionbricks-real-time-motion.md) and [drawings from a model](../playbooks/notes/drawings-from-a-3d-model.md), with 6 tools |

Earlier handoffs: [animation, reels and playbooks](2026-12-27-animation-reels-playbooks.md), [character moves](2026-12-27-character-moves.md), [Lemuria movement](2026-12-27-lemuria-movement.md), [multiplayer](2026-12-27-multiplayer.md), [tool list](2026-12-27-tool-list.md).

## Not checked
- No new third-party project was installed or run, and neither was the game.
- New entries had README or license checks only; art licenses were not checked.
- The Arcadian Days game was not played and its reel audio was not transcribed.
- Reddit searches returned little and video sites were not searched for the library.
- Mission, world and size lists in the library are design ideas and rough guesses.
