---
name: property-feasibility
description: Compare many designs or floor-by-floor uses for a building or parcel by cost, income, value and profit, and work backwards to the most you can pay for the land.
---
# Feasibility and best use

Method seen in three reels by @noi.cre (best use per floor; 100 designs on one site; hidden land value). Their toolkits are gated and were not seen.

## Inputs
- `site.json`: land price, cap rate, target profit, soft cost, financing and contingency shares.
- `options.json`: each option is a list of spaces with use, area, yearly rent per area, build or conversion cost per area, occupancy and operating expense share. Every number needs a source.
- Screening many parcels: `parcels.csv` with `id,lot_sqft,allowed_far,built_sqft,ask`.

## Process
1. Check what zoning allows first: allowed uses, floor area ratio, height, parking, exits, access.
2. `python feasibility.py site.json options.json`
3. Every use on every floor: `floor_mixes()` in the same script builds the list.
4. Many parcels: `screen()` ranks the ones that use the least of what is allowed.
5. Run the best three options through `../02_stress-test/SKILL.md`.

## The model
Net income = area x rent x occupancy x (1 - expense share). Value = net income / cap rate. Cost = build cost x (1 + soft + financing + contingency). Profit = value - cost - land. Most to pay for land = value - cost - target profit. Before tax. No timing or phasing.

## Outputs
Options ranked by profit, with value, cost and maximum land price.

## Check
Local contractors price the winner. A broker confirms rents and cap rate. Small changes in cap rate move value a lot: show it at plus and minus half a point.
