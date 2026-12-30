# npc-senses - characters that notice and remember

A small module with no dependencies: sight, hearing, confidence, losing someone with a guess of where they went, memory, news passing between friends, disguise by changed appearance, and a slower thinking rate for far characters. It draws nothing and moves nobody.

Run the tests: `node --test playbooks/demos/npc-senses/test.mjs`

```js
import { createMind, think, remember, tell, attitude, interval } from './core.js';
const mind = createMind('gardener');
// every interval(distance) seconds:
for (const e of think(mind, villager, players, dt, { blocked, walls, light }, noises)) {
  if (e.type === 'suspected') lookTowards(e.who);
  if (e.type === 'seen') greet(e.who, attitude(mind, e.who, looks), e.again);
  if (e.type === 'lost') glanceAt(e.guess);
}
```

Your game supplies `blocked`, `walls`, `light` and what the character does about each event. In multiplayer, run it on the server only. Tested in Node, not yet inside a game.
