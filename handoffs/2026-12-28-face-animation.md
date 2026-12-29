# Handoff: talking faces in the game

Date: 2026-12-28 (America/Los_Angeles). Repo: https://github.com/SacredRebel/Tools-skills (branch `main`).
For: the agent that will add facial animation to the owner's browser game (`SacredRebel/lemuria-worlds`).

## Read in this order
1. `AGENTS.md` in this repo, and `AGENTS.md` in the game repo (its rules win for game code).
2. `playbooks/notes/face-animation-talking-characters.md` — layers, mood presets, game state, steps, check.

## Tools (ids in `catalog/tools.json`)
- New: `wass08-wawa-lipsync`, `met4citizen-headaudio`, `mrxz-wlipsync`, `alysachan830-aniface` (all MIT).
- Already listed: `met4citizen-talkinghead`, `met4citizen-headtts`, `danielswolf-rhubarb-lip-sync`,
  `google-ai-edge-mediapipe`, `nvidia-audio2face-3d`.

None was installed or run.

## What the game already has (read at commit cbe6fa8)
Close-up people carry 15 mouth shapes and 52 expression shapes. Villagers move their mouths from text, other players
from live voice, and faces blink, glance and smile. Pull first; the code may have moved.

## Task, in order
1. Story characters: move their mouths with the line being shown.
2. Moods: add a `face` input to the body layer and an optional mood per dialogue line.
3. Listening: a small nod or raised brow while the other person talks.
4. Only if the mouth looks wrong on screen: try an audio lip-sync library.
5. Later, with the owner's yes: opt-in webcam expressions.

## Prompt to copy
```
Read playbooks/notes/face-animation-talking-characters.md from SacredRebel/Tools-skills.
In lemuria-worlds, do steps 1 and 2 of the handoff. Follow the game's AGENTS.md.
Show me a short recording with two different moods, plus the frame time on a phone preset.
```

## Ask the owner before
Adding a dependency, turning on a camera, or using any paid or hosted voice service.
