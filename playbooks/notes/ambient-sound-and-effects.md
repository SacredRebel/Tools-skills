---
name: ambient-sound-and-effects
title: Sound that makes a scene feel real
description: A layered ambience and effects setup for browser games using recorded royalty-free libraries, cheap on any hardware.
status: documented
captured: 2026-12-27
---
# Sound that makes a scene feel real

## Summary
Audio is the cheapest realism there is. Layer a quiet bed, positional emitters and reactive effects with variation. Recorded libraries beat generated sound for now and cost no GPU.

## When to use
- A good-looking scene still feels empty or fake.
- Footsteps, impacts or vehicles sound repetitive.

## The working system
1. **Bed**: one looping stereo ambience per area, cross-faded between areas.
2. **Emitters**: positional loops on water, fire, machines, birds in trees.
3. **Events**: footsteps by surface, impacts by material, 4 to 8 variants each.
4. **Vary**: random pitch and gain a few percent; never play the same clip twice running.
5. **Space**: lower-pass when occluded or indoors, a short reverb per room.
6. **Ship small**: trim, normalise, export Opus or AAC, lazy load by area.
### How to build it
| Item | How | What to tell the agent |
|---|---|---|
| Positional audio | THREE.PositionalAudio with a listener on the camera | "Start audio only after the first user gesture" |
| Mixing | Buses for ambience, effects, music and voice | "Add a volume slider per bus" |
| Sources | Sonniss archive first, Freesound for specifics, CC0 packs | "Record source and licence per file" |
| Tiny UI sounds | ZzFX generated in code | "No files for interface blips" |

## Tools
- `sonniss-gdc` for recorded ambience and foley
- `freesound` for searching specific sounds
- `opengameart` for CC0 packs
- `goldfire-howler-js` for playback and sprites
- `killedbyapixel-zzfx` for procedural blips
- `sonyresearch-woosh` for generated effects on a cloud GPU

## Claims
| Claim | Verdict | Why |
|---|---|---|
| The Sonniss bundles are free for commercial games | sound | Its page says royalty free with no attribution; AI training is forbidden |
| Everything on Freesound is free to use | misleading | Licences differ per sound and include non-commercial |
| Generated sound effects replace libraries | partly | Useful for gaps; the newest open weights seen are non-commercial |

## Not seen
- No listening test; the mixing steps are general game audio practice.
- Sizes: the Sonniss page lists about 207 GB across yearly parts, so pick only needed parts.

## Agent instructions
1. Ask before downloading a bundle part and state its size.
2. Never feed Sonniss files into AI training.
3. Test with the screen off: the place should still be recognisable.

## Check
Stand still for one minute: no audible loop seam and no identical repeated footstep; direction of emitters matches the view.

## Sources
- https://sonniss.com/gameaudiogdc/ (licence and sizes, read on 2026-12-27)
- https://freesound.org/docs/api/authentication.html (API auth, seen in search on 2026-12-27)
- https://ai.sony/blog/introducing-woosh-sony-ais-sound-effect-foundation-model (model news, seen in search on 2026-12-27)
