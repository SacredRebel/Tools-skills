---
name: pose-sheet-to-game-animation
title: Turn a pose sheet into a game move
description: Make six key poses of one character, let a tool fill the motion between them, and export to a game engine.
status: documented
captured: 2027-01-02
---
# Turn a pose sheet into a game move

## Summary
A reel from Rigmatik says a prompt such as make a strong jump attack leaves the AI guessing, and shows building the move from poses instead.

## When to use
- Adding attacks, jumps and gestures to a game character.
- Giving an agent a precise animation brief.

## The working system
1. **Pose sheet**: Ask an image model for one character in six poses, crouch, rise, peak, dive, hit, landing, on a plain background.
2. **Load the poses**: In Rigmatik, drop the picture in so each pose becomes a key pose.
3. **Shape the timing**: The example uses a jump 3 m high with a 0.1 s hold at the top.
4. **Fill between**: Let the tool build the motion between poses.
5. **Check**: Watch feet, hands and balance from more than one side and fix bad poses.
6. **Export**: Send it to Godot, Unity or Unreal, or a glTF pipeline, and test in the game.

## Tools
| Job | Start with |
|---|---|
| Poses to animation | `rigmatik` |
| Character rigs in Blender | `makehumancommunity-mpfb2` |

## Claims
| Claim | Verdict | Why |
|---|---|---|
| Pose keys give more control than a one-line prompt | sound | You state the shape at each key moment; this is ordinary keyframe animation. |
| The before and after show the gain | partly | The maker says both sides were made in Rigmatik and one is stiff on purpose. |

## Not seen
- The gated tutorial was not requested.
- Rigmatik was not tried; app pricing is not stated on its site.

## Agent instructions
- Write every new move for Lemuria as named poses with times before animating.
- Check the licence of any library clip before shipping it.

## Check
The move reads clearly at game camera distance and the landing does not slide.

## Sources
- https://www.instagram.com/reel/DhnpqGHhcqk/
- https://rigmatik.com/
