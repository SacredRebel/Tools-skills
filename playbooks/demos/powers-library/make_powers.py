"""Builds powers-library.json and playbooks/notes/elemental-and-spirit-powers.md from one set of data."""
import json, pathlib
HERE = pathlib.Path(__file__).parent
NOTE = HERE.parents[1] / "notes" / "elemental-and-spirit-powers.md"
def rows(t): return [tuple(c.strip() for c in l.split("|")) for l in t.strip().splitlines()]
def table(head, body):
    return "\n".join(["| "+" | ".join(head)+" |", "|"+"---|"*len(head)]+["| "+" | ".join(r)+" |" for r in body])

# element | strike | guard | travel | world use | co-op
ELEMENTS = rows("""
Fire | Ember bolt, flame fan | Heat ring | Jet burst | Light forges and lamps | Feed an air user's wind to make a firestorm
Water | Water whip, tide push | Bubble shell | Surf a wave | Water crops, put out fires | Freeze or boil a partner's water
Earth | Stone throw, tremor | Raise a wall | Ride a rolling slab | Build paths, dig | Raise a ramp for a partner
Air | Gust, pressure pop | Deflecting whirl | Air ball ride, long leap | Turn windmills, scatter seed | Lift a partner to a ledge
Lightning | Chain spark | Static field | Blink dash | Power old machines | Shock water a partner poured
Ice | Shard volley | Ice dome | Slide on a frost trail | Bridge a river | Freeze what water users shape
Plant | Vine lash | Thorn hedge | Vine swing | Grow food, make ladders | Water users speed the growth
Light | Glare flash | Ward circle | Ride a beam | Reveal hidden things | Lantern path for a walker
""")
# power | what the player does | rule that keeps it fair
ENERGY = rows("""
Water walk | Stand and run on water | Drains energy, sink at zero
Wall run | Run up or along walls | Timed, marked surfaces first
Great leap | Jump between branches and roofs | Short cooldown
Flash step | Very short dash | Cannot pass solid walls
Stand-in | Swap places with a log when hit | One charge, long recharge
Echo doubles | Make decoys that copy you | Decoys deal no damage
Palm sphere | Charge a spinning ball, then carry it in | Slow while charging
Storm hand | Charge a crackling strike | Only hits in a straight dash
Sealed scroll | Store an item or spell for later | Limited slots
Summoned companion | Call a creature to help | One at a time
Sensing | See energy trails through walls | Shows direction, not exact place
Inner gates | Temporary boost | Leaves the player tired afterwards
""")
# power | what happens | how players earn it
SPIRIT = rows("""
Levitation | Float and drift a little above ground | Stillness trial
Flight | Full three-axis flight | Long quest chain
Telekinesis | Lift, hold, pull and throw objects | Practise on stones, then heavier things
Shared lifting | Two or more minds move one huge object | Co-op trial
Telepathy | Send thoughts to another player without voice | Friendship quest
Mind circle | A party shares thoughts and pings | Party quest
Waypoint teleport | Jump to a shrine you have visited | Find and wake the shrine
Partner teleport | Pull a friend to you | Friend must accept
Short blink | Hop a few metres in view | Skill tree
Gate making | Open a doorway others can use | Two casters hold it
Spirit walk | Leave the body to scout | Body stays and needs a guard
Spirit sight | See spirits and hidden writing | Story reward
Dream sharing | Visit a friend's dream space | Invitation
Time echo | Replay your last few seconds as a helper | Late game puzzle
Healing flow | Restore a friend or a place | Care quests
Shapeshift | Take an animal form and its movement | Befriend the animal
""")
# combo | parts | result
COMBOS = rows("""
Steam | Fire + Water | Cloud that hides the party
Mud | Water + Earth | Slows whatever walks in
Lava | Fire + Earth | Temporary barrier
Firestorm | Fire + Air | Wide moving flame
Storm | Water + Lightning | Chains through wet targets
Sandstorm | Earth + Air | Cover and blindness
Glass bridge | Fire + Earth | Sand fused into a path
Snowfall | Water + Air | Soft landing zone
Living wall | Plant + Earth | Wall that regrows
Prism | Light + Ice | Beam splits to hit switches
""")
# stage | unlocks | quest
PATH = rows("""
1. Breathe | Energy bar and meditation | Sit and match a breathing rhythm
2. First element | One strike and one world use | Help a village with that element
3. Move | Leap, water walk or surf | Cross a river course
4. Guard | A shield | Protect a farm in a storm
5. Partner | First combo | A mission that needs two elements
6. Mind | Telekinesis, then telepathy | Lift together, then speak without words
7. Cross | Waypoint teleport | Wake three shrines
8. Spirit | Spirit walk and flight | The long story chain
""")
ex = {"id":"telekinesis.lift","school":"mind","unlock":{"quest":"stone-circle"},"cost":{"energy":20,"per_second":4},
      "cast":{"input":["hold","aim"],"windup_s":0.3,"range_m":12},"target":"loose-object","server_checks":["unlocked","energy","range","object_free"],
      "cooldown_s":2,"interrupt_on":["hit","release","disconnect"],"animation":"cast_hold","effect":"glow_tether"}
data={"elements":ELEMENTS,"energy_arts":ENERGY,"spirit_powers":SPIRIT,"combos":COMBOS,"unlock_path":PATH,"ability_example":ex}
(HERE/"powers-library.json").write_text(json.dumps(data,indent=1)+"\n",encoding="utf-8")
TOOLS="achrefelouafi-avatarcastingabilitiesthreejs achrefelouafi-linearabiltycastingthreejs achrefelouafi-handcastabilitythreejs achrefelouafi-abilitycastingthreejs achrefelouafi-waterthreejs majidmanzarpour-threejs-vfx humpalumps-ultra-elements waitlens-elemental-arena alchemist0823-three-quarks parshvcrafts-naruto bunkerapps-jutsu-hero abrahamkong-chidori google-ai-edge-mediapipe tranek-gasdocumentation vfxmake-vfx-threejs kenney-assets".split()
n_moves=len(ELEMENTS)*5
MD=f"""---
name: elemental-and-spirit-powers
title: Elemental bending, energy arts and spirit powers for a multiplayer browser game
description: {len(ELEMENTS)} elements, {len(ENERGY)} energy arts, {len(SPIRIT)} spirit and mind powers and {len(COMBOS)} team combos, with open Three.js effect code and the server rules they need.
status: documented
captured: 2026-12-28
---
# Elemental and spirit powers

## Summary
A power system for a multiplayer game: {len(ELEMENTS)} elements with a strike, guard, travel, world use and co-op move each ({n_moves} in all), {len(ENERGY)} ninja-style energy arts, {len(SPIRIT)} spirit and mind powers, {len(COMBOS)} combos and an unlock path. The powers are our own design. Shows such as Avatar and Naruto inspire the feel; use your own names, characters, symbols and art.

## When to use
- Adding a power to a world
- Briefing an agent to build one ability end to end

## The working system
1. **Define it as data**: cost, cast, target, checks, cooldown and effect.
2. **Cast on screen**: show the wind-up at once on the caster's machine.
3. **Ask the server**: it checks unlock, energy, range and cooldown.
4. **Show everyone**: send one event; each browser draws its own effect.
5. **Apply the result**: only the server moves objects, players or health.
6. **Teach it by quest**: the unlock is saved on the account.

## Elements
{table(["Element","Strike","Guard","Travel","World use","Co-op"],ELEMENTS)}

## Team combos
{table(["Combo","Parts","Result"],COMBOS)}

## Energy arts
One shared energy bar. Give it your own name. Meditation and breathing refill it.

{table(["Art","What you do","Fairness rule"],ENERGY)}

## Spirit and mind powers
{table(["Power","What happens","How it is earned"],SPIRIT)}

## Unlock path
{table(["Stage","Unlocks","Quest"],PATH)}

## Casting by hand signs
Keys or touch gestures in a set order work everywhere. A webcam can also read hand shapes with MediaPipe; keep it optional, keep video on the device, and offer the key version to everyone.

## Telepathy, telekinesis and teleport in multiplayer
| Power | Build it as | Rule |
|---|---|---|
| Telepathy | A new look for private and party messages, with a thought bubble and soft sound | Reuse existing blocking, reporting and rate limits; the receiver can switch it off |
| Telekinesis | Server gives one player a hold on an object, others see a tether | One holder unless the object asks for several |
| Teleport | The server moves the player after checking the unlock and destination | A speed or distance check must treat this as a granted jump, or it will be rejected |

Moving objects with the mind is telekinesis; talking mind to mind is telepathy.

## One ability as data
```json
{json.dumps(ex,indent=2)}
```

## Where your game stands
`SacredRebel/lemuria-worlds` at `cbe6fa8` has quest activities that include breath and tones, private messages with blocking, and server checks on speed and distance (`docs/design/live.md`). Those fit meditation, telepathy and teleport. The same note says online rooms are closed until accepted.

## Open effect code
| Project | What it gives | Licence |
|---|---|---|
| [AvatarCastingAbilities](https://github.com/achrefelouafi/AvatarCastingAbilitiesThreeJS) | Draw a path and cast fire, water, earth or air; ride along it | MIT |
| [threejs-vfx](https://github.com/majidmanzarpour/threejs-vfx) | Its readme lists one hundred abilities in fifteen schools | MIT |
| [ultra-elements](https://github.com/Humpalumps/ultra-elements) | Its readme lists 39 spells, with timings on a phone | MIT |
| [HandCast](https://github.com/achrefelouafi/HandCastAbilityThreeJS), [AbilityCasting](https://github.com/achrefelouafi/AbilityCastingThreeJS), [LinearCasting](https://github.com/achrefelouafi/LinearAbiltyCastingThreeJS) | Aiming styles and large spells | MIT |
| [elemental-arena](https://github.com/waitlens/elemental-arena) | A wave game built on the sandbox | MIT |
| [WaterThreeJS](https://github.com/achrefelouafi/WaterThreeJS) | Ocean, grabbing and throwing floating objects | MIT |
| [three.quarks](https://github.com/Alchemist0823/three.quarks) | Particle engine | MIT |
| [Naruto hand signs](https://github.com/ParshvCrafts/Naruto) | Browser hand-seal recognition | MIT code; the franchise names are not yours to use |
| [Jutsu-Hero](https://github.com/bunkerapps/Jutsu-Hero) | Hand-seal rhythm game | PolyForm Noncommercial: not for a paid game |
| [chidori](https://github.com/AbrahamKong/chidori) | Seal sequence effects | No licence: read only |
| [vfx-threejs](https://github.com/vfxmake/vfx-threejs) | Plays converted particle effects | PolyForm Shield: read its terms |
| [GAS documentation](https://github.com/tranek/GASDocumentation) | How a large ability system is organised (Unreal) | MIT |

## Animations and textures
| Source | Use | Check |
|---|---|---|
| [KayKit Character Animations](https://kaylousberg.com/) | A listing describes ranged and magic casting clips | CC0 per that listing; confirm on the pack page |
| [Quaternius](https://quaternius.com/) | Humanoid animation library and fantasy characters | Read each pack's licence |
| [Kenney Particle Pack](https://kenney.nl/assets/particle-pack) | 80 effect textures | CC0 |

## Build order
| Stage | Build | Done when |
|---|---|---|
| 1 | One energy bar and one ability data file | A test casts and refuses correctly |
| 2 | Telekinesis on a stone | Two players see the same stone move |
| 3 | Telepathy | A blocked player cannot reach you |
| 4 | Water and fire, plus Steam | The combo needs both players |
| 5 | Waypoint teleport | The server accepts it and rejects a fake one |
| 6 | More elements and flight | It holds frame rate on a phone |

## Tools
{", ".join("`"+t+"`" for t in TOOLS)}

## Claims
| Claim | Verdict | Why |
|---|---|---|
| These effects can be dropped into your game | partly | Same Three.js base, but versions, renderer and performance need testing |
| Ability counts in the effect projects | unverifiable | Taken from their readmes; not run |
| Server authority prevents cheating | partly | Only for what the server actually checks |

## Not seen
- No project or game was installed, run or played
- Your game's networking code was not read for this note, only its design note and earlier files
- Video sites and Reddit were not searched

## Agent instructions
1. Follow the game repo's `AGENTS.md`.
2. Build one ability as data plus a test before any effect.
3. Keep energy, cooldowns, positions and unlocks on the server.
4. Add a reduce-flashing setting for bright effects.
5. Keep licence notices and use original names and art.
6. Do not open online rooms or voice without the owner's approval.

## Check
- A locked ability is refused by the server
- Two browsers see the same result
- Blocked players receive no telepathy
- Effects stay smooth on a phone

## Sources
- https://github.com/achrefelouafi/AvatarCastingAbilitiesThreeJS
- https://github.com/majidmanzarpour/threejs-vfx
- https://github.com/Humpalumps/ultra-elements
- https://github.com/ParshvCrafts/Naruto
- https://assetsifter.com/free-assets/
- https://kenney.nl/assets/particle-pack
"""
NOTE.write_text(MD,encoding="utf-8")
print(n_moves,len(ENERGY),len(SPIRIT),len(COMBOS))
