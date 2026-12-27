# Lemuria agent: character movement, top priority

Paste this to the agent:

```text
Pull the latest main of https://github.com/SacredRebel/Tools-skills.git.
Read AGENTS.md, then workflows/character-movement-standard.md and workflows/game-movement-controls-and-animation.md.

Top priority: character movement. It is laggy and stiff, and it differs from world to world.
I want one standard that is smooth, realistic and identical in every world, on the Black Mountain map and in future worlds.

Phase 1 is research only. Change no game code, install nothing, publish nothing.
1. Audit how the character moves in every world and on the map. Record short clips and list what is wrong.
2. Start from "Try these first" in the standard page, look up each id in catalog/tools.json, load the listed agent skills that help, then check the other candidates and clip sources. Read their code, try their live demos, and look for anything better.
3. Give me a plain plan: the base you recommend, the clips to add, the order of worlds, the risks (React upgrade, saves, multiplayer), and how I will test it.
Then stop and wait for my yes.

Use ready-made, free and open-source kits and clips. Write as little new code as possible.
Claude Duet can help build after I approve the plan.
```
