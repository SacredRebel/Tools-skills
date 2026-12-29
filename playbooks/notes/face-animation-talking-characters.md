---
name: face-animation-talking-characters
title: Faces that talk and react in a browser game
description: How to give Three.js characters lip movement, expressions, blinking and eye contact from dialogue text or live voice.
status: documented
captured: 2026-12-28
---
# Faces that talk and react in a browser game

## Summary
A talking face is several small layers running together: mouth shapes for the words, a feeling on the brows and eyes, blinking and glances, and head movement while listening. Each layer can be built and checked alone. Models with ARKit face shapes and viseme shapes can do all of it with sliders between 0 and 1, so no new animation clips are needed.

## When to use
- Characters speak in text or voice and their faces stay still.
- Story dialogue should show how a character feels.
- Multiplayer avatars should look like they are talking.

## The working system
1. **Check the model**: list its morph target names. Mouth shapes start with `viseme_`; expression shapes use ARKit names such as `browInnerUp`.
2. **Drive the mouth**: turn written lines into timed mouth shapes, or read them from live audio.
3. **Tag the feeling**: give each dialogue line one word for its mood.
4. **Blend**: ease toward that mood over about a quarter of a second and ease back when the line ends.
5. **Keep alive**: blink, glance, look at the listener, and nod now and then.
6. **Limit by distance**: animate faces only on close characters.

### Mood presets (starting values, not tested)
| Mood | Face shapes and strength |
|---|---|
| happy | mouthSmileLeft/Right 0.55, cheekSquintLeft/Right 0.35 |
| worried | browInnerUp 0.6, mouthFrownLeft/Right 0.25, mouthPressLeft/Right 0.2 |
| surprised | browInnerUp 0.5, browOuterUpLeft/Right 0.6, eyeWideLeft/Right 0.5 |
| thoughtful | browDownLeft/Right 0.2, eyeSquintLeft/Right 0.25, mouthPressLeft/Right 0.15 |
| stern | browDownLeft/Right 0.55, eyeSquintLeft/Right 0.3, mouthFrownLeft/Right 0.2 |
| sad | browInnerUp 0.55, mouthFrownLeft/Right 0.45, eyeLookDownLeft/Right 0.3 |

### Where the mouth shapes come from
| Speech source | Approach |
|---|---|
| Written text, no sound | letters to visemes with timing, pauses at punctuation |
| Recorded voice lines | analyse the audio while it plays, or bake the shapes beforehand |
| Live voice chat | analyse the incoming audio stream on each listener's device |
| Text-to-speech | use the viseme timings the speech engine returns |

### In the Lemuria game (read at commit cbe6fa8)
| Piece | State |
|---|---|
| Close-up people models | built with 15 visemes and 52 ARKit face shapes (`app/scripts/assets/rocketbox-people.mjs`) |
| Text to mouth shapes | `app/src/avatar-pack/lip-sync.ts`: speak() and mouthAt() |
| Villagers | mouths follow their lines (`worlds/living-earth/kit/Life.tsx`) |
| Other players | mouths follow live voice (`multiplayer/live/RemotePlayers.tsx`, mouthFromVoice) |
| Blink, glances, smile | `avatar-pack/body-layer.ts` |
| Story characters | talk clip and smile, but `worlds/living-earth/tale/TalePeople.tsx` passes no mouth shapes |
| Moods other than smiling | body-layer.ts has no input for them yet |

## Tools
- `met4citizen-talkinghead` full talking avatar class with lip sync and expressions; a reference to learn from.
- `met4citizen-headaudio` mouth shapes from live audio.
- `wass08-wawa-lipsync` small lip-sync library.
- `mrxz-wlipsync` calibratable lip sync in WebAssembly.
- `met4citizen-headtts` free English text-to-speech with viseme timing.
- `danielswolf-rhubarb-lip-sync` bakes mouth shapes from recordings ahead of time.
- `google-ai-edge-mediapipe` webcam face tracking that outputs 52 blendshapes.
- `alysachan830-aniface` puts that tracking on a Three.js avatar.
- `nvidia-audio2face-3d` emotional face animation from audio; heavy, for making animations beforehand.

## Claims
| Claim | Verdict | Why |
|---|---|---|
| The close-up people can show many expressions without new models | partly | The build script requires 67 face shapes; the result was not viewed on screen. |
| Story characters do not move their mouths | partly | No mouth input is passed in the code; the game was not run. |
| Audio libraries will look better than the game's own voice analysis | unverifiable | None was run side by side. |

## Not seen
- The game was not run, so no face was watched on screen.
- No library here was installed or tested.
- The mood preset strengths are untested starting points.

## Agent instructions
1. Read the game's rules file and pull the latest code first.
2. Give story characters mouth movement: pass the line being shown to `TalePeople.tsx`, call speak() once per new line and mouthAt() each frame, as `Life.tsx` does.
3. Add an optional `face` input to the body layer: a map of ARKit shape names to strengths, eased like the smile.
4. Add an optional mood to dialogue nodes in `tale/talk.ts` and map it to the presets above.
5. Honour reduced motion for head nods, and keep faces off beyond close range.
6. Keep webcam tracking opt-in; send only shape numbers to other players, never video or audio recordings.
7. Do not add a library until the built-in mouth has been judged on screen.

## Check
A short recording shows a story character's mouth moving for the length of each line, stopping at its end, with at least two moods that read differently, and the frame time unchanged on the weakest target device.

## Sources
- https://github.com/met4citizen/TalkingHead
- https://github.com/met4citizen/HeadAudio
- https://github.com/wass08/wawa-lipsync
- https://github.com/mrxz/wLipSync
- https://github.com/alysachan830/aniface
- https://developers.google.com/edge/mediapipe/solutions/vision/face_landmarker
- https://github.com/NVIDIA/Audio2Face-3D
