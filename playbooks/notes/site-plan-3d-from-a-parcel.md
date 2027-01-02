---
name: site-plan-3d-from-a-parcel
title: 3D site plan and feasibility from a parcel
description: How to go from a parcel boundary to lot layouts, a 3D view and a money check, with every number labelled by its source.
status: documented
captured: 2027-01-01
---
# 3D site plan and feasibility from a parcel

## Summary
A short video shows a land tool: a boundary on aerial imagery, constraint colours, a lot layout in 3D with lot sizes and frontage, a printable plan sheet, and sliders that show whether the project makes or loses money. The plan sheet says it uses county map data and is not a survey.

## When to use
- Screening land before spending on surveyors and engineers.
- Showing an owner or investor two or three layout options.

## The working system
1. **Boundary**: load the parcel from county data and record its number and area.
2. **Terrain**: load elevation data and build a light 3D mesh.
3. **Constraints**: overlay flood, wetlands, water, easements and setbacks.
4. **Rules**: record zoning minimums for lot size, frontage and density, with the code section.
5. **Layouts**: draw two or three options with roads and lots, and compute each lot's area and frontage.
6. **3D views**: place simple house volumes; save aerial, entrance, street, water and utility views.
7. **Money check**: sliders for home size, build cost and lot or sale price; show margin, months and peak cash.
8. **Plan sheet**: export one page with the layout, data table, legend and open questions.
9. **Hand over**: a surveyor, civil engineer and planner confirm before any offer depends on it.

## Tools
| Job | Start with |
|---|---|
| Elevation | `usgs-3dep`, `hyriver-py3dep` |
| Terrain mesh | `mapbox-delatin` |
| Flood and wetlands | `fema-flood-maps`, `fws-national-wetlands-inventory` |
| Lot geometry | `shapely-shapely`, `geopandas-geopandas`, `qgis-qgis` |
| Drone capture | `opendronemap-odm` |
| CAD export | `mozman-ezdxf` |
| Ready-made products to compare | `testfit`, `autodesk-forma` |

## Claims
| Claim | Verdict | Why |
|---|---|---|
| AI tells you what you can and should build | misleading | It can test layouts against entered rules; permits, soils and title need people. |
| Lot sizes and money results are reliable | unverifiable | They rest on map data and assumptions that the video does not check. |

## Not seen
- The software's maker, price and method were not checked.
- The audio was not transcribed; only sampled frames were read.

## Agent instructions
- Tag every number as measured, historical, estimated or assumed, and show the tag on screen.
- Show a loss as plainly as a profit.
- Label sheets "concept, not a survey".
- Keep an open-questions list: access, sewer or septic, water, easements, title, dam or drainage.

## Check
Lot areas add up to the parcel area less roads and open space, and every assumption is listed.

## Sources
- https://www.threads.com/@custom_ai_systems/post/DhodHayCS0d
- https://www.fws.gov/program/national-wetlands-inventory/data-download
- https://www.usgs.gov/3d-elevation-program
