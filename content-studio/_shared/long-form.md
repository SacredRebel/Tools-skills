# long-form: episodes from 5 minutes to feature length

Editing and publishing do not limit length in practice. Generated clips are short, so a long episode is many shots, and the limits are review time, cost and consistency. A verified YouTube account can upload up to 12 hours or 256 GB (unverified: 15 minutes); check the current rule.

## Size of the job (arithmetic at 5 seconds a shot, 2 to 3 attempts each)
| Length | Shots | Generations |
|---|---|---|
| 1 min | 12 | 24 to 36 |
| 5 min | 60 | 120 to 180 |
| 20 min | 240 | 480 to 720 |
| 90 min | 1,080 | 2,200 to 3,200 |

Work up in this order: 1 minute, then 5, then 20. Go longer only when the step before is consistent and affordable.

## Structure
Episode, then sequences (2 to 5 minutes, one place or goal each), then scenes, then shots. Name shot cards `SS-SC-NNN.md` (sequence, scene, shot). Each sequence runs stages 03 to 07 by itself and is approved before the next one is generated.

## Spend less per minute
Not every shot needs a video model. Use, cheapest first: a still with a camera move, parallax layers, a 2D rig, code motion graphics, then generated video. Reuse establishing shots, loops and backgrounds. Longer holds under narration need fewer shots.

## Keeping it consistent
- Locked asset files and the style block, unchanged for the whole season.
- `continuity.md` in the episode: per scene, each character's clothes, injuries, held objects, time of day, weather. Update it when a select is accepted.
- One colour grade, one voice setting per character, one sound bed per place.
- After each sequence, make a contact sheet of one frame per shot and compare faces and palette side by side.

## Stitching
`python _tools/stitch.py <clips folder> <out.mp4>` joins clips in name order into one 1080p, 30 fps file and prints the start time of each (use them for chapters). Join shots into sequences, then sequences into the episode, so one change redoes one sequence.

## Editing by hand
Kdenlive or Shotcut, with proxy clips turned on for a machine without a graphics card. CapCut is convenient for shorts and captions; some features are paid and it is not built for agents. DaVinci Resolve is stronger and needs a good graphics card. LosslessCut trims long files without re-encoding.
