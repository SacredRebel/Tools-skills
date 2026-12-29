---
name: land-site-plan-3d-studies
title: 3D land studies that show how many homes fit
description: What a browser site-plan tool shown on Threads does, the public data behind that kind of tool, and open-source starting points.
status: documented
captured: 2026-12-29
---
# 3D land studies that show how many homes fit

## Summary
An account posts six clips of a browser tool that turns a tract of land into a 3D concept plan for developers and investors. It shows terrain, lots with sizes and zoning, streets, water and sewer, and what limits each lot. The tool is not named. Open-source projects and free US public data cover much of the same ground.

## When to use
- Screening land before paying for a survey.
- Offering a visual site study as a business service.
- Planning a ranch or village layout on real terrain.

## The working system
1. **Boundary**: get the parcel from county GIS or draw it.
2. **Ground**: pull LiDAR elevation and derive contours, slope and drainage.
3. **Limits**: add flood zones, streams, wetlands, soils and setbacks.
4. **Layout**: place streets and lots, then buildable envelopes inside setbacks.
5. **Services**: route water and sewer, and check pipe depth along a profile.
6. **Show**: render in 3D with layer switches and a clickable card per lot.
7. **Caveat**: label every output as screening, not a survey or engineering.

### Seen in the clips
| Area | Features |
|---|---|
| Layers | contours at 5 ft, LiDAR ground, spot grades, drainage arrows, building envelopes, lot labels, slope, aerial, cut and fill, streets and utilities |
| Views | aerial, entrance, street level, utilities, orbit, underground |
| Lot card | area, frontage, setbacks, buildable area, average slope and fall, septic screening |
| Utilities | water main, pump stations, sewer profile with cover, trench depth and rock depth from soil survey |
| Other | build-out time slider, flat plan drawings |

### Public data to start from
| Need | Source |
|---|---|
| Elevation | USGS 3DEP |
| Flood zones | FEMA National Flood Hazard Layer |
| Streams | USGS hydrography |
| Soils and rock depth | USDA soil survey |
| Parcels and zoning | county GIS; coverage and fields differ by county |

## Tools
- `chasebuilds-land-feasibility-3d` closest open match: LiDAR terrain, lots, cut and fill, flood.
- `hthillman-site-base-plan` public data for a US address into CAD and GIS files.
- `hartc17-lot-split-feasibility` zoning-rule lot splitting.
- `manandhameliya888-real-estate-map-planner` live re-planning with 3D and pro forma.
- `rreynolds26-lotline` one county's live layers wired into a planner.
- `usgs-3dep` elevation data.
- `hyriver-py3dep` fetch elevation from Python.
- `hyriver-pygeohydro` flood, water and soil data from Python.
- `maplibre-maplibre-gl-js` map and terrain display.
- `turfjs-turf` setbacks, areas and other geometry.

## Claims
| Claim | Verdict | Why |
|---|---|---|
| The tool shows how many homes fit and the profit | partly | Lot layouts are shown; profit figures were not seen in the sampled frames. |
| Public data is enough for a first screen | partly | It supports screening, but boundaries, soils and utilities still need local verification. |

## Not seen
- The tool's name, code and price.
- Audio was not transcribed, and only sampled frames of the six clips were read.
- None of the listed projects was installed or run.

## Agent instructions
1. Ask which state and county the first test parcel is in.
2. Try `hthillman-site-base-plan` and `chasebuilds-land-feasibility-3d` first; both are MIT.
3. Do not copy code from the three projects without a licence file.
4. Show data source and date for every layer, and mark missing layers as missing.
5. Never present a concept plan as a survey, a zoning approval or an engineering design.

## Check
For one real parcel, the study shows terrain, flood and slope layers with sources, a lot layout inside setbacks, and a visible screening-only notice.

## Sources
- https://www.threads.com/@custom_ai_systems/post/DhiR_f8AcI9 (video frames read on 2026-12-29)
- https://github.com/chasebuilds/land-feasibility-3d
- https://github.com/hthillman/site-base-plan
