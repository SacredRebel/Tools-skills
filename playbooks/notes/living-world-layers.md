---
name: living-world-layers
title: The layers that make a world feel alive
description: What a browser game needs beyond characters that notice you, which layers Lemuria already has, and open projects for each.
status: documented
captured: 2026-12-30
---
# The layers that make a world feel alive

## Summary
A world feels alive when several simple layers answer each other. Lemuria already has animals that react, a soundscape, weather, daily routines and a quest story. The thinnest layer is people: villagers follow the clock and speak written lines, but do not yet remember you, pass on news or choose for themselves.

## When to use
- Planning what to build next for villagers, quests or world events.
- Before adding a library for something the game may already have.

## The working system
1. **Check what exists**: read the game's own code before choosing a tool.
2. **Notice**: villagers see and hear the player and react in stages.
3. **Remember**: each keeps a few facts about what the player did and how it felt.
4. **Talk**: nearby villagers exchange short written lines and pass news on.
5. **Choose**: needs and weather bend the daily routine.
6. **Respond**: lines and small quests open because of what happened.
7. **Persist**: save only what matters; decide what is private to a player and what a group shares.
8. **Test**: try each layer on two characters and check a phone before adding more.

### Lemuria at commit cbe6fa8 (26 December 2026)
| Layer | In the game | Gap |
|---|---|---|
| Animals | 15 kinds that flee, flock, perch; a coyote chases | none found |
| Sound and weather | synthesised soundscape with placed sources; climate | none found |
| Daily routine | five villager trades follow the hour | no needs or choices |
| Speech | written lines when the player asks | villagers seen speaking only to the player |
| Memory | the story tracks who you met and some choices | villagers from the routine system keep none |
| Quests | a twelve-quest story and destination lines | few signs of quests caused by world events |
| Economy | none seen | decide whether one is wanted at all |

The gaps come from a partial reading and searches of the code, not from playing the game.

## Tools
- `westonvincze-utility-ai`: score options and choose.
- `videlais-simple-qbn`: open short scenes from game state.
- `y-lohse-inkjs`: written branching dialogue.
- `eurusik-alife-sdk`: off-screen life, factions and saving.
- `ensemble-engine-ensemble`: social rules; old, with an advertising clause in its licence.
- `lochheadr92-living-world`, `skorotkiewicz-npc-talkstate`: reading only, no licence found.
- `electlive-questless`, `larsiusprime-bazaarbot`, `zntznt-simulations`: economy and caused quests.
- `james-owen-ryan-talktown`, `shijbey-neighborly`: town histories.
- `maxliebscher-animajs`, `majidmanzarpour-threejs-procedural-animals`, `dannygelman1-wings`: richer animals, if wanted.
- `nicross-syngen`, `webgamedevkit-audio-engine`: sound references.

## Claims
| Claim | Verdict | Why |
|---|---|---|
| More tools make a livelier world | misleading | The game already covers several layers; joining them matters more. |
| These projects work in this game | unverifiable | Their READMEs and licences were read; none was installed or run. |

## Not seen
- The game was not run; gaps come from reading code.
- The new projects were not installed, run or measured.
- Search results are not exhaustive.

## Agent instructions
1. Read the game's current code and rules first.
2. Start with [the noticing module](../demos/npc-senses/README.md) on two villagers.
3. Extend the routine, story and sound systems that exist; do not add parallel ones.
4. Ask the owner before adding a library, a paid service or a shared economy.
5. Do not copy code from a project with no licence.

## Check
A villager greets a returning player differently, another has heard of it, both still keep their daily routine, and a 390 px phone screen holds its frame rate.

## Sources
- https://github.com/SacredRebel/lemuria-worlds (code read at cbe6fa8 on 2026-12-30)
- The project pages listed in the catalog under the ids above (README and licence information read 2026-12-30)
