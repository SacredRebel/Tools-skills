---
name: log-a-video
description: Turn a saved reel or tutorial into one self-contained HTML briefing with frames, transcript and graded claims, then into a skill.
---
# Log a video

Follows the repo's reel briefing format and the HTML Anything rule of one self-contained page, checked in a browser.

## Inputs
- The video file. Never download one without asking.
- Needs ffmpeg and faster-whisper on the machine.

## Process
1. Write `notes.json` next to the video's working folder: title, creator, what it shows, steps, claims with a verdict, what was not shown, rebuild tools.
2. Run `python brief.py video.mp4 notes.json out.html`.
3. Read every frame and the whole transcript; correct `notes.json` and rerun.
4. Open the page in a browser.
5. If the method is worth repeating, add a numbered skill folder beside this one and run `python ../../_tools/render.py`.

## Outputs
A briefing in `research-briefings/<collection>/`, and a line in that folder's `CONTEXT.md`.

## Check
Claims are graded sound, partly, unverifiable or misleading. A comment-to-get toolkit is never described as seen.
