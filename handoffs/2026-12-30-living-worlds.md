# Handoff: make Lemuria's people and world feel alive (2026-12-30)

**For:** Claude, to write the next prompt for the agent that implements this.

## Your job
Write one prompt for the implementing agent. Cover phase 1 only, with later phases listed as not to be started. Ask for a short plan first, then the owner's yes, then code.

## What the owner wants
A multiplayer browser game with several worlds, ranches, quests, powers and movement, where the worlds feel alive and rich.

## Read first
1. In `SacredRebel/lemuria-worlds`: `AGENTS.md`, then `app/src/worlds/living-earth/` (`kit/Life.tsx`, `kit/routines.ts`, `kit/walkers.ts`, `tale/`, `save.ts`, `coop.ts`).
2. In `SacredRebel/Tools-skills`: `playbooks/notes/living-world-layers.md`, `playbooks/notes/npc-senses-and-memory.md`, `playbooks/demos/npc-senses/`.

## Already in the game (read at cbe6fa8, 26 December; check for newer commits)
- 15 kinds of animals with alarm, flight, flocking and a coyote chase (`wildlife.ts`).
- A synthesised soundscape with placed sources (`sound.ts`) and footsteps (`kit/Sound.tsx`).
- Climate that drives sound and animals (`climate.ts`).
- Villager trades with daily schedules and written lines (`kit/routines.ts`).
- A twelve-quest story and destination lines (`tale/quests.ts`).

Do not add second versions of these.

## Missing, in the order proposed (the owner has not approved this order)
1. **Notice and remember.** Connect `npc-senses` to two villagers: they look up, greet, and greet a returning player differently.
2. **Pass it on.** Villagers exchange short written lines and share news with `tell()`.
3. **Choose.** Needs and weather bend `taskAt()`; UtilitAI is an option, or a few lines of our own.
4. **Respond.** Lines and small quests open from what happened, inside the existing story system; SimpleQBN is an option.
5. **Later, only if wanted.** Off-screen life, factions, an economy.

## Phase 1 is done when
- A wall blocks sight, and reactions come in stages.
- The second meeting differs from the first.
- Routines still run and the existing tests pass.
- Screenshots at 390 px and desktop width, with frame time before and after.

## Limits
- Branch prefix `worlds/`, at most one open pull request, public repository.
- Villagers are game characters with written lines; no real person's words or likeness.
- No new paid service, including language models, without Paul's yes.
- Record any added asset and its licence in `assets/LICENSES.md`.
- Demo and simulation results never award verified XP or anything of value.

## Questions the plan must answer
- Is a villager's memory private to each player, or shared in co-op? Recommended: private and saved locally first.
- If shared, which player's machine or which server decides, so everyone sees the same thing?
- How does a player clear what villagers remember?

## Tools and licences
- Full list with links: `catalog/tools.json`; ids are in the living-world note.
- `npc-senses` is our own code, tested in Node only, never inside the game.
- No licence found, so read only: `lochheadr92-living-world`, `skorotkiewicz-npc-talkstate`, `gh0stfish-pulse`, `olil123-npcragsystem`, `fixer33-perceptionpackage`.
- Check terms before use: `ensemble-engine-ensemble` (BSD 4-clause), `zntznt-simulations` (AGPL).
- None of the new projects was installed or run.
