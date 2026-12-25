---
name: property-zoning-envelope
description: Turn a parcel's zoning rules into the biggest building allowed there, with every rule quoted from the code, then hand it to feasibility.
---
# Zoning to buildable envelope

Fills the gap between reading a zoning code and knowing what fits on a lot.

## Inputs
The address, the lot's width, depth and street side, and the zoning code from the authority's own site.

## Process
1. Find the zone for the parcel on the authority's zoning map (tools: `../../routes/01-zoning.md`).
2. Read the zone's chapter and any overlay. Copy each limit into `zone.json` (copy `zone.example.json`) with the section number, a quoted sentence and the date. A rule you cannot quote stays `null`.
3. `python envelope.py zone.json`
4. List what the script does not cover: parking, access, fire separation, easements, heritage, flood and slope, discretionary approvals.
5. Pass the floor area to `../05_feasibility/SKILL.md`.

## Outputs
Allowed use list, footprint, storeys, floor area, units if density is limited, and which rule is the binding one.

## Check
Every number has a citation. The planning office confirms before money is spent. Irregular lots need a drawn check; this script assumes a rectangle.
