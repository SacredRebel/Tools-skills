# playbooks/movement-db/ - character movement database

One job: hold each character move once, with where it was seen, why it works and which licensed clips cover it.

## Inputs
- Videos or clip packs the owner shares, added with [the add-a-move skill](../skills/03_add-a-move/SKILL.md)
- `../../catalog/tools.json` for clip source ids

## Process
- Edit `moves.json` only; it is the source of truth
- `python playbooks/movement-db/build.py` writes `index.html` and `MOVES.md` from it and `template.html`
- `python playbooks/movement-db/frames.py <video> <folder>` cuts your own copy of the reference video into labelled frames per move; keep that folder out of git
- Store no frames, models or animation files from other people's games or videos

## Outputs
- `index.html`: the move lab, a page with animated sketches, a timeline and the data embedded as JSON
- `MOVES.md`: the same content as plain text

## Check
`python playbooks/movement-db/build.py --check` passes and the page has been looked at in a browser.
