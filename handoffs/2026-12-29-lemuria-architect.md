# Handoff: Lemuria architect

Date: 2026-12-29 (America/Los_Angeles). Repo: https://github.com/SacredRebel/Tools-skills (branch `main`).
For: the agent planning `SacredRebel/lemuria-worlds`. Catalog: 3768 entries in `catalog/tools.json`.

## Rules first
- Read `AGENTS.md` here, then the game repo's `AGENTS.md`; the game's rules win for game code.
- No tool below was installed or run. Read upstream code and the licence before using one.
- `unknown` licence means study only, no copying. GPL and non-commercial licences need the owner's yes.
- Ask the owner before adding a dependency, changing how a control feels, opening online rooms or voice, turning on a camera, or paying for anything.

## The game today
Read at commit `cbe6fa8` (still the latest on 2026-12-29). Already installed, so do not add again: three 0.176,
React Three Fiber, drei, Rapier, ecctrl, recast-navigation, three-pathfinding, postprocessing, Supabase,
glTF-Transform, meshoptimizer, KTX2.

Much of the graphics work is also in place (quality tiers, cascaded shadows, ambient occlusion, bloom, foliage,
water). See the table in [the realism handoff](2026-12-28-realism-guide.md) before proposing graphics work.

## Plan, in order
| # | Work | Read | Try first |
|---|---|---|---|
| 1 | One smooth movement standard in every world (the owner's top priority) | [lemuria movement brief](2026-12-27-lemuria-movement.md), [character-movement-fifteen-words](../playbooks/notes/character-movement-fifteen-words.md) | `orangeduck-spring-it-on`: blend between clips, then cape and hair springs |
| 2 | Measure the slowest scene, then fix only what the numbers show | [game-optimisation-ten-prompts](../playbooks/notes/game-optimisation-ten-prompts.md) | frame times on a phone preset |
| 3 | Finish live multiplayer acceptance, then ping, emotes, item handover, one co-op mission | [game research handoff](2026-12-28-game-research.md), [multiplayer-worlds-library](../playbooks/notes/multiplayer-worlds-library.md) | `statelyai-xstate`, `levy-street-world-of-claudecraft` |
| 4 | Look: rim light first, one change at a time | [realism handoff](2026-12-28-realism-guide.md) | screenshots and frame times on Low and High |
| 5 | Story characters' mouths and moods | [face handoff](2026-12-28-face-animation.md) | what the game has, before any library |
| 6 | Powers: one energy bar and one ability as data, then telekinesis | [elemental-and-spirit-powers](../playbooks/notes/elemental-and-spirit-powers.md) | `achrefelouafi-avatarcastingabilitiesthreejs` |
| 7 | More character variety | licence notes below | `azakhary-humanoit` (check each exported asset) |
| 8 | Added 2026-12-30: a character built from code, and pace targets for step 1 | [character from code](../playbooks/notes/character-built-from-code.md) | `andrewtdiz-anime-pilot` |

Step 1 is research before code: the movement brief says to stop with a plan and wait for the owner's yes.

## Prompt to copy
```
Read handoffs/2026-12-29-lemuria-architect.md in SacredRebel/Tools-skills.
Pull the latest lemuria-worlds and check the handoff against the code.
Do step 1 as research only: audit movement in every world, give me a plain plan, and wait for my yes.
```

## All new game tools, 28 and 29 December (76)
### Movement and animation (5)
| Tool | Use it when | Licence |
|---|---|---|
| [nvlabs-motionbricks](https://github.com/NVlabs/motionbricks) | Use to generate transitions, locomotion and object interactions from target poses on an NVIDIA GPU. | Apache-2.0 |
| [localai-org-motion-bricks-cpp](https://github.com/localai-org/motion-bricks.cpp) | Use to run the G1 motion model without Python or an NVIDIA GPU. | Apache-2.0 |
| [natchster-motionbricks-mlx](https://github.com/natchster/motionbricks-mlx) | Use to try the MotionBricks runtime interface on a Mac. | unknown |
| [norio-ecctrl-vrm](https://github.com/norio/ecctrl-vrm) | Use to move custom humanoid avatars in React Three Fiber. | MIT |
| [orangeduck-spring-it-on](https://github.com/orangeduck/Spring-It-On) | Use when animation changes pop or feel stiff and you want the underlying formulas. | MIT |

### Talking faces and characters (5)
| Tool | Use it when | Licence |
|---|---|---|
| [wass08-wawa-lipsync](https://github.com/wass08/wawa-lipsync) | Use to make a 3D or 2D character's mouth follow recorded or live speech in a web app. | MIT |
| [met4citizen-headaudio](https://github.com/met4citizen/HeadAudio) | Use when live voice needs better mouth shapes than a volume or frequency-band estimate. | MIT |
| [mrxz-wlipsync](https://github.com/mrxz/wLipSync) | Use for browser lip sync that can be calibrated to a particular voice. | MIT |
| [alysachan830-aniface](https://github.com/alysachan830/aniface) | Use as a starting point for optional webcam expressions on a player's avatar. | MIT |
| [azakhary-humanoit](https://github.com/azakhary/humanoit) | Use to make character variants; read LICENSES.md for each asset you export. | MIT (code); art and most assets excluded |

### Textures and materials (6)
| Tool | Use it when | Licence |
|---|---|---|
| [vinicortez-vibetexturedesigner](https://github.com/ViniCortez/VibeTextureDesigner) | Use when a model needs believable wear and materials and Blender is available. | MIT |
| [kim2091-patina-toolset](https://github.com/Kim2091/patina-toolset) | Use to make editable, tileable materials that no free library has. | Apache-2.0 |
| [donaldtuttle-artifexia3d](https://github.com/donaldtuttle/artifexia3d) | Use to turn a photo of a real surface into game materials. | MIT |
| [cbevss-procedural-texture-generation](https://github.com/cbevss/claude-procedural-texture-generation) | Use for original seamless materials with no downloads or photographs. | MIT |
| [kim2091-pbrify-remix](https://github.com/Kim2091/PBRify_Remix) | Use to give an old flat colour texture depth and roughness. | CC0-1.0 |
| [armory3d-armorpaint](https://github.com/armory3d/armortools) | Use to hand-paint wear, decals and materials on a model. | zlib |

### Sky, weather, water, speed (7)
| Tool | Use it when | Licence |
|---|---|---|
| [achrefelouafi-waterthreejs](https://github.com/achrefelouafi/WaterThreeJS) | Use for water worlds and water powers. | MIT |
| [maxliebscher-allweatherjs](https://github.com/maxliebscher/AllWeatherJS) | Use to give an outdoor game one weather system that drives sky, rain, wind and sound. | MIT |
| [2600th-web-ocean-3d](https://github.com/2600th/web-ocean-3d) | Use as reference code for sea and island scenes on strong hardware. | MIT |
| [reed-soul-seedocean](https://github.com/reed-soul/SeedOcean) | Use to drop a configurable ocean into a scene after testing its frame cost. | MIT |
| [baditaflorin-threejs-water-free](https://github.com/baditaflorin/threejs-water-free) | Use as a second ocean option when you want a small TSL implementation. | MIT |
| [ck42bb-procedural-clouds-threejs](https://github.com/CK42BB/procedural-clouds-threejs) | Use when the sky looks empty or flat. | MIT |
| [pmndrs-upscaler](https://github.com/pmndrs/upscaler) | Use on a WebGPU project that is limited by pixel cost; it has no WebGL fallback. | MIT |

### Worlds and 3D assets (3)
| Tool | Use it when | Licence |
|---|---|---|
| [vvoovv-blosm](https://github.com/vvoovv/blosm) | Use to block out a city or landscape from real map data; check map and imagery terms before shipping anything. | unknown |
| [wgsxm-partcrafter](https://github.com/wgsxm/PartCrafter) | Use when a generated prop or vehicle needs parts that move or swap, and a suitable GPU is available. | MIT |
| [openmoonray-moonray](https://github.com/OpenMoonRay/openmoonray) | Use for offline film-quality renders such as trailers or key art; it does not run in a browser game. | Apache-2.0 |

### Powers and effects (12)
| Tool | Use it when | Licence |
|---|---|---|
| [achrefelouafi-avatarcastingabilitiesthreejs](https://github.com/achrefelouafi/AvatarCastingAbilitiesThreeJS) | Use as a starting point for elemental powers. | MIT |
| [achrefelouafi-linearabiltycastingthreejs](https://github.com/achrefelouafi/LinearAbiltyCastingThreeJS) | Use for aimed line and area spells. | MIT |
| [achrefelouafi-handcastabilitythreejs](https://github.com/achrefelouafi/HandCastAbilityThreeJS) | Use to study casting from the hand. | MIT |
| [achrefelouafi-abilitycastingthreejs](https://github.com/achrefelouafi/AbilityCastingThreeJS) | Use for ultimate abilities. | MIT |
| [majidmanzarpour-threejs-vfx](https://github.com/majidmanzarpour/threejs-vfx) | Use to pick spell effects for many schools of magic. | MIT |
| [humpalumps-ultra-elements](https://github.com/Humpalumps/ultra-elements) | Use when spell effects must run on phones. | MIT |
| [waitlens-elemental-arena](https://github.com/waitlens/elemental-arena) | Use to see spell effects inside a game loop. | MIT |
| [parshvcrafts-naruto](https://github.com/ParshvCrafts/Naruto) | Use for optional webcam gesture casting. | MIT |
| [bunkerapps-jutsu-hero](https://github.com/bunkerapps/Jutsu-Hero) | Use to study seal timing; no commercial use. | PolyForm-Noncommercial-1.0.0 |
| [abrahamkong-chidori](https://github.com/AbrahamKong/chidori) | Use to study seal sequences; read only, no licence. | unknown |
| [tranek-gasdocumentation](https://github.com/tranek/GASDocumentation) | Use to design abilities, costs, cooldowns and status effects. | MIT |
| [vfxmake-vfx-threejs](https://github.com/vfxmake/vfx-threejs) | Use to play authored effects after reading the licence terms. | PolyForm-Shield-1.0.0 |

### Multiplayer, quests and vehicles (14)
| Tool | Use it when | Licence |
|---|---|---|
| [levy-street-world-of-claudecraft](https://github.com/levy-street/world-of-claudecraft) | Use to study how to share one rules core between client, server and tests. | MIT |
| [iercann-notblox](https://github.com/iErcann/Notblox) | Use to study synced physics and entities in a browser game. | MIT |
| [voxelize-voxelize](https://github.com/voxelize/voxelize) | Use for shared block-building worlds. | MIT |
| [ill-inc-biomes-game](https://github.com/ill-inc/biomes-game) | Use to study the architecture of a large browser world. | MIT |
| [mozilla-browserquest](https://github.com/mozilla/BrowserQuest) | Use as a short, readable example of a web MMO. | MPL-2.0 (code; see licence file) |
| [kaetram-kaetram-open](https://github.com/Kaetram/Kaetram-Open) | Use to study MMO systems such as quests and items. | MPL-2.0 |
| [veloren-veloren](https://github.com/veloren/veloren) | Use for design ideas on travel and groups; copying its code requires GPL. | GPL-3.0 |
| [qusaialbonni-three-sails](https://github.com/QusaiAlbonni/three-sails) | Use to study sailing movement. | MIT |
| [leeboardtools-bythelee](https://github.com/leeboardtools/bythelee) | Use for reference on wind and sail forces. | Apache-2.0 |
| [pawas-shrivastava-paraglider-sim](https://github.com/pawas-shrivastava/paraglider_sim) | Use to study gliding feel; read only, no licence. | unknown |
| [steffendx-gonorth](https://github.com/steffendx/GoNorth) | Use to organise many storylines and quests. | MIT |
| [boardgameio-boardgame-io](https://github.com/boardgameio/boardgame.io) | Use for table and card games inside a larger game. | MIT |
| [statelyai-xstate](https://github.com/statelyai/xstate) | Use to model quest, mission and creature states. | MIT |
| [justynroberts-mmo-world](https://github.com/justynroberts/mmo-world) | Use to study server tick, parties and load testing; read only, no licence. | unknown |

### Farm and ranch games to study (7)
| Tool | Use it when | Licence |
|---|---|---|
| [wolfxxx-hollowbrook-farming](https://github.com/wolfxxx/farming) | Use to study how many life-game functions fit in a browser game without an engine. | unknown |
| [krasimirkralev-harvest-hollow](https://github.com/KrasimirKralev/harvest-hollow) | Use to study shared-world farming, saving and browser tests for a game. | MIT |
| [max-2004-123-cozy-meadow-farm](https://github.com/max-2004-123/Cozy_Meadow_Farm) | Use to study first-person farming, lighting and sound in the browser. | unknown |
| [0xel1yahu-meadowlight-farm](https://github.com/0xEl1yahu/meadowlight-farm) | Use to study testable game state, saving and replay. | unknown |
| [muammeryldrm42-farm-game](https://github.com/muammeryldrm42/farm-game) | Use to study economy, crafting queues and offline timers. | unknown |
| [stickn6-sunny-acres](https://github.com/stickn6/farmgame) | Use as a small, readable example of splitting game rules from drawing. | unknown |
| [carlomigueldy-harvest-haven](https://github.com/carlomigueldy/harvest-haven-threejs) | Use as a small licensed starting point for a browser farm loop. | MIT |

### Method, sound and references (4)
| Tool | Use it when | Licence |
|---|---|---|
| [chenho1998-game-dev-skills](https://github.com/chenho1998/game-dev-skills) | Use to brief a coding agent on a Three.js game stack. | MIT |
| [junaedkhandakar-game-dev-skill](https://github.com/junaedkhandakar/game-dev-skill) | Use as a checklist of realism upgrades for a browser game; ask the author about reuse before copying code. | unknown |
| [syydaniel-awesome-code-animation](https://github.com/syydaniel/awesome-code-animation) | Use to find a project that already produces a look you want. | CC0-1.0 |
| [epidemic-sound](https://www.epidemicsound.com/) | Use when a project needs licensed sound and a subscription is acceptable. | proprietary |

### Roblox only (not for Lemuria) (13)
| Tool | Use it when | Licence |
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

## From 27 December
The larger first batch is covered by [character moves](2026-12-27-character-moves.md),
[lemuria movement](2026-12-27-lemuria-movement.md), [multiplayer](2026-12-27-multiplayer.md) and
[tool list](2026-12-27-tool-list.md). Search `catalog/tools.json` by tag for the rest.

## Not checked
- The game was read, not played or measured.
- Licences are as recorded in the catalog on the day each tool was added.
