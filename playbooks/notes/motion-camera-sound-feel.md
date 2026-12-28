---
name: motion-camera-sound-feel
title: Motion, camera and sound that make a world feel real
description: Practitioner methods for camera smoothing and shake, animation transitions, feedback and footstep sound.
status: documented
captured: 2026-12-27
---
# Motion, camera and sound that make a world feel real

## Summary
A still frame can look good and the game still feel fake. The usual fixes are a camera that follows with smoothing, shake that decays, animation switches without sliding feet, short feedback on impacts, and sounds that never repeat exactly.

## When to use
- The game looks fine in screenshots but feels weightless in play.
- Actions have no impact and movement sounds robotic.

## The working system
1. **Smooth the follow camera**: damp with a frame-rate independent factor.
2. **Shake by trauma**: a 0 to 1 value that events add to and time drains; shake amount is trauma squared or cubed, driven by noise.
3. **Stop foot sliding**: match stride to speed, keep blends short, or use inertialization or foot locking.
4. **Impact feedback**: a few frames of hit pause, particles, sound, small kick.
5. **Vary sounds**: several clips per surface with random pitch and volume.
6. **Layer ambience**: a bed plus random one-shots placed in space.
7. **Restrain lens effects**: subtle motion blur if any; grain, aberration and depth of field get an off switch.

### How to build it
| Item | How | What to tell the agent |
|---|---|---|
| Camera damping | lerp factor 1 - exp(-k*dt) | make the camera smoothing independent of frame rate and give me the stiffness slider |
| Shake | noise times trauma squared | use trauma-based shake so small hits barely move and big hits are felt |
| Footsteps (one project's numbers) | 3 or more clips per surface, pitch about 5% and volume about 3 dB of randomness | never play the same step twice in a row |
| Ground type | raycast down, choose sound set by material | pick footstep sounds from the surface under the player |
| Juice | keep it tied to the core action | add feedback only to actions that matter and match the game's tone |

## Tools
- `gdcvault-juicing-cameras` camera smoothing and shake theory.
- `gdcvault-inertialization-gears` better animation transitions.
- `theorangeduck-dead-blending` a code-level alternative.
- `gamedeveloper-scroll-back-cameras` camera framing for 2D.
- `yomotsu-camera-controls` smooth camera moves in Three.js.
- `goldfire-howler-js` sound playback with spatial audio.
- `dimforge-rapier` physics so motion has weight.

## Claims
| Claim | Verdict | Why |
|---|---|---|
| Shake should scale with trauma squared or cubed | sound | From a GDC talk and reused by Bevy and Godot implementations |
| Feedback and screen shake make actions feel better | partly | Two well-known talks and many copies; one developer warns it only fits some situations |
| Cross-fades cause foot sliding and mush | sound | Animation programmers and a studio talk report it |
| 10 to 16 footstep variations is standard | partly | One blog; small indie examples use 3 to 5 |
| Motion blur makes a game look worse | partly | Many players switch it off; Unity notes subtle blur can smooth fast pans |
| A field-of-view or damping number is the right one | unverifiable | No source found gave values |

## Not seen
- None of the talks was watched; only listings and second-hand descriptions.
- The exponential damping formula is standard practice added by me.

## Agent instructions
1. Use delta time for all motion.
2. Expose camera, shake and pitch values as named constants for the owner to tune.
3. Offer a setting to reduce shake and disable lens effects.
4. Never claim the feel is good; record a clip or ask the owner to play it.

## Check
Play for one minute with sound: no sliding feet, no camera jitter, no identical repeated step, and impacts are noticed without being tiring.

## Sources
- https://gdcvault.com/play/1023146/Math-for-Game-Programmers-Juicing (GDC talk listing, search result seen on 2026-12-27)
- https://bevy.org/examples/camera/2d-screen-shake/ (trauma shake example, search summary seen on 2026-12-27)
- https://kidscancode.org/godot_recipes/3.x/2d/screen_shake/ (Godot recipe, search summary seen on 2026-12-27)
- https://gdcvault.com/play/1025165/Inertialization-High-Performance-Animation-Transitions (GDC talk listing, search result seen on 2026-12-27)
- https://theorangeduck.com/page/dead-blending (blog, search result seen on 2026-12-27)
- https://soundingames.dei.uc.pt/index.php/Footsteps (footstep study page, search result seen on 2026-12-27)
- https://l-pace.github.io/projects/audio-programming-unreal (project with variation numbers, search summary seen on 2026-12-27)
- https://docs.unity3d.com/2020.2/Documentation/Manual/BestPracticeMakingBelievableVisuals8.html (Unity post-processing advice, search summary seen on 2026-12-27)
