---
name: property-stress-test
description: Run a property's numbers through 10,000 possible 10-year paths, report downside, baseline and upside cash flow, find the occupancy and cost breaking points, and write a watch list.
---
# Stress test ("battle simulator")

Method seen in a reel by @noi.cre (see `../../../research-briefings/property-reels-dec-2026/`). Their toolkit is gated behind a comment and was not seen; this is our own model.

## Inputs
`properties/<name>/inputs.json` (copy of `../../_templates/property/inputs.json`). Replace every example value. Each gets a line in `sources.md`.

## Process
1. Confirm the inputs with the owner, including the chances and sizes of the shocks: they drive the result.
2. `python stress.py inputs.json report.html`
3. Change one assumption at a time and rerun to see what matters most.
4. Turn the results into a watch list: lease expiries, loan maturity, rival projects, repairs, insurance.

## The model
Yearly cash flow = area x rent x occupancy - fixed costs - debt payment - surprise costs. Random per year: occupancy, rent and cost growth, recession (lower occupancy), loss of a large tenant, surprise cost. The loan rate is redrawn at the refinance year. Before tax and sale value. `amortization_years` 0 means interest only.

## Outputs
`report.html`: P10, P50, P90 of 10-year cash flow, share of paths that lose money, breaking occupancy, cost ceiling, assumptions.

## Check
Year-one cash flow matches the owner's own figures. The owner agrees with the assumptions. Present it as modeled, never as a forecast (`../../_shared/honesty.md`).
