# 08_formats: export every frame and size

## Inputs
- Reference: `../../_shared/platforms.md`
- Working: `episodes/<series>/<episode>/master.mp4`

## Process
Run `python _tools/export.py <master> <exports folder>`. Use `--focus 0.3` to move the crop left, or auto-vertical-reframe when the subject moves. Cut 2 to 4 shorts from the strongest moments. Add captions per format.

## Outputs
- `episodes/<series>/<episode>/exports/`

## Check
Script reports the sizes. Owner spot checks faces and captions on a phone.
