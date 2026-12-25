# 04_assets: lock characters, places and props

## Inputs
- Reference: `../../_shared/style.md`, `../../_templates/asset.md`
- Working: `episodes/<series>/<episode>/shots/`

## Process
For each asset in the shots: write the full descriptor, make the reference sheet, stress test it (angles, light, two-shots), then set `status: locked`.

## Outputs
- `_shared/assets/<name>.md`

## Check
`python _tools/check.py episodes/<series>/<episode>` passes, and the owner approves each sheet.
