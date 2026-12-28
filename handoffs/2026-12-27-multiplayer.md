# Multiplayer tool list

For an agent adding multiplayer. Records are in [catalog/tools.json](../catalog/tools.json); all are `unverified-active`: read the code and license before installing. Start with the [playbook](../playbooks/notes/multiplayer-for-a-web-game.md) and [skill](../playbooks/skills/02_add-multiplayer/SKILL.md).

| id | Use it when | License |
|---|---|---|
| [colyseus](https://github.com/colyseus/colyseus) | Use for multiplayer web and indie games where you own the authoritative server instead of renting lock-in SaaS. | unknown |
| [colyseus-agent-skill](https://github.com/colyseus/skill) | Use when an agent is writing a Colyseus game, so it does not use outdated APIs. | MIT |
| [partykit](https://github.com/cloudflare/partykit) | Use when you want one server object per room without running your own machines. | ISC |
| [cloudflare-skills](https://github.com/cloudflare/skills) | Use when game rooms will run on Cloudflare Durable Objects. | Apache-2.0 |
| [rivet](https://github.com/rivet-dev/rivet) | Use when each match should be its own stateful actor you can self-host. | Apache-2.0 |
| [spacetimedb](https://github.com/clockworklabs/SpacetimeDB) | Use when game state should live in one database-server; read the license first. | BUSL-1.1 |
| [websockets-ws](https://github.com/websockets/ws) | Use when writing your own game protocol on Node.js. | MIT |
| [uwebsockets-js](https://github.com/uNetworking/uWebSockets.js) | Use when one server process must hold very many connections. | Apache-2.0 |
| [socket-io](https://github.com/socketio/socket.io) | Use for turn-based or casual games that need reconnection more than custom netcode. | MIT |
| [geckos-io](https://github.com/geckosio/geckos.io) | Use when lost packets should be skipped rather than delay later ones. | BSD-3-Clause |
| [geckos-snapshot-interpolation](https://github.com/geckosio/snapshot-interpolation) | Use when remote players stutter and you want ready-made interpolation. | BSD-3-Clause |
| [trystero](https://github.com/dmotz/trystero) | Use for serverless co-op among friends where cheating does not matter. | MIT |
| [peerjs](https://github.com/peers/peerjs) | Use for a simple two-player peer-to-peer prototype. | MIT |
| [netplayjs](https://github.com/rameshvarun/netplayjs) | Use when a small deterministic web game should use rollback. | ISC |
| [xyloforge-claude-game-skills](https://github.com/Xyloforge/claude-game-skills) | Use when an agent must pick a netcode model before building a co-op or versus web game. | MIT |
| [playableintelligence-game-creator](https://github.com/PlayableIntelligence/game-creator) | Use when a single-player browser game made with this kit needs rooms. | MIT |
| [heroiclabs-nakama](https://github.com/heroiclabs/nakama) | Use when you want a game backend with accounts, leaderboards, chat and matchmaking for gamified apps. | Apache-2.0 |
| [photon-engine](https://www.photonengine.com) | Use when multiplayer must work at scale quickly and managed infrastructure beats running your own servers. | unknown |
| [playroom-kit](https://docs.joinplayroom.com/) | Use for casual party games or prototypes; not when the server must enforce rules. | unknown |
| [mirror-networking](https://github.com/MirrorNetworking/Mirror) | Use for Unity multiplayer without per-user SaaS costs or lock-in. | unknown |
| [fishnet](https://github.com/FirstGearGames/FishNet) | Use when a Unity game wants a Mirror alternative with prediction features. | Apache-2.0 |
| [unity-netcode-gameobjects](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects) | Use for Unity games that stay with first-party networking. | Unity Companion License |
| [netfox](https://github.com/foxssake/netfox) | Use for Godot games that need prediction and rollback. | MIT |
| [gamenetworkingsockets](https://github.com/ValveSoftware/GameNetworkingSockets) | Use for native C++ games needing their own transport. | BSD-3-Clause |
| [edgegap](https://edgegap.com) | Use when dedicated servers need regional hosting without running a cluster. | unknown |
| [agones](https://github.com/googleforgames/agones) | Use when you run many dedicated server processes on a cluster. | Apache-2.0 |
| [open-match](https://github.com/googleforgames/open-match) | Use as a reference when designing skill-based matchmaking at scale. | Apache-2.0 |
| [gambetta-fast-paced-multiplayer](https://www.gabrielgambetta.com/client-server-game-architecture.html) | Read first, before writing any netcode. | unknown |
| [gaffer-on-games-networking](https://gafferongames.com/post/what_every_programmer_needs_to_know_about_game_networking/) | Read when choosing between lockstep, snapshots and state sync. | unknown |
| [valve-source-multiplayer-networking](https://developer.valvesoftware.com/wiki/Source_Multiplayer_Networking) | Read when tuning hit registration and interpolation delay. | unknown |
| [game-networking-resources](https://github.com/ThusSpokeNomad/GameNetworkingResources) | Use when a specific netcode problem needs deeper reading. | unknown |
| [livekit-livekit](https://github.com/livekit/livekit) | Use when your voice agents need low-latency audio transport you can self-host. | Apache-2.0 |

`livekit-livekit` is for voice chat between players.

## Not done
- The reel's prompts and code were not collected (comment-gated).
- No third-party tool was installed or run, except the `ws` package to test our own server.
- The lab was tested on one machine and in a desktop browser, not on two real phones.
- Which game this is for was not yet known.
