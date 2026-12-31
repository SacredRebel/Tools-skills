---
name: property-opportunity-map
title: Property opportunity map in 3D
description: How to build a 3D city map that filters parcels by signals and budget, compares build potential and combines neighbouring lots.
status: documented
captured: 2026-12-31
---
# Property opportunity map in 3D

## Summary
A 3D map where each parcel carries facts and signals, so you can filter by budget, see unused capacity and test combining lots. The source video is an illustration on demo data, not a working product.

## When to use
- Adding a property research layer to an existing real estate map.
- Showing a client or investor what a site could hold.

## The working system
1. **Pick one area**: a few hundred parcels in one county or city.
2. **Load parcels and buildings**: official county layers first, then paid parcel data where needed.
3. **Draw the city**: extrude building outlines on the map; add photo-realistic tiles only for close views.
4. **Add signals**: facts with a source and date, such as vacant lot, small building on large land, long time since last sale.
5. **Filter**: by signal type and a budget range, with estimates labelled as estimates.
6. **Capacity**: compare the existing floor area with what zoning appears to allow.
7. **Assemblage**: select adjoining lots and compare separate with combined area.
8. **Save scenarios**: keep a shortlist, then verify each by hand with the county and a planner.

## Tools
| Job | Start with |
|---|---|
| Map and 3D city | `maplibre-maplibre-gl-js`, `visgl-deck-gl`, `cesiumgs-cesium` |
| Photo-realistic close views | `google-map-tiles-api-photorealistic-3d-tiles`, `nasa-ammos-3dtilesrendererjs` |
| Buildings and places | `overturemaps-data`, `microsoft-usbuildingfootprints` |
| Parcels | `ventura-county-gis-downloads`, `regrid-parcel-api` |
| Store and measure | `postgis-postgis`, `turfjs-turf`, `duckdb-duckdb-spatial` |
| Serve map tiles | `felt-tippecanoe`, `protomaps-pmtiles` |

## Claims
| Claim | Verdict | Why |
|---|---|---|
| Finds off-market deals | unverifiable | The demo shows invented data; a signal does not mean an owner wants to sell. |
| The free toolkit is this simulator | misleading | The end card says it offers workflows, not simulator access. |

## Not seen
- The creator's toolkit was not requested.
- No dataset was downloaded and no map was built.

## Agent instructions
- Keep signals about the property. Do not guess at an owner's money, health or family situation.
- Do not build profiles of private individuals; group ownership only for companies and other entities.
- Label capacity and price figures as estimates needing a planner, broker or appraiser.
- Read each data source's licence before storing or showing its data.
- Check outreach and fair housing rules before contacting anyone.

## Check
Pick ten flagged parcels and confirm size, use and zoning against official records.

## Sources
- https://www.instagram.com/reel/Dhl7j19sJS8/
- https://github.com/microsoft/USBuildingFootprints
- https://rma.venturacounty.gov/en/divisions/rma-gis
- https://regrid.com/api
