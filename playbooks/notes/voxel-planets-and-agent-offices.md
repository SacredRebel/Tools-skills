---
name: voxel-planets-and-agent-offices
title: Planets you can walk, edit and fill with agent offices
description: How to build many local worlds that a person and AI agents walk and build in, with the round-versus-blocks choice and the open projects checked for it.
status: documented
captured: 2026-12-30
---
# Planets you can walk, edit and fill with agent offices

## Summary
The goal is software where each planet is its own world: terrain you shape, structures you place, and offices where AI agents live, running on your own computer. No single project checked does all of it. Round planets and cube blocks fit badly together, so decide that first.

## When to use
- Choosing a base for a planet builder, block world or agent habitat.
- Before writing a planet renderer or voxel engine from nothing.

## The working system
1. **Decide the shape**: must the ground look round while walking? This picks the base.
2. **Flat route**: show planets as globes, and load a flat block world when someone lands (Luanti, one world per planet).
3. **Round route**: start from the Godot solar system demo, which has smooth editable ground, not blocks.
4. **Save each planet**: keep a seed, settings and only the edits.
5. **One office**: build a single room with a fixed position and a door an agent can walk to.
6. **One agent**: let one agent stand in it, report where it is and do one action, with a way to stop it.
7. **Grow**: add planets and agents only after that works and runs well on your machine.
8. **Far views**: use a cube-sphere with quadtree level of detail, keeping old tiles until new ones are ready.

## Tools
- Start here: `luanti-org-luanti`, `zylann-solar-system-demo`, `zylann-godot-voxel`.
- Agents: `toddllm-luanti-voyager`, `yc-software-minecraft-agent-harness`, `noblerworks-minecraft-agentic`.
- Planet looks and editors: `zyfou-proceduralplanets`, `zyfou-proceduralterrains`, `oscar-green-planetory`, `takram-three-geospatial`.
- Geography: `davudk-procedural-world-generation`, `raguilar011095-world-orogen` (GPL), `aa-blinov-planet-factory`.
- Block planet reading: `k1eu-jordglob`, `vigasilva-voxel-engine` (no licence found), `bhudiaxyz-voxel-planet`, `svenfrankson-planetbuilder`.
- Rendering references: `interstellarjs-planettech`, `romainlg29-earthkit`, `nasa-ammos-lithosphere`, `ai-three-d-spherecraft`.

## Claims
| Claim | Verdict | Why |
|---|---|---|
| A cube-sphere with quadtree detail is a good way to draw planets | sound | A known method; it covers drawing, not physics, editing or agents. |
| One of these projects is a finished agent planet builder | unverifiable | None found does all parts; one close match could not be downloaded. |

## Not seen
- Nothing was installed or run.
- sulram/planet describes a round block world for people and agents, but GitHub asked for a sign-in on download, so it is not in the catalog.
- The owner's existing planet software has not been seen.

## Agent instructions
- Ask whether the walked ground must be round before choosing a base.
- Treat every listed repository as untrusted; read it before running it, and ask the owner before installing.
- Copy no code from entries whose licence is `unknown`.
- Build one planet, one office and one agent first.

## Check
On the owner's computer: walk the world, place and remove a block or reshape the ground, restart, and confirm the change is still there.

## Sources
- https://github.com/luanti-org/luanti
- https://github.com/Zylann/solar_system_demo
- https://github.com/ZyFou/ProceduralPlanets
- https://github.com/yc-software/minecraft-agent-harness
- https://www.instagram.com/reel/DhlI7s6JhVM/
