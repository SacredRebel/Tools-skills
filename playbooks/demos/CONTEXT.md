# playbooks/demos/ - working showcases built from a playbook

## Inputs
- A playbook in `../notes/` whose working system has been agreed

## Process
- One self-contained HTML figure per system, following [anatomy of a working system](../notes/anatomy-of-a-working-system.md)
- Demo data only, labelled as such; no real customers; pages call no outside service except web fonts (the multiplayer server talks only to its own players)

## Outputs
- [no-show-board.html](no-show-board.html): the no-show system as a breaker panel
- [no-show-loop.mp4](no-show-loop.mp4): a 24-second recording of it for social posts and case studies
- [multiplayer-lab/](multiplayer-lab/README.md): netcode reference with a two-phone lab, a server and tests
- [npc-senses/](npc-senses/README.md): characters that notice, remember and pass on news, with tests

## Check
- Every path runs on a wide and a phone screen, with reduced motion, without errors
