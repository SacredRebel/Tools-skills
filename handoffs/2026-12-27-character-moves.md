# Handoff: character movement database (2026-12-27)

For any agent working on character movement, Lemuria included.

## What is here
- [Move lab](../playbooks/movement-db/index.html): 17 moves, 12 of them seen in the reference reel, with timestamps, theory, starting values, sketches and clip sources. Data: `playbooks/movement-db/moves.json`.
- [Playbook](../playbooks/notes/parkour-movement-tachyon-flow.md): the movement theory and agent instructions.
- [Add-a-move skill](../playbooks/skills/03_add-a-move/SKILL.md) for the next video.
- 11 catalog entries: `leta-gamedev`, `virtuanista-parkour-template`, `starknightt-parapet`, `dragon-fish-parkour-game`, `godot-noshot-controller`, `ewer22-parkour-animation-pack`, `quaternius-universal-animation-library`, `cinevva-animation-library`, `100style-dataset`, `bandai-namco-motion-dataset`, `ubisoft-lafan1`.

## What to know before using it
- The free CC0 parkour file in Leta's repository has no wall run clip. Its listed moves: sprint, jump, roll, climb up 1 m, slide, ninja jump.
- Wall run clip names appear in the Quaternius libraries and the paid Ewer22 pack. Whether Quaternius's free part includes them was not checked.
- Bandai Namco and LAFAN1 data may not be used commercially.
- Poses and starting values are suggestions, not data from the game. Nothing was installed or run from the new catalog entries.
- This builds on [the Lemuria movement standard](../workflows/character-movement-standard.md); it does not change it. Research comes before game code there.
