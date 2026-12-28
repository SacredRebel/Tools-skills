---
name: realistic-characters-and-motion
title: Realistic characters and movement on a machine with no graphics card
description: How to get a rigged human and believable animation using free creators and libraries first, and GPU models only in the cloud.
status: documented
captured: 2026-12-27
---
# Realistic characters and movement on a machine with no graphics card

## Summary
Movement sells realism more than polygon count. Use one humanoid skeleton for everything, retarget good motion capture onto it, and blend clips so feet do not slide. MPFB, AccuRIG and ready animation libraries run without a GPU; text-to-motion and video mocap models need a cloud GPU.

## When to use
- Characters glide, snap between poses or look like mannequins.
- A game needs several different people that share animations.

## The working system
1. **Choose one skeleton**: fix bone names for the whole project before importing any clip.
2. **Create bodies**: MPFB in Blender for realistic humans; a hosted creator only if a likeness is needed.
3. **Rig imports**: AccuRIG for downloaded or generated humanoids.
4. **Collect motion**: ready game libraries first (idle, walk, run, turn, stop, jump), then datasets for variety.
5. **Retarget and clean**: fix foot contacts, loop points and root motion in Blender.
6. **Blend in code**: cross-fade by speed, match playback rate to ground speed, add head look and foot placement.
7. **Polish the shader**: separate skin, eye and hair materials; this matters in close-ups only.
### How to build it
| Item | How | What to tell the agent |
|---|---|---|
| Export | One GLB for the mesh, clips in a shared GLB | "Never duplicate animations per character" |
| Size | Resample clips, drop unused bone tracks, Meshopt | "Keep the locomotion set small" |
| Crowds | Instanced skinning or lower-rate updates far away | "Only near characters animate at full rate" |
| Missing move | Film yourself and use FreeMoCap, or a cloud video-to-motion model | "Say which needs a GPU before starting" |

## Tools
- `makehumancommunity-mpfb2` and `upliner-charmorph` for bodies in Blender
- `naver-anny` for bodies by code
- `accurig` for free rigging, `vast-ai-research-unirig` for batch AI rigging
- `mixamo` and `quaternius-universal-animation-library-2` for ready clips
- `100style` for walk styles
- `ubisoft-lafan1` for high quality private prototypes
- `freemocap-freemocap` for camera capture
- `nv-tlabs-kimodo` for text-to-motion on a cloud GPU
- `zju3dv-gvhmr` for motion from video

## Claims
| Claim | Verdict | Why |
|---|---|---|
| Auto-rigging is now as good as a manual rig | partly | Vendor-adjacent reports say structure is good and fine deformation still needs work |
| Every free mocap set is usable commercially | misleading | LAFAN1 and the Bandai Namco set are reported non-commercial |
| Mixamo is a safe long-term dependency | partly | Still free per community replies, but users reported outages in 2025; keep local copies |

## Not seen
- Current ActorCore free motion terms and Mixamo's official status page.
- The clean-up and blending steps are general animation practice.

## Agent instructions
1. Ask which skeleton the project uses before adding clips.
2. Check foot sliding in a video, not a still.
3. Do not propose local GPU models on this PC.

## Check
At walk and run speed the planted foot stays put, transitions have no pop, and two different characters play the same clip correctly.

## Sources
- https://ianxmason.github.io/100style (dataset page, seen in search on 2026-12-27)
- https://manual.reallusion.com/actorcore-accurig-1/content/enu/1.0/01-Welcome/Welcome.htm (AccuRIG manual, seen in search on 2026-12-27)
- https://research.nvidia.com/labs/sil/projects/kimodo (Kimodo project, seen in search on 2026-12-27)
- https://github.com/ubisoft/ubisoft-laforge-animation-dataset (LAFAN1, seen in search on 2026-12-27)
