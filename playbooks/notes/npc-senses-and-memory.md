---
name: npc-senses-and-memory
title: Characters that notice and remember
description: What the APS perception plugin does, how to build the same ideas in a browser game, and the open tools for behaviour, memory and gossip.
status: documented
captured: 2026-12-30
---
# Characters that notice and remember

## Summary
AuraGames shows one Unreal character with a paid plugin, APS, off and then on. Off, he ignores a player in his face; on, he reacts. The public documentation describes confidence instead of seen or not seen, eight senses, memory, emotions, squads, witnesses and weather. None of it runs in a browser, but the ideas do, and a small tested version is in this repository.

## When to use
- Villagers, guards, animals or companions should react to what players do.
- Reputation should travel: help one person and others hear of it.
- Stealth, sneaking quests or disguises.

## The working system
1. **Sense**: each sense gives 0 to 1 for each target (view cone and walls, noise and distance).
2. **Believe**: confidence rises while sensed and fades after; thresholds give unaware, suspicious, seen, lost.
3. **React in stages**: turn the head, then approach, then speak or chase.
4. **Lose properly**: keep the last place and guess where they went.
5. **Remember**: store what happened and how it felt.
6. **Spread**: friends pass news on, weaker each time; a description fails if the person changes clothes.
7. **Decide**: choose behaviour with simple rules first, a behaviour tree when it grows.
8. **Budget**: think often near players, rarely far away, never very far, and only on the server in multiplayer.

### The plugin's features and our version
| Feature | APS | Module here |
|---|---|---|
| Sight and hearing | yes | yes |
| Smell, touch, vibration, echo, pain, damage | yes | no; add as more signals |
| Confidence and stages | seven states | four states |
| Lost target guess | yes, with reasons | guess without reasons |
| Memory and witnesses | yes | yes, simplified |
| Disguise | yes | yes, by described appearance |
| Emotions | five | one feeling score |
| Squads, roles, evidence and search | yes | no |
| Weather and light | yes | light only |
| Detail levels | yes | thinking interval by distance |

### For a village game
| Moment | What the villager does |
|---|---|
| You walk up | Looks over, then greets |
| You come back | Greets as someone known |
| You helped a neighbour | Is warmer after hearing of it |
| You make noise behind them | Turns round |

## Tools
- `auragame-aps`: the plugin in the reel; Unreal only and paid.
- `mugen87-yuka`: JavaScript game AI with vision, short-term memory and steering.
- `nikkorn-mistreevous`, `codetypess-behavior3-ts`, `esengine-behaviourtree-ai`: behaviour trees.
- `jbcom-yuka-kit`: patterns on top of Yuka.
- `yashgurav002-hearsay`: memory and gossip demo.
- `a16z-infra-ai-town`: characters that converse using language models.
- `inkle-ink`, `jeremyfa-loreline`: written branching dialogue.
- `gh0stfish-pulse`, `olil123-npcragsystem`, `fixer33-perceptionpackage`: reading only, no licence found.
- `foos-unreal-advancedsight`, `zurra-lxr`: for Unreal projects.

## Claims
| Claim | Verdict | Why |
|---|---|---|
| One component on any character gives all of it | partly | The documentation says it supplies perception and memory, and that your own logic still decides and moves. |
| The unaided character does not know you are there | partly | It is true of the clip's setup; Unreal also ships a basic perception system. |
| Crowds of 100 guards are supported | unverifiable | Stated by the maker with detail levels; not measured here. |

## Not seen
- The footage itself: speech was transcribed and on-screen text read by text recognition.
- The full YouTube video and trailers 1, 3, 4 and 5.
- The price, and the plugin was not bought or run.
- The module here was tested in Node only, not inside a game.

## Agent instructions
1. Start from [the module](../demos/npc-senses/README.md) and run its tests.
2. Connect it to two or three characters first and show the owner before adding more.
3. Keep it on the server in multiplayer and keep players' remembered actions small and clearable.
4. Do not copy code from projects without a licence, or the plugin's names and assets.
5. Ask before adding a library or a paid model service.

## Check
A character behind a wall does not see the player, reacts in stages, greets a returning player differently, hears news from a friend, and frame time stays within budget with the planned crowd.

## Sources
- https://www.instagram.com/reel/DhXXG8sBGpA/ (auragame335, seen 2026-12-30: caption, speech and on-screen text)
- https://github.com/auragame33-sys/aps-docs (documentation read 2026-12-30)
- https://www.fab.com/listings/1e73ed78-a0e0-4a13-a82c-62fd1bc0fed7 (read 2026-12-30)
