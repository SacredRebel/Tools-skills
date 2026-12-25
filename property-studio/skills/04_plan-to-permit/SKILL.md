---
name: property-plan-to-permit
description: Read a building plan into structured values, check them against the plot and local rules, show the house in 3D, and prepare draft permit documents for a qualified person to review and send.
---
# Plan to permit

Method seen in a reel by @danielderrick.ai (German app "Vorab"; see `../../../research-briefings/property-reels-dec-2026/`). His code and playbook were not seen.

## Inputs
The plan PDF, the plot's size and address, and the local rules from the official source (with date).

## Process
1. Read every value from the plan into `plan.json` (copy `plan.example.json`): footprint, height, storeys, rooms, distances to boundaries. Keep the page number for each.
2. `python check.py plan.json`. Fix misreadings and show every failed rule.
3. Show the result in 3D: your BIM or 3D tool (see `../../_shared/toolbox.md`).
4. List the obligations and documents for that authority from its official checklist, not from memory.
5. Fill drafts from the authority's own forms.

## Outputs
`plan.json`, the check result, a document checklist and unsigned drafts.

## Check
A licensed designer or architect reviews and signs where the law requires it. **Never send anything to an authority automatically.**
