# Character movement database

Generated from moves.json by build.py. Do not edit by hand.

Reference: [Tachyon Flow gameplay reel (third-person parkour, in development)](https://www.instagram.com/reel/Df_YR0yzQNw/) by JankyAnims. Sampling: one frame every 0.5 s over the whole reel, every 0.1 s around six fast moves. Times and descriptions are what was seen on screen. Physics numbers, inputs and poses are our own design suggestions, not data from the game. No frames or assets from the game are stored here.

## Sprint (`sprint`)

- Seen at: 0.1 to 0.9 s, 8.1 to 9.6 s, 13.1 to 13.9 s, 32.1 to 32.6 s, 49.6 to 51.1 s, 53.6 to 54.8 s
- How sure: clear
- On screen: Upright run with a slight forward lean, strong arm swing, speed streaks on screen at high speed.
- Phases: contact, drive, flight
- Why it works: The home state. Every other move starts from it and should hand back to it without losing speed.
- Player input: Move stick held forward.
- Starts when: On ground with speed above the jog threshold.
- Leads to: Hurdle jump, Leap onto a wall, Slide under an overhang, Side wall run, Drop and wide-arm landing
- Starting values (tune by play): top_speed_ms = 8, time_to_top_speed_s = 0.8, lean_deg = 10
- Camera: Low chase camera behind, widening the field of view a little as speed rises.
- Clips: Letadev parkour skill and kit (MIT code, CC0 clips; free): Sprint_Loop
- Clips: Universal Animation Library 2 (CC0; part free, rest paid): Sprint_Enter, Sprint_Loop, Sprint_Exit

## Hurdle jump (`hurdle-jump`)

- Seen at: 0.9 to 1.3 s, 15.3 to 15.8 s, 30.9 to 31.3 s, 55 to 55.4 s
- How sure: clear
- On screen: One-leg take-off just before a low wall, legs tuck, one arm reaches out, no hand on the obstacle.
- Phases: take-off, tuck, reach for the ground
- Why it works: A jump over something thin. The player presses jump; the character adjusts the arc so the feet clear the edge.
- Player input: Jump.
- Starts when: Obstacle below hip height ahead, with room to land behind it.
- Leads to: Sprint, Drop and wide-arm landing
- Starting values (tune by play): jump_height_m = 1.2, coyote_time_s = 0.1, jump_buffer_s = 0.12
- Camera: Stays behind and lags slightly on the way up so the jump reads as height.
- Clips: Letadev parkour skill and kit (MIT code, CC0 clips; free): Jump_Start, Jump_Loop, Jump_Land
- Clips: Universal Animation Library 2 (CC0; part free, rest paid): Jump_Start, Jump_Loop, Jump_Land

## Drop and wide-arm landing (`drop-landing`)

- Seen at: 1.4 to 1.7 s, 16 to 16.2 s, 24.5 to 24.7 s, 55.6 to 55.9 s
- How sure: clear
- On screen: Falls to a lower level with both arms spread for balance and sinks deep into the knees on contact.
- Phases: fall, arms out, compress, rise into run
- Why it works: Landing depth shows fall height. The short crouch is feedback; it must not stop the player.
- Player input: None, or hold forward to keep speed.
- Starts when: Touching ground after a fall of roughly 1.5 m or more.
- Leads to: Sprint, Slide under an overhang
- Starting values (tune by play): hard_landing_height_m = 2.4, speed_kept = 0.85, crouch_time_s = 0.18
- Camera: A small downward dip on impact.
- Clips: Letadev parkour skill and kit (MIT code, CC0 clips; free): Jump_Land, Roll_RM
- Clips: Universal Animation Library 2 (CC0; part free, rest paid): Jump_Land, NinjaJump_Land

## Leap onto a wall (`leap-to-wall`)

- Seen at: 2.9 to 3.2 s, 12 to 12.6 s, 18.6 to 19.1 s, 21.3 to 21.7 s
- How sure: likely
- On screen: A jump angled toward a wall, lead arm reaching, body already tilting to match the surface.
- Phases: take-off, reach, first foot contact
- Why it works: The bridge into a wall run. The body commits before contact so the catch never looks like a snap.
- Player input: Jump while running near a wall.
- Starts when: Wall within about a metre, approach angle shallow, speed above a minimum.
- Leads to: Side wall run, Run up a wall, then kick off and turn
- Starting values (tune by play): wall_detect_m = 1.0, max_approach_deg = 50, min_speed_ms = 5
- Camera: Begins rolling away from the wall before contact.
- Clips: Letadev parkour skill and kit (MIT code, CC0 clips; free): NinjaJump_Start, NinjaJump_Idle_Loop
- Clips: Universal Animation Library 2 (CC0; part free, rest paid): NinjaJump_Start, WallRun_Jump_L, WallRun_Jump_R

## Side wall run (`wall-run-side`)

- Seen at: 3.1 to 3.6 s, 6.1 to 6.9 s, 22.1 to 22.6 s, 26.6 to 27.7 s, 38.1 to 39.6 s, 42.1 to 42.6 s
- How sure: clear
- On screen: Runs sideways along a vertical wall, body tilted off the surface, the arm nearest open air held out, camera rolled.
- Phases: attach, run, sag, exit
- Why it works: Borrowed height and time. Gravity is reduced, not switched off, so the run sags and forces a decision: jump off, flip out, or fall.
- Player input: Keep forward held; jump to leave.
- Starts when: Airborne beside a wall, moving along it above minimum speed.
- Leads to: Flip off the wall, Hand-plant flip over the wall, Leap onto a wall, Drop and wide-arm landing
- Starting values (tune by play): max_time_s = 1.6, gravity_scale = 0.25, camera_roll_deg = 12, grace_after_leaving_wall_s = 0.15
- Camera: Rolls away from the wall so the player can tell which side holds them.
- Clips: Universal Animation Library 2 (CC0; part free, rest paid): WallRun_L_Loop, WallRun_R_Loop
- Clips: Ewer22 Parkour Pack (commercial use allowed, no reselling the files; paid, 14.99 USD list): wall run clips (names not listed)

## Curved and banked wall run (`wall-run-curved`)

- Seen at: 4.6 to 5.6 s, 35.1 to 36.2 s, 41.6 to 41.9 s
- How sure: clear
- On screen: The same run carried around a curving or sloped surface without detaching.
- Phases: attach, follow the surface, exit
- Why it works: The character follows the surface normal each step, so the level designer can use curves as racing lines.
- Player input: Keep forward held.
- Starts when: Already wall running and the next surface normal changes only gradually.
- Leads to: Flip off the wall, Sprint
- Starting values (tune by play): max_normal_change_deg_per_m = 25, body_align_time_s = 0.12
- Camera: Follows the surface direction with smoothing so the view never jerks.
- Clips: Universal Animation Library 2 (CC0; part free, rest paid): WallRun_L_Loop, WallRun_R_Loop

## Flip off the wall (`wall-exit-flip`)

- Seen at: 4 to 4.3 s, 6.9 to 7.4 s, 11 to 11.2 s, 43 to 43.3 s, 49 to 49.3 s, 52.8 to 53.4 s
- How sure: clear
- On screen: Pushes away from the wall, goes fully upside down, lands on a platform and keeps running.
- Phases: push off, inverted, open, land
- Why it works: Style over the same physics as a wall jump. It rewards flow and marks the exit clearly for the player.
- Player input: Jump during a wall run.
- Starts when: Wall running with at least 0.7 s of air available before landing.
- Leads to: Low landing and recovery, Sprint
- Starting values (tune by play): push_off_ms = 4, min_air_time_s = 0.7, spin_deg = 360
- Camera: Keeps a steady horizon while the body spins; do not spin the camera with it.
- Clips: Universal Animation Library 2 (CC0; part free, rest paid): BackFlip, DoubleJump
- Clips: Ewer22 Parkour Pack (commercial use allowed, no reselling the files; paid, 14.99 USD list): flip clips (names not listed)
- Clips: CMU Motion Capture Library (custom: may ship in a product, raw data may not be resold; free, raw captures that need cleanup): subjects 49, 85, 87, 88, 90, 127 include flips and vaults

## Slide under an overhang (`slide-under`)

- Seen at: 13.9 to 14.5 s, 29.5 to 29.8 s, 45.4 to 45.9 s
- How sure: clear
- On screen: Drops from a sprint into a slide with one hand trailing, passes under a low ceiling, camera moves in close.
- Phases: drop hips, glide, rise
- Why it works: A height change that keeps speed. The collision capsule must shrink, and standing up must be blocked while something is overhead.
- Player input: Crouch while sprinting.
- Starts when: On ground above slide speed.
- Leads to: Spin or roll out of a slide, Sprint, Hurdle jump
- Starting values (tune by play): min_speed_ms = 6, max_time_s = 0.9, capsule_height_scale = 0.5, friction_ms2 = 3
- Camera: Pulls in and drops low so the ceiling does not clip the view.
- Clips: Letadev parkour skill and kit (MIT code, CC0 clips; free): Slide_Start, Slide_Loop, Slide_Exit
- Clips: Universal Animation Library 2 (CC0; part free, rest paid): Slide_Start, Slide_Loop, Slide_Exit

## Spin or roll out of a slide (`slide-exit-spin`)

- Seen at: 14.6 to 15 s
- How sure: likely
- On screen: The body turns over as it leaves the slide and comes up already running. Motion blur hides the exact rotation.
- Phases: push with the hand, turn, feet under
- Why it works: Covers the change from a low capsule to a running one with motion, so there is no visible stand-up pause.
- Player input: Jump near the end of a slide.
- Starts when: Slide ending with speed left and headroom above.
- Leads to: Sprint
- Starting values (tune by play): exit_speed_bonus = 1.05, duration_s = 0.4
- Camera: Eases back out to chase distance.
- Clips: Letadev parkour skill and kit (MIT code, CC0 clips; free): Slide_Exit, Roll_RM
- Clips: Universal Animation Library 2 (CC0; part free, rest paid): Slide_Exit, KipUp

## Run up a wall, then kick off and turn (`wall-climb-kick`)

- Seen at: 17 to 18.2 s
- How sure: clear
- On screen: Runs up a facing wall, hand reaching high, pushes off backward, twists in the air and lands low with a hand near the floor.
- Phases: plant, two rising steps, push off and twist, land low
- Why it works: Turns forward speed into height, then into a new direction. It lets a player reverse without stopping.
- Player input: Jump into a wall, then jump again.
- Starts when: Facing a wall within about 30 degrees of straight on.
- Leads to: Low landing and recovery, Ledge grab and climb up
- Starting values (tune by play): max_rise_m = 2.2, jump_window_s = 0.35, turn_deg = 180
- Camera: Tilts up during the climb and swings around after the kick.
- Clips: Universal Animation Library 2 (CC0; part free, rest paid): WallRun_Jump_L, Turn180_L
- Clips: Ewer22 Parkour Pack (commercial use allowed, no reselling the files; paid, 14.99 USD list): Wall Run Corner Up

## Hand-plant flip over the wall (`wall-top-flip`)

- Seen at: 33.5 to 34.2 s, 36.4 to 36.9 s
- How sure: clear
- On screen: From a wall run, plants a hand on the top edge and flips over to the far side, then runs on.
- Phases: hand on edge, hips over, inverted, land
- Why it works: Changes which side of a wall you are on without slowing. The hand contact is what makes it believable.
- Player input: Jump toward the wall top during a wall run.
- Starts when: Wall top within arm reach and clear ground behind it.
- Leads to: Sprint, Low landing and recovery
- Starting values (tune by play): max_edge_above_hip_m = 0.9, duration_s = 0.6, speed_kept = 0.9
- Camera: Rises to see over the wall before the body crosses it.
- Clips: Universal Animation Library 2 (CC0; part free, rest paid): SafetyVault, ClimbLedge
- Clips: Ewer22 Parkour Pack (commercial use allowed, no reselling the files; paid, 14.99 USD list): vault and flip clips (names not listed)

## Low landing and recovery (`landing-recover`)

- Seen at: 7.3 to 7.5 s, 18 to 18.3 s, 28 to 28.4 s, 30 to 30.4 s, 53.2 to 53.5 s
- How sure: likely
- On screen: Lands deep, sometimes with a hand toward the floor or a short roll, and pushes straight back into a sprint.
- Phases: contact, absorb, push out
- Why it works: The glue between tricks and running. A skill window here, such as pressing crouch on impact, can protect speed.
- Player input: Crouch on impact to roll (suggested).
- Starts when: Landing from a trick or a long fall.
- Leads to: Sprint, Slide under an overhang
- Starting values (tune by play): roll_window_s = 0.2, speed_kept_with_roll = 1.0, speed_kept_without = 0.6
- Camera: Dip and recover.
- Clips: Letadev parkour skill and kit (MIT code, CC0 clips; free): Roll_RM, NinjaJump_Land
- Clips: Universal Animation Library 2 (CC0; part free, rest paid): Roll, NinjaJump_Land

## Ledge grab and climb up (`ledge-grab-climb`)

- Seen at: not in the reel
- How sure: not in the reel
- On screen: Not seen. Listed because a missed wall needs a recovery.
- Phases: catch, hang, pull, stand
- Why it works: Forgiveness. A near miss becomes a save instead of a fall.
- Player input: Automatic on a near miss; forward to climb.
- Starts when: Hands within reach of a free ledge while falling.
- Leads to: Sprint
- Starting values (tune by play): grab_reach_m = 0.35
- Camera: Frames the ledge and the space above it.
- Clips: Letadev parkour skill and kit (MIT code, CC0 clips; free): ClimbUp_1m_RM
- Clips: Universal Animation Library 2 (CC0; part free, rest paid): ClimbLedge, ClimbUp_1m, ClimbUp_2m

## Wall jump chain (`wall-jump-chain`)

- Seen at: not in the reel
- How sure: not in the reel
- On screen: Not clearly seen. Jumping between two facing walls to gain height.
- Phases: attach, push, cross, attach
- Why it works: A rhythm challenge that trades precision for height.
- Player input: Jump on each contact.
- Starts when: Two walls 1.5 to 3 m apart.
- Leads to: Ledge grab and climb up
- Starting values (tune by play): same_wall_cooldown_s = 0.4
- Camera: Pulls out to show both walls.
- Clips: Ewer22 Parkour Pack (commercial use allowed, no reselling the files; paid, 14.99 USD list): Wall Zigzag Down

## One-hand speed vault (`speed-vault`)

- Seen at: not in the reel
- How sure: not in the reel
- On screen: Not clearly seen; the reel mostly jumps over low walls without touching them.
- Phases: last stride, hand, legs to the side, land
- Why it works: Faster and flatter than a jump for waist-high obstacles.
- Player input: Forward into a waist-high obstacle.
- Starts when: Obstacle 0.6 to 1.2 m high and thin.
- Leads to: Sprint
- Starting values (tune by play): speed_kept = 0.95
- Camera: Stays level.
- Clips: Universal Animation Library 2 (CC0; part free, rest paid): SafetyVault

## Start, stop and turn (`start-stop-turn`)

- Seen at: not in the reel
- How sure: not in the reel
- On screen: The reel never stops running. These are what make ordinary walking feel good.
- Phases: lean, first step, plant, settle
- Why it works: Weight. Without start, stop and turn clips a character feels like it slides.
- Player input: Press, release or reverse the stick.
- Starts when: Speed or direction changes sharply.
- Leads to: Sprint
- Starting values (tune by play): turn180_min_speed_ms = 4
- Camera: No special behaviour.
- Clips: Universal Animation Library 2 (CC0; part free, rest paid): Turn90_L, Turn90_R, Turn180_L, Turn180_R

## Bars, ziplines and ladders (`swing-zipline-ladder`)

- Seen at: not in the reel
- How sure: not in the reel
- On screen: Not seen. Common additions once the core set works.
- Phases: catch, travel, release
- Why it works: Scripted paths that give the player a short rest.
- Player input: Automatic catch, jump to release.
- Starts when: Touching a marked object.
- Leads to: Drop and wide-arm landing
- Starting values (tune by play): none set
- Camera: Side bias to show the path.
- Clips: Universal Animation Library 2 (CC0; part free, rest paid): Climb_Up_Loop, Climb_Down_Loop

## Clip sources

- [Letadev parkour skill and kit](https://github.com/Lahmacunbey1/Leta-gamedev): MIT code, CC0 clips; free; clip names read from the GLB file on 2026-12-27.
- [Universal Animation Library 2](https://quaternius.com/packs/universalanimationlibrary2.html): CC0; part free, rest paid; names from a third-party listing of libraries 1 and 2; which names are in the free part was not checked.
- [Ewer22 Parkour Pack](https://ewer22.itch.io/parkour-animation-pack): commercial use allowed, no reselling the files; paid, 14.99 USD list; store page read 2026-12-27; files not downloaded.
- [CMU Motion Capture Library](https://mocap.cs.cmu.edu/): custom: may ship in a product, raw data may not be resold; free, raw captures that need cleanup; as reported by the Leta guide.
