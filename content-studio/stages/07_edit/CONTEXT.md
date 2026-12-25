# 07_edit: cut the master

## Inputs
- Working: `episodes/<series>/<episode>/selects/`, `audio/`, `shots/`

## Process
For long episodes, read `../../_shared/long-form.md`; join shots into sequences with `_tools/stitch.py`, approve each, then join the sequences.
Assemble in shot order, trim dead frames, one colour grade per series, mix speech above music (about -14 LUFS), same intro and outro every episode. Keep the edit project so it can be changed.

## Outputs
- `episodes/<series>/<episode>/master.mp4` (16:9, no burned captions)

## Check
Owner watches it to the end and says yes.
