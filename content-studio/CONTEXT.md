# content-studio: the pipeline

The model has no memory, so the files are the memory.

## Layers
- `_shared/`: the factory. Mission, story bible, style, voice, platforms, rights, assets. Changes rarely, constrains everything.
- `_templates/`: copy these to start a series, episode, asset or shot.
- `episodes/<series>/<ep-NN-slug>/`: the product. One folder per episode.
- `stages/`: one contract per step, run in order.
- `_tools/`: scripts that check and export.

## Stages
| Stage | Output in the episode folder | Gate |
|---|---|---|
| 01_season | `brief.md` | owner |
| 02_script | `script.fountain` | owner |
| 03_storyboard | `shots/NNN.md`, `animatic.mp4` | owner |
| 04_assets | `_shared/assets/*.md` set to `status: locked` | owner + `_tools/check.py` |
| 05_shots | `selects/` | agent review + owner |
| 06_sound | `audio/` | agent |
| 07_edit | `master.mp4` | owner |
| 08_formats | `exports/` | `_tools/export.py` + owner spot check |
| 09_publish | `publish.md`, `results.md` | owner |

## Status
An episode's stage is the first output that does not exist yet. A failed check writes `check.md` with first line `fail: <why>` and stops the run.
