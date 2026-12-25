---
name: missing-business-map
description: Compare local spending demand with existing businesses and estimate which use each vacant commercial space could capture the most sales with.
---
# Missing-business map

Method seen in a reel by @noi.cre (see `../../../research-briefings/property-reels-dec-2026/`). Their data and model were not shown; this is our own, much simpler version.

## Inputs
Three CSV files in `properties/<name>/map/`:
- `demand.csv`: `lat,lon,category,annual_spend` (one row per block or census area).
- `supply.csv`: `lat,lon,category,sqft` (existing businesses).
- `vacant.csv`: `id,lat,lon,sqft` (candidate spaces).

## Process
1. Gather the data (`../../_shared/data-sources.md`). Log every source.
2. `python gap.py demand.csv supply.csv vacant.csv map.html`
3. Read the top results. Visit or call: is the space really vacant, is the use allowed by zoning, is there parking and access?

## The model
Huff model: each demand point splits its spending among businesses in proportion to size divided by distance squared, including an "everything farther away" option. Each vacant space is tested one use at a time. Outputs are sales, not profit, and ignore brand, rent and build-out cost.

## Outputs
`map.html`: ranked table of space and use, and a plot of demand, businesses and spaces.

## Check
Run it on one existing business first and compare with what you know of its trade. No ranking of people by protected traits (`../../_shared/honesty.md`).
