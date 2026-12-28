# multiplayer-lab

An original, small stop-and-go game showing eight netcode ideas. See [the playbook](../../notes/multiplayer-for-a-web-game.md).

| File | What it is |
|---|---|
| [core.js](core.js) | Room, Lobby, Client and a fake network; runs in Node and the browser |
| [lab.html](lab.html) | Two phones and a referee in one page, with delay sliders and feature switches |
| [server.mjs](server.mjs) + [play.html](play.html) | The real network version |
| [test.mjs](test.mjs) | Ten tests with simulated delay |

Run the tests with `node --test test.mjs` (no install needed). Play over a network with `npm install && npm start`, then open port 2567.

Not production-ready: no reconnection, accounts, saving, skill matching or TLS, and messages are JSON. Lag compensation trusts a player's timestamp within 300 ms, so a modified client can use that much.
