---
name: free-materials-and-light-sources
title: Where to get free PBR materials, HDRIs and scans, by script or by hand
description: A source order for realistic textures, sky lighting and scanned props, with which sources an agent can query through an API.
status: documented
captured: 2026-12-27
---
# Where to get free PBR materials, HDRIs and scans, by script or by hand

## Summary
Most of the look of a scene comes from believable materials and one good environment light. Poly Haven and ambientCG are CC0 and have APIs, so agents start there. Megascans is reported free again on Fab but is downloaded by hand. Other sites fill gaps and have no API.

## When to use
- A surface looks like flat plastic or the lighting looks like a default viewer.
- An agent needs to collect assets for a new biome or interior.

## The working system
1. **Light first**: pick one HDRI that matches the time of day and use it as the environment before judging any material.
2. **Query the APIs**: search Poly Haven, then ambientCG; download 1K or 2K, never 8K for the web.
3. **Fill gaps by hand**: cgbookcase, ShareTextures, 3D Textures, Texture Ninja, then Megascans.
4. **Make what is missing**: procedural (Material Maker) or from a photo (DeepBump for normals on CPU; AI material models on a cloud GPU).
5. **Log each asset**: URL, licence, resolution, date in one JSON file.
### How to build it
| Item | How | What to tell the agent |
|---|---|---|
| Poly Haven API | `https://api.polyhaven.com/assets`, send a User-Agent naming the app | "Credit Powered by Poly Haven if the game calls the API live; cache files locally" |
| ambientCG API | v3 `/assets`, or v2 `/downloads_csv` for bulk lists | "Treat it as best effort; cache what you fetch" |
| Sketchfab | Download API with user OAuth | "Record the licence of each model" |
| Bulk dataset | MatSynth on Hugging Face, about 4,000 4K materials | "Only download a filtered subset" |
| Breaking tiling | Add a second detail map, rotate UVs per tile, add decals | "No large surface may show an obvious repeat" |

## Tools
- `poly-haven` and `poly-haven-public-api` for HDRIs, textures and scanned models
- `ambientcg` and `ambientcg-api` for materials
- `cgbookcase` `sharetextures` `3dtextures-me` `texture-ninja` for gaps
- `openhdri` for extra skies
- `megascans-on-fab` for photoreal scans and plants
- `smithsonian-3d-cc0` and `sketchfab-download-api` for real objects
- `matsynth` for bulk materials
- `rodzill4-material-maker` and `hugotini-deepbump` for making your own
- `threenativehq-threenative-asset-mcp` for agent access

## Claims
| Claim | Verdict | Why |
|---|---|---|
| All free texture sites are CC0 | misleading | FreePBR needs payment for commercial use and HDRMaps has its own terms |
| Poly Haven's API is free with no key | sound | Its repository says so; a User-Agent header is required and live use needs a credit |
| Megascans is free for any engine | partly | Press reports from November 2026 say so; the Fab licence page was not opened |
| Higher resolution means more realism | misleading | Past the screen's pixel density it only costs memory |

## Not seen
- ambientCG request parameters; the Fab listing and licence pages; download pages of the smaller sites.
- The anti-tiling advice is general practice, not from a fetched source.

## Agent instructions
1. Check the local library and existing catalog before downloading.
2. Ask before large downloads and state the size.
3. Store the licence with the file even though this project does not gate on it.

## Check
Every material in the scene has colour, normal and roughness, reads correctly under two different HDRIs, and has a recorded source.

## Sources
- https://github.com/Poly-Haven/Public-API (API readme, read on 2026-12-27)
- https://docs.ambientcg.com/api/ (API index, read on 2026-12-27)
- https://app.cinevva.com/guides/free-textures-hdris-materials (site comparison, read on 2026-12-27)
- https://www.cgchannel.com/?p=179945 (Megascans news, seen in search on 2026-12-27)
- https://huggingface.co/datasets/gvecchio/MatSynth (dataset, seen in search on 2026-12-27)
