# Handoff: make the game look more real

Date: 2026-12-28 (America/Los_Angeles). Repo: https://github.com/SacredRebel/Tools-skills (branch `main`).
For: the agent that will improve the graphics of the owner's browser game.

## Read in this order
1. `AGENTS.md` (rules of this repo).
2. `playbooks/notes/realism-words-and-device-rules.md` — 55 technique words, texture steps, device rules, prompt to copy.
3. `playbooks/notes/samurai-ride-twelve-words.md` — a riding scene upgraded one word at a time.
4. `playbooks/notes/plain-to-realistic-blueprint.md`, `lighting-shadows-tone-mapping.md`, `realism-performance-budgets.md`,
   `scale-detail-and-wear.md`, `free-materials-and-light-sources.md` — the detail behind each step.
5. `handoffs/2026-12-28-game-research.md` — multiplayer, game functions and powers from the same day.

The `.md` files are the source. Each has an `.html` twin for people.

## Find a tool
Every tool is an entry in `catalog/tools.json`, found by `id`. Today's realism entries:

- Textures: `vinicortez-vibetexturedesigner`, `kim2091-patina-toolset`, `donaldtuttle-artifexia3d`,
  `cbevss-procedural-texture-generation`, `kim2091-pbrify-remix`
- Sky, weather, water: `maxliebscher-allweatherjs`, `ck42bb-procedural-clouds-threejs`, `2600th-web-ocean-3d`,
  `reed-soul-seedocean`, `baditaflorin-threejs-water-free`
- Method and speed: `junaedkhandakar-game-dev-skill` (no licence file: ideas only), `pmndrs-upscaler` (WebGPU only),
  `syydaniel-awesome-code-animation`
- Sound: `epidemic-sound` (paid)

None of them was installed or run.

## The game: check before adding
Read from `SacredRebel/lemuria-worlds` at commit `cbe6fa8`, under `app/src/worlds/living-earth/`. Pull first; it may have moved.
Follow that repo's `AGENTS.md`: branch prefix `worlds/`, one open PR, screenshots at 390 px and desktop, no new paid services.

**Much is already there. Do not rebuild it.**

| Already in the game | Where |
|---|---|
| Low / High / Ultra tiers and weak-GPU detection | `kit/quality.ts`, `render/profiles.ts` |
| Adaptive resolution | `render/Adaptive.tsx` |
| Sun, sky light and cascaded shadows | `render/Daylight.tsx`, `render/cascades.ts` |
| Ambient occlusion, haze, bloom, tone mapping, SMAA | `render/Finish.tsx` |
| Material library and wear | `render/library.ts`, `render/wear.ts` |
| Scanned leaves and grass, KTX2 | `render/foliage.ts` |
| Meadow grass with wind | `nature/Meadow.tsx` |
| Water mirroring the land | `render/Mirror.tsx` |
| Blob shadow under the player | `kit/Look.tsx` |
| Reduced-motion handling | `LivingEarth.tsx` and menus |

So the general word list is a review checklist here, not a build list.

**Candidates to try** (a text search did not find them; confirm in code and on screen first):

| Order | Word | How | Tier |
|---|---|---|---|
| 1 | Rim light | a fresnel edge term on the player, horse and people materials only | all |
| 2 | Leaf translucency | brighten leaf cards when the sun is behind them, in the foliage shader | High |
| 3 | Drifting petals and leaves | pooled instanced cards around the camera, moved by the existing wind (`air`) | High, fewer or none on Low |
| 4 | Banners, mane and tail that lag | spring chains or a vertex wave; see `kit/horse.ts` | chains on all, cloth on High |
| 5 | Riding feel | wider field of view and faint speed streaks with speed; blur last, High only | all / High |

## How to do each one
1. Run `npm run typecheck` and `npm test` in `app/` and note the result before changing anything.
2. Take a screenshot and a frame time from a fixed view, on Low and on High.
3. Build one word behind a switch, using the existing parts switch in `render/parts.ts` if it fits.
4. Screenshot and measure again, on Low and High. Keep it only if visible and affordable.
5. Change nothing about speed, controls or rules; the live server checks movement speed and distance.
6. Turn motion effects off when reduced motion is set. No more than three flashes in any second.
7. Open one PR with the before-and-after pictures and numbers, and list what was not done.

## Not verified
- No phone or computer was measured. Tier choices are estimates.
- The candidate list comes from text search, not from playing the game.
- The samurai video's prompts were not collected.

## Start prompt
```
Read handoffs/2026-12-28-realism-guide.md in SacredRebel/Tools-skills and follow it.
In lemuria-worlds, start with candidate 1 (rim light) only. Show me before-and-after
screenshots and frame times on Low and High before doing the next one.
```
