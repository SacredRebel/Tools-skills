---
name: multiplayer-for-a-web-game
title: Multiplayer for a real-time web game
description: Eight netcode ideas, the order to build them in, the tools for each, and a working reference lab.
status: documented
captured: 2026-12-27
---
# Multiplayer for a real-time web game

## Summary
"Make it multiplayer" is not a specification. A reel by ali.builds.things names eight parts of a real-time multiplayer game and shows each on two phones side by side, using a stop-and-go crowd game. This note explains the eight, adds what the reel leaves out, and points to a small original implementation you can run and break.

## When to use
- A game where two or more people share one live world over the internet
- Before choosing a multiplayer service or writing any networking code
- When players report lag, rubber-banding or "I had already stopped"

## The working system
1. **WebSocket**: keep one open connection per player so either side can send at any moment. It runs over TCP, so a lost packet delays the ones behind it; move to WebRTC data channels or WebTransport only if that hurts in testing.
2. **Authoritative server**: the server owns positions and verdicts. Clients send what they pressed, never where they are. Validate and rate-limit every message.
3. **Client-side prediction**: move your own character on the press, then replay unconfirmed inputs on top of each server answer (reconciliation). Both sides must share one step function.
4. **Interpolation**: draw other players slightly in the past, sliding between two server snapshots instead of jumping to each new one.
5. **Clock synchronization**: ping, keep the sample with the lowest round trip, and estimate server time, so timed events happen together everywhere.
6. **Lag compensation**: judge an action at the moment the player made it. Cap how far back the server will believe.
7. **Matchmaking**: put players into the open room, start when it is full or a timer ends, and decide what happens to an empty seat.
8. **Spectator mode**: eliminated and late players keep receiving the world but their inputs are ignored.

Try it: [the two-phone lab](../demos/multiplayer-lab/lab.html). Code and tests: [multiplayer-lab](../demos/multiplayer-lab/core.js).

## Which netcode model
| Game | Model | Start with |
|---|---|---|
| Turn-based, cards, quiz | Server holds state, no prediction | `socket-io` or `partykit` |
| Co-op or party with friends | Each player owns their character | `playroom-kit`, `trystero`, or `colyseus` |
| Competitive, or with strangers | Server-authoritative with prediction | `colyseus` (0.18 has prediction and lag compensation built in) |
| Fighting game, small deterministic sim | Rollback or lockstep | `netplayjs`, or `netfox` in Godot |

## What the reel leaves out
- **Reconnection**: phones lock and switch networks; hold the seat for a while.
- **Cheating**: rate limits, input checks, and never sending a client what it should not see.
- **Bandwidth**: send changes or small binary messages, and only what each player can see.
- **Hosting**: rooms live in one process; decide region, scaling, restarts and cost.
- **Testing**: add fake delay and jitter, and run bot clients, before real players.
- **Saving**: accounts, scores and match history belong in a database, not in the room.

## Agent instructions
1. Ask which engine, how many players per room, and whether strangers compete. Pick a row from the table.
2. Read the framework's own agent skill if it has one (`colyseus-agent-skill`, `spacetimedb`, `cloudflare-skills`), and check the installed version.
3. Build in the order of the working system. After each step, test with 250 ms of fake delay on two clients.
4. Never let a client send positions, health or results that the server accepts unchecked.
5. Follow [the add-multiplayer skill](../skills/02_add-multiplayer/SKILL.md). Ask before installing anything or creating paid accounts.

## Tools
- `colyseus` and `colyseus-agent-skill` for an authoritative Node.js server.
- `partykit`, `cloudflare-skills`, `rivet` and `spacetimedb` for other places to keep a room.
- `websockets-ws`, `uwebsockets-js`, `socket-io` and `geckos-io` for transport.
- `geckos-snapshot-interpolation` for interpolation only.
- `xyloforge-claude-game-skills` and `playableintelligence-game-creator` for agent guides.
- `heroiclabs-nakama`, `photon-engine` and `playroom-kit` for accounts, matchmaking or hosted rooms.
- `mirror-networking`, `fishnet`, `unity-netcode-gameobjects` and `netfox` for Unity or Godot.
- `edgegap`, `agones` and `open-match` when you outgrow one server.
- `gambetta-fast-paced-multiplayer`, `gaffer-on-games-networking`, `valve-source-multiplayer-networking` and `game-networking-resources` to learn.

## Claims
| Claim | Verdict | Why |
|---|---|---|
| "Make it multiplayer" leaves the hard parts to luck | partly | A vague request leaves the model to choose; a good agent skill or template can still choose well. |
| Eight words tell an AI exactly what to build | partly | They name the core of real-time netcode but omit reconnection, anti-cheat, hosting, bandwidth and persistence. |
| The server is a referee nobody can talk to | partly | Clients do talk to it; it is safe only if it checks what they say. |
| Lag compensation goes back to when you really stopped | sound | Matches Valve's and Gambetta's descriptions; the rewind must be capped. |
| The game was made with Opus 5.6 and Blender | unverifiable | The creator's statement; no code or files were seen. |

## Not seen
- The eight prompts, code and game are sent only to people who comment FREEZE; none were collected.
- Audio was not transcribed; the reading is from the caption and frames sampled about every second.
- The lab code, the table, "What the reel leaves out" and the agent instructions are ours.
- Hathora, often named in older guides, shut down its game hosting in May 2026.

## Check
Two clients with 250 ms delay and jitter: your own movement is immediate, the other player moves smoothly, both agree once you stop, a client cannot set its position, and a stop made in time is honoured. `node --test test.mjs` in the lab passes all ten tests.

## Sources
- [The reel](https://www.instagram.com/reel/DhdCwL4TEg4/) by ali.builds.things
- [Fast-Paced Multiplayer](https://www.gabrielgambetta.com/client-server-game-architecture.html) by Gabriel Gambetta
- [Source Multiplayer Networking](https://developer.valvesoftware.com/wiki/Source_Multiplayer_Networking), Valve
- [Game networking](https://gafferongames.com/post/what_every_programmer_needs_to_know_about_game_networking/) by Glenn Fiedler
- [Colyseus netcode docs](https://docs.colyseus.io/netcode)
- [Hathora migration notice](https://docs.edgegap.com/docs/tools-and-integrations/switch-from-hathora), Edgegap
