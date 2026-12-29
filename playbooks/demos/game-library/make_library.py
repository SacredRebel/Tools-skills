"""Builds game-library.json and the playbook playbooks/notes/multiplayer-worlds-library.md from one set of data."""
import json, pathlib
HERE = pathlib.Path(__file__).parent
NOTE = HERE.parents[1] / "notes" / "multiplayer-worlds-library.md"

def rows(text): return [tuple(c.strip() for c in l.split("|")) for l in text.strip().splitlines()]

# movement | how it plays | what it needs | worlds | size
MOVES = rows("""
Walk, run, sprint | Base travel | Controller and blend tree | All | S
Jump and double jump | Reach ledges | Grounded test, air counter | All | S
Crouch and crawl | Slip under and hide | Smaller capsule, ceiling test | Ruins, caves | S
Vault | Hop a fence without stopping | Ray at waist and head height | Ranch, city | M
Mantle and ledge hang | Pull up onto a ledge | Ledge detection, two clips | Mountains | M
Climb walls and ladders | Go up marked surfaces | Climb state, stamina | Cliffs, giant trees | M
Swim | Move on the surface | Water volume, buoyancy | Lakes, sea | M
Dive | Go under, hold breath | Depth and air meter | Sunken city | M
Glide | Slow fall with a wing | Lift and drag values | Sky islands | M
Grapple and swing | Pull to a point | Rope joint, aim marker | Canopy, ruins | L
Zipline | Ride a cable | Path follow | Valleys | S
Slide and surf | Speed down slopes | Slope force, friction | Dunes, snow | M
Skate or board | Trick movement | Rail snap, momentum | Sky city | L
Ride a horse | Faster travel on a mount | Mount and dismount, rider pose | Ranch | M
Ride a flying creature | Three-axis flight | Flight controller, landing test | Fantasy | L
Ride a swimming creature | Fast underwater travel | Water flight variant | Ocean | M
Drive a cart or wagon | Carry people and cargo | Vehicle joints, seats | Ranch, frontier | M
Row a boat | Two oars, two people | Force per oar | Rivers | M
Sail | Wind matters | Lift and drag on sail | Ocean | L
Airship | Crew flies one ship | Stations on a moving deck | Sky | L
Portal and fast travel | Change world | Save, load, spawn point | Hub | S
Low gravity | Long floating jumps | Gravity per volume | Moon, dream | S
Walk on walls and ceilings | Gravity follows the surface | Custom gravity | Dream, space | L
Shapeshift | Become an animal with its movement | Swap controller and model | Spirit world | L
Follow and hold hands | Guide a friend | Attach follower to leader | Social | S
""")

# area | actions
ACTIONS = rows("""
Ranch and farm | till, sow, water, fertilise, weed, harvest, replant, graft a tree, pick fruit, mow hay, stack bales, build fence, repair fence, open and close gates, feed, water animals, brush, milk, shear, collect eggs, muck out, herd, lasso, train a dog, breed, hatch, name an animal, treat a sick animal, shoe a horse, keep bees
Gather and craft | forage, chop, mine, dig, fish, trap crabs, cook, bake, brew, preserve, spin, weave, dye, carve, throw pottery, forge, tan, tinker, enchant, repair
Build | place, rotate, snap, paint, terraform, raise a frame, lay a road, build a bridge, plumb water, power a mill, furnish, blueprint, demolish with undo
Explore | examine, read, sketch, photograph, track footprints, listen, dowse, excavate, decipher, map by hand, plant a flag, light a beacon, open a shortcut
Social | wave, bow, dance, sit, play an instrument, sing in harmony, give a gift, trade, share food, point and ping, thumbs up, hug, invite, follow, leave a note, vote, take a group photo
Fantasy | cast, combine elements, tame a creature, summon light, grow vines, freeze water, move stones, see hidden things, speak with animals, dream walk, restore a ruin, purify a spring
Danger, if you want combat | guard, dodge, block, aim, throw, revive a friend, carry a friend, draw a monster away, set a trap, calm instead of defeat
""")

# mission | players | roles | what happens | why it needs two or more
MISSIONS = rows("""
The stampede | 2-4 | rider, gate keeper | Turn a running herd into the right pen | Separate places, one clock
Barn raising | 2-8 | lifters, pegger | Lift a frame together, then peg it | Same object
Night foaling | 2 | holder, fetcher | Keep a mare calm while the other brings supplies | Complementary jobs
Bucket line | 3-8 | line members | Pass water to a fire | Chain of hands
Flood gates | 2-4 | wheel turners | Open gates in order as the river rises | Timing
Lost lamb | 2-4 | trackers, caller | Read tracks and call in fog | Different information
Harvest before the storm | 1-8 | cutters, haulers | Fill the barn before rain | Shared goal
The long wagon | 3 | driver, brakeman, scout | Take cargo down a pass | Roles on one vehicle
Two keys | 2 | one each side | Turn locks far apart at once | Synchrony
Blind bridge | 2 | walker, seer | One sees the safe stones and talks the other across | Asymmetric view
Split map | 2 | two half-maps | Combine clues to find a door | Split information
Shadow and lantern | 2 | carrier, walker | Light makes paths solid | One enables the other
Weight and water | 2-4 | weights | Stand on plates to move water levels | Bodies as tools
Echo song | 2-4 | singers | Each holds one note to wake a gate | Harmony
Giant's breakfast | 3-6 | cooks | Cook an oversized recipe with timed steps | Parallel stations
Airship crew | 2-6 | helm, engine, lookout | Cross a storm | Stations
Deep dive | 2 | diver, pump keeper | Keep air flowing while the diver searches | Dependency
The sleeping giant | 2-4 | climbers, soother | Climb it while another keeps it asleep | Attention split
Creature rescue | 2-4 | freer, decoy | Distract a guardian and untie a net | Decoy
Root and branch | 2 | grower, climber | One grows vines the other climbs | Ability synergy
Frost crossing | 2 | freezer, runner | Freeze water just ahead of the runner | Ability synergy
Relay courier | 2-8 | runners | Pass a fragile item between mounts | Handoff
Escort the seed | 2-4 | bearer, clearers | Bearer cannot jump or fight | Protect one role
Festival build | 2-20 | anyone | Fill a town board of small jobs | Community total
Seasonal restoration | server | anyone | Everyone's deliveries rebuild a landmark | World state
Ghost trial | 1-2 | you and a recording | Act with your own earlier run | Works alone or paired
The translator | 2 | speaker, reader | One hears a creature, one reads the runes | Split senses
Star alignment | 3-4 | ring turners | Turn linked rings so a symbol forms | Linked puzzle
Night watch | 2-4 | watchers | Keep lamps lit around a camp | Area coverage
Great migration | 4-12 | riders, markers | Guide a herd across worlds | Scale
""")

# quest shape | plot | proof it is done
QUESTS = rows("""
Fetch with a twist | The item can be found several ways | Item in hand
Deliver | Carry something that changes on the way | Receiver reacts
Mend | Something broken changes the area until fixed | Fixed state persists
Grow | Come back after days | Crop or creature matured
Befriend | Learn what someone likes | Trust level reached
Track | Follow signs to a source | Arrive by clues
Witness | Be somewhere at a certain time | Event seen
Recreate | Rebuild from a picture or song | Match within tolerance
Choose | Two neighbours want opposite things | Choice saved and shown later
Collect stories | Hear accounts that disagree | Journal entries unlocked
Open the way | Solve a gate to a new area | Gate stays open
Teach | Show a character or new player how | Learner performs it
Mystery | Gather clues and name a cause | Right answer with evidence
Rescue | Bring someone home | Person is back in town
Challenge | Race, contest or trial | Score beaten
Stewardship | Keep a place healthy over weeks | Meter stays high
Chain | Each result starts the next | Last link done
Daily board | Small jobs that rotate | Board ticked
""")

# world | signature movement | signature action | signature co-op
WORLDS = rows("""
Ranch | Horse | Herd | The stampede
Forest of giants | Climb and zipline | Forage | The sleeping giant
Ocean and reef | Sail and dive | Fish | Deep dive
Sky islands | Glide and flying mount | Map | Airship crew
Desert ruins | Slide | Excavate | Split map
Snow peaks | Surf and mantle | Track | Frost crossing
Caves | Crawl and grapple | Mine | Shadow and lantern
Spirit dream | Low gravity | Restore | Echo song
Market town | Cart | Trade | Festival build
Underwater city | Swimming creature | Decipher | The translator
Floating gardens | Vine climb | Grow | Root and branch
Star observatory | Walk on walls | Align | Star alignment
""")

STORIES = rows("""
Hub and spokes | One home, each world a chapter
Braided | Three character lines that meet at festivals
Seasonal | A new event each season changes the world
Player-built | The town's history records what groups did
Mystery arc | Each world holds one piece of a truth
Family | Choices shape what relatives become
Rival and ally | A character whose path answers yours
Returning traveller | Places remember your last visit
""")

data = {"movement": MOVES, "actions": {a: [x.strip() for x in b.split(",")] for a, b in ACTIONS}, "coop_missions": MISSIONS,
        "quest_shapes": QUESTS, "worlds": WORLDS, "story_structures": STORIES}
(HERE / "game-library.json").write_text(json.dumps(data, indent=1) + "\n", encoding="utf-8")
n_actions = sum(len(v) for v in data["actions"].values())

def table(head, body):
    return "\n".join(["| " + " | ".join(head) + " |", "|" + "---|" * len(head)] + ["| " + " | ".join(r) + " |" for r in body])

TOOLS = ("levy-street-world-of-claudecraft iercann-notblox voxelize-voxelize ill-inc-biomes-game mozilla-browserquest kaetram-kaetram-open "
         "veloren-veloren colyseus pmndrs-ecctrl norio-ecctrl-vrm bob6664569-open-water qusaialbonni-three-sails leeboardtools-bythelee "
         "pawas-shrivastava-paraglider-sim inkle-ink statelyai-xstate steffendx-gonorth boardgameio-boardgame-io mugen87-yuka "
         "donmccurdy-three-pathfinding pixiv-three-vrm quaternius-asset-packs kenney-assets kaykit-game-assets-kaykit-character-pack-adventures-1-0 opengameart")
MD = f"""---
name: multiplayer-worlds-library
title: Multiplayer worlds library of moves, actions, co-op missions and open code
description: {len(MOVES)} movement types, {n_actions} actions, {len(MISSIONS)} co-op missions, {len(QUESTS)} quest shapes and {len(WORLDS)} worlds for a multiplayer browser game, with open code and free assets to learn from.
status: documented
captured: 2026-12-28
---
# Multiplayer worlds library

## Summary
A menu to design from, for a browser game with ranches, fantasy worlds, several storylines and co-op play. It holds {len(MOVES)} movement types, {n_actions} actions, {len(MISSIONS)} co-op missions, {len(QUESTS)} quest shapes, {len(WORLDS)} worlds and {len(STORIES)} story structures, then open code and free assets. The lists are our design ideas, informed by published co-op design patterns; they are not copied from a game. The same data is in `playbooks/demos/game-library/game-library.json` for an agent to load.

## When to use
- Choosing what to add next to a world
- Giving an agent one mission or move to build
- Do not build the whole list; pick a few and finish them

## The working system
1. **Pick a world**: choose one and its signature move, action and co-op mission.
2. **Write the rule**: what players do, what the server checks, how it ends.
3. **Build for one**: make it work alone with placeholders.
4. **Add the second player**: the server owns the shared state.
5. **Test the bad cases**: someone leaves, lags or joins late.
6. **Dress it**: add models, sound and story.

## Where your game stands
From reading `SacredRebel/lemuria-worlds` at commit `cbe6fa8`, not from playing it.

| Area | Seen in the repo |
|---|---|
| Engine | Three.js with React Three Fiber and Rapier physics |
| Movement | Walk, run, jump, crouch and horse riding; other flight and travel code exists |
| Worlds | Living Earth, Infinite Dream, Skysea, Sanctuary, Black Mountain and more |
| Quests | Quest and talk files; Infinite Dream documents 29 missions |
| Co-op | Message rules in `coop.ts`; some work only between two tabs |
| Online rooms and voice | Built, but `community/live-acceptance.json` says not accepted, and the design note says closed |

The fastest multiplayer win is likely finishing that acceptance list (two real accounts, outsider denied, blocking, rate limits, reconnect, voice relay) before writing a second networking stack.

## Movement
Size: S is days, M about a week or two, L longer. These are rough guesses.

{table(["Move","How it plays","What it needs","Worlds","Size"], MOVES)}

## Actions
{table(["Area","Actions"], ACTIONS)}

## Co-op missions
{table(["Mission","Players","Roles","What happens","Why it needs others"], MISSIONS)}

## Quest shapes
{table(["Shape","Plot","Done when"], QUESTS)}

## Worlds
{table(["World","Movement","Action","Co-op mission"], WORLDS)}

## Story structures
{table(["Structure","Idea"], STORIES)}

## Rules that make co-op feel good
| Rule | Why |
|---|---|
| Give players different jobs or information | Complementary roles and shared goals are recurring patterns in co-op research |
| Let both touch the same thing | Lifting or steering together forces talk |
| Offer a ping and emotes | Players without voice can still work together |
| Reward everyone who helped | Stops racing for the last hit or item |
| Let a mission start solo or with a helper | An empty server is still playable |
| Survive a disconnect | Hold the role, or let another take it |

## Open code to learn from
| Project | Learn | Licence |
|---|---|---|
| [World of ClaudeCraft](https://github.com/levy-street/world-of-claudecraft) | Parties, dungeons, quests; rules that run without graphics | MIT code; check art separately |
| [Notblox](https://github.com/iErcann/Notblox) | Server-owned physics with Three.js and Rapier | MIT |
| [voxelize](https://github.com/voxelize/voxelize) | Shared voxel worlds | MIT |
| [Biomes](https://github.com/ill-inc/biomes-game) | A large web sandbox | MIT |
| [boardgame.io](https://github.com/boardgameio/boardgame.io) | Turn rules and lobbies for table games | MIT |
| [BrowserQuest](https://github.com/mozilla/BrowserQuest) | A small classic web MMO, old code | MPL code; see its licence |
| [Kaetram](https://github.com/Kaetram/Kaetram-Open) | 2D MMO systems | MPL-2.0 |
| [Veloren](https://github.com/veloren/veloren) | Gliding, climbing, boats, groups | GPL-3.0: copying code binds your game to GPL |
| [ecctrl](https://github.com/pmndrs/ecctrl) and [ecctrl-vrm](https://github.com/norio/ecctrl-vrm) | Character and vehicle control; climbing demo, foot placement | MIT |
| [open-water](https://github.com/bob6664569/open-water) | Boat physics and ocean | MIT |
| [three-sails](https://github.com/QusaiAlbonni/three-sails), [By The Lee](https://github.com/leeboardtools/bythelee) | Sailing forces | MIT, Apache-2.0 |
| [paraglider_sim](https://github.com/pawas-shrivastava/paraglider_sim) | Glide, thermals, landing | No licence file: read only |
| [Colyseus](https://colyseus.io/) | Rooms and server-owned state, if you outgrow your current server | MIT |

## Stories and quests in data
Use `inkle-ink` for branching talk, `statelyai-xstate` for quest states, and `steffendx-gonorth` as an example of a writers' planning tool.

## Free assets
| Source | Use | Check |
|---|---|---|
| [Quaternius](https://quaternius.com/) | Animated animals, monsters, characters | Older packs are CC0; a listing reports a new Quaternius licence for future releases, so read each pack's page |
| [KayKit](https://kaylousberg.com/) | Rigged fantasy characters | CC0 free tier |
| [Kenney](https://kenney.nl/) | Props, UI, sound | CC0 |
| [OpenGameArt](https://opengameart.org/) | Music and effects | Licence differs per item |
| Freesound, Sonniss | Single sounds, large packs | Filter Freesound to CC0; Sonniss bars AI training |

## Build order
| Stage | Build | Done when |
|---|---|---|
| 1 | Open the existing live rooms for two real accounts | The acceptance list passes |
| 2 | Ping, emotes, shared inventory | Two players hand an item over |
| 3 | One co-op mission, Barn raising | It finishes, and survives a disconnect |
| 4 | Party, roles, rewards | Both get credit |
| 5 | One new move, one new world | It works online |
| 6 | Server-wide restoration event | Progress persists for everyone |

## Tools
{", ".join("`"+t+"`" for t in TOOLS.split())}

## Claims
| Claim | Verdict | Why |
|---|---|---|
| Listed open projects can be copied | partly | Depends on each licence; GPL and missing licences restrict it |
| Complementary roles and shared goals help co-op | sound | Recurring findings in co-op design papers |
| The movement sizes are accurate | unverifiable | Rough guesses, not estimates from your code |

## Not seen
- Your game was not run, and only parts of the repo were read
- The listed projects were not installed or played; only README and licence files were checked
- Reddit searches returned little of use, and video sites were not searched
- Some listed assets have not been downloaded or checked for rig compatibility

## Agent instructions
1. Read the repo's `AGENTS.md` and `docs/STATUS.md` first and follow its ownership rules.
2. Take one mission or move, write its rule and a test, then build.
3. Keep the server in charge of shared state.
4. Copy code only when the licence allows it, and keep the notice.
5. Do not open online rooms or voice without the owner's approval.

## Check
- Two browsers with two accounts complete the mission
- A player who leaves and returns keeps their progress
- An outsider cannot join or change the world
- Every borrowed file has its licence recorded

## Sources
- https://github.com/SacredRebel/lemuria-worlds
- https://github.com/levy-street/world-of-claudecraft
- https://www.researchgate.net/publication/221516170_Understanding_and_evaluating_cooperative_games
- https://formula-d.com/collaboration-and-co-operation-in-games/
- https://quaternius.com/packs/ultimateanimatedanimals.html
- https://tmhsdigital.github.io/Free-Game-Dev-Assets/entry/quaternius-ultimate-animated-character-pack/
- https://app.cinevva.com/guides/free-sound-effects-music
"""
NOTE.write_text(MD, encoding="utf-8")
print(len(MOVES), n_actions, len(MISSIONS), len(QUESTS), len(WORLDS), len(STORIES))
