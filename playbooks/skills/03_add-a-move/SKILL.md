---
name: add-a-move
description: Add a character movement from a video, game or clip pack to the movement database with timestamps, theory, poses and licensed clip sources.
status: skill
captured: 2026-12-27
---
# Add a move to the movement database

## Inputs
- The source: a link or file the owner shared, or a clip pack page
- [moves.json](../../movement-db/moves.json), the only source of truth
- [catalog/tools.json](../../../catalog/tools.json) for clip source ids

## Process
1. **Check for a twin**: search moves.json by what the body does; add a timestamp to an existing move instead of a new one.
2. **Sample the video**: one frame every 0.5 seconds for the whole clip, then every 0.1 seconds around fast moves. Never guess what fell between frames.
3. **Record what is visible**: start and end time, what the body does, how sure you are (clear, likely, not in the reel).
4. **Add the design layer**: phases, why it works, input, entry condition, next moves, starting values, camera. Say these are suggestions.
5. **Draw four poses**: follow pose_format in moves.json; they are sketches, not motion data.
6. **Find clips**: read each license at the source, say whether the clip is free or paid, and whether you read the file or only a listing. Add new sources to the catalog first.
7. **Build**: run `python playbooks/movement-db/build.py`, then open the page wide and narrow.

## Outputs
Updated `moves.json`, `index.html` and `MOVES.md` in `playbooks/movement-db/`.

## Check
`python playbooks/movement-db/build.py --check` passes. No frames, models or animations taken from someone else's game or video are stored in the repository.

## Related tools
- `leta-gamedev` for clip inspection scripts and a parkour method
- `html-anything` for page styles
