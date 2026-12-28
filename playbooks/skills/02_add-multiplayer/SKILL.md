---
name: add-multiplayer
description: Add real-time multiplayer to a game with a server-authoritative design, built and tested one netcode layer at a time.
status: skill
captured: 2026-12-27
---
# Add multiplayer to a game

## Inputs
- The game's repository, engine, players per room, and whether strangers compete
- [Multiplayer for a real-time web game](../../notes/multiplayer-for-a-web-game.md)
- [Reference core](../../demos/multiplayer-lab/core.js) and its [tests](../../demos/multiplayer-lab/test.mjs)

## Process
1. **Choose the model** from the note's table and say why in one paragraph. Get the owner's yes before installing a framework or opening a paid service.
2. **Separate the simulation**: put movement and rules in a step function with no drawing or input code, shared by server and client.
3. **Server first**: fixed tick, inputs only, validated and rate-limited. Two clients must see each other.
4. **Clock sync, then prediction with reconciliation, then interpolation.** Test each with 250 ms delay plus jitter before the next.
5. **Lag compensation** only for timing or aiming verdicts, with a written maximum rewind.
6. **Rooms**: matchmaking, spectators, reconnection, and cleanup of empty rooms.
7. **Deploy** only when asked; state the monthly cost and region first.

## Outputs
A server entry point, shared simulation, client networking module, automated tests with fake latency, and a short README with the run command.

## Check
Tests show: a client cannot set its position; your character moves before the server answers; both sides agree after stopping; other players move smoothly; a late stop inside the window is honoured and outside it is not. Then two real phones on different networks.

## Related tools
- `colyseus-agent-skill` for Colyseus APIs.
- `cloudflare-skills` for Durable Objects rooms.
- `xyloforge-claude-game-skills` for choosing a model and testing with lag.
