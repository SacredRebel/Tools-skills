---
name: arcadian-days-game-functions
title: Every function in Arcadian Days and how to build it
description: A study of the cozy farm and exploration game Arcadian Days, listing each function, what it does, whether it is in the game or only announced, and how to build your own version.
status: documented
captured: 2026-12-28
---
# Every function in Arcadian Days and how to build it

## Summary
Arcadian Days is a first-person, slice-of-life exploration game by IMMERSIV GAMES, built in Unreal Engine 5 and set in Bucuria, an invented land inspired by Romania. You play Miela, a child, with her dog Tola. There is no combat, map, marker or quest log. This list comes from the reel, the store pages, the developer's update notes and player reviews. Nobody here has played it, so it is every function that is publicly described, not a guaranteed full list.

## When to use
- Planning a cozy farm or exploration game and choosing which functions to copy
- Briefing a coding agent on one system at a time
- Do not use it to copy this game's art, names, story or maps; take the mechanics and make your own content

## The working system
1. **Look around**: walk the world in first person and notice something.
2. **Get a hint**: a person, a thought or the scenery suggests what to do.
3. **Gather**: forage seeds, collect resources and pick up relics.
4. **Make**: plant, repair and build.
5. **See the change**: the homestead, animals and story respond.
6. **Go further**: what you built or solved opens a new place.

The loop is our reading of the sources.

## All functions
Status: **in** means described as playable; **announced** means the developer says it is coming.

### Moving and seeing
| Function | What it does | Status | How to build it |
|---|---|---|---|
| First-person movement | Walk and explore with keyboard or controller | in | Character controller; input actions that map both devices |
| Examine objects | Look at an item up close | in | Ray from camera; show the model and a description |
| No map or markers | You find your way by landmarks | in | Place a tall landmark in sight of every goal |
| Fast travel by cart | A cart moves you between places | in | Trigger that fades out and moves the player to a named point |
| Areas | World split into several maps | in | Load one area at a time; keep progress outside the area |
| Locked places | Balaur Fortress needs candles lit; a pasture is blocked by a boulder | in | Gate object that opens when its conditions are true |

### People, dog and story
| Function | What it does | Status | How to build it |
|---|---|---|---|
| Dialogue choices | Talk and pick a response | in | Script files with branches; a tool such as `inkle-ink` |
| Hints instead of a quest log | People, scenery and the child's thoughts guide you | in | Each quest holds several hints, shown by place and progress |
| Quests with more than one answer | Items can be found in several places | in | Quest checks for what you have, not where you got it |
| Family vocations | You steer relatives toward farming, animals, pottery and more | in (listed by developer) | A score per relative per vocation, raised by your actions |
| Story Map | Records Miela's thoughts and discoveries | in (listed by developer) | List of unlocked entries drawn as connected cards |
| Lore points | Spots that reveal world history | in | Interactable that adds one entry to the Story Map |
| Dog companion | Tola goes with you and you can play together | in | Follow behaviour with sit, run and fetch states |

### Farm and homestead
| Function | What it does | Status | How to build it |
|---|---|---|---|
| Garden | Plant seeds and grow vegetables | in | Soil slot with crop, planted day and growth stage |
| Forage | Find seeds and vegetables in the wild | in | Spawn points that refill after a set time |
| Mow and harvest | Cut grass and crops with a scythe | in (reel) | Grass cells that switch to cut and drop an item |
| Repair fences | Fix broken fences | in (reel) | Broken and fixed states; fixing uses materials |
| Gather resources | Collect wood and other materials | in | Pickups and nodes that add to inventory |
| Build | Make new structures, including bridges tied to a quest | in | Blueprint with a cost and an unlock condition |
| Orchard | Take apples from a neighbour's trees | in (reel) | Fruit pickups; optionally the neighbour reacts |
| Relics | Find Dacian relics for extra income | in (reel) | Hidden collectibles with a value |
| Homestead change | The home and land visibly improve | in | Swap or add models as milestones complete |

### Animals
| Function | What it does | Status | How to build it |
|---|---|---|---|
| Herd sheep | Move a flock and keep it happy | shown in reel; listed as coming | Flocking: stay together, keep apart, move away from the player |
| Pet animals | Pet the sheep | in | Interaction with animation and sound |
| Sheep quest and pasture | A small adventure around a locked pasture | in | Quest plus gate |
| Deer sanctuary | Find the deer's favourite snack, then build them a home | in | Item gate, then a building that spawns deer |
| Random encounters | Animals appear around the world | in | Weighted spawner per biome with a cooldown |
| More sanctuaries | Homes for other animals | announced | Reuse the deer sanctuary with new data |

### Menus and settings
| Function | What it does | Status | How to build it |
|---|---|---|---|
| Inventory | Grid of items, counts and descriptions, opened with Tab | in | Item table plus a stack count per item |
| Save statues | Save by touching a statue; one slot | in | Save point writes one file |
| Pause and options | Pause, change settings | in | Pause state; settings stored apart from the save |
| Graphics settings | Upscaling, ray tracing, shadows, motion blur | in | Quality presets first, single toggles later |
| Achievements | Nine listed on a stats site | in | Event listener that unlocks and records each once |
| Daily biome change | Places change with the day and your choices | in (listed by developer) | Day counter that swaps spawns, plants and light |

### Announced next update, "Little Shop of Bucuria"
| Function | What it does | How to build it |
|---|---|---|
| Plum brandy making | Make tzuica from plums | Recipe with a wait timer |
| Shop | An upgradable shop near home that earns money | Sell list, prices, shop level |
| House upgrades and decoration | Buy expansions and decorations | Placement slots; custom decorating depends on sales |
| Wheat field and windmill | Repair the mill and make bread | Repair quest, then a two-step recipe |
| Bigger garden | New vegetables | More crop rows in the data |
| Visitors | More people come to the shop | Depends on sales, the developer says |

## Build order
This order is our suggestion. Finish and playtest each stage before the next.

| Stage | Build | Done when |
|---|---|---|
| 1 | Movement, interact, inventory, save | You pick up an item, quit, reload and still have it |
| 2 | Garden, forage, day counter | A seed you found grows over two days |
| 3 | Dialogue, hints, quests | A quest can be solved two ways with no marker |
| 4 | Repair, build, gates | A built bridge opens a new area |
| 5 | Dog, sheep, petting, encounters | The flock can be walked into a pen |
| 6 | Story Map, homestead change, sanctuaries | Your actions are visible after reload |
| 7 | Crafting, shop, decoration | Money earned buys something you can see |

## Data to keep
| Record | Fields |
|---|---|
| Item | id, name, description, stack size, value |
| Crop | item, days to grow, stages |
| Recipe or blueprint | inputs, output, wait, unlock condition |
| Quest | id, conditions, hints, reward |
| Gate | id, conditions |
| Save | position, area, day, inventory, finished quests, world changes |

## What players complained about
| Problem | Design it out |
|---|---|
| Unclear whether a quest was done | Change the character's lines and show the result |
| Large world with little to do | Keep the first area small and full |
| Invisible walls and falling off the map | Block with scenery and reset anyone who falls |
| Grass and rocks snagging the player | No collision on small plants |
| One save slot | Keep a backup of the previous save |

## Tools
`inkle-ink`

## Claims
| Claim | Verdict | Why |
|---|---|---|
| Build your own farm in a Romanian countryside | partly | Homestead and building exist; how free the placement is was not found |
| Herd sheep and keep them happy | partly | Shown in the reel, but the December preview lists herding as coming |
| Find relics for extra income | unverifiable | The reel says so; the selling shop is only announced |
| The game is on Steam | sound | Store page lists a release of 23 October 2025 |

## Not seen
- The game was not played; no video beyond this 46-second reel was watched and its audio was not transcribed
- Controls, growth times, recipes, prices and quest text are not public in what was read
- One review page could not be fetched, and the developer forum and Discord were not read
- Build notes are our design, not the developer's code
- The reel caption asks viewers to like and share; we did not

## Agent instructions
1. Ask which engine the user's game uses before writing code.
2. Take one stage from the build order, not the whole list.
3. Keep items, crops, recipes and quests in data files.
4. Use original names, art and story.
5. Playtest each function against its Done when line.

## Check
- Every function you chose has a stage, a data record and a test
- A save and reload keeps inventory, crops and world changes
- A new player finishes the first quest without a marker

## Sources
- Reel: https://www.instagram.com/reel/DgmzV-vAqZm/ (frames read 2026-12-28)
- https://store.steampowered.com/app/3610170/Arcadian_Days/
- https://immersivgames.itch.io/arcadian-days
- https://steamcommunity.com/app/3610170
- https://steamcommunity.com/app/3610170/reviews/?browsefilter=toprated
- https://steamdb.info/patchnotes/27298930/
- https://steamdb.info/patchnotes/26673528/
- https://store.steampowered.com/news/posts/?feed=steam_community_announcements&enddate=1778277026
- https://steamstatistics.com/games/arcadian-days
