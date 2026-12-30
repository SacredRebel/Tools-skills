import test from 'node:test';
import assert from 'node:assert/strict';
import { createMind, see, hear, think, remember, tell, attitude, interval } from './core.js';

const me = { x: 0, z: 0, yaw: 0 };
const run = (mind, target, seconds, world, noises) => {
  const events = [];
  for (let i = 0; i < seconds * 10; i++) events.push(...think(mind, me, [target], 0.1, world, noises));
  return events;
};

test('sees ahead, not behind, not through walls, worse in the dark', () => {
  const m = createMind('a');
  const front = see(m, me, { x: 0, z: 6 });
  assert.ok(front > 0.5);
  assert.equal(see(m, me, { x: 0, z: -6 }), 0);
  assert.equal(see(m, me, { x: 0, z: 6 }, { blocked: () => true }), 0);
  assert.ok(see(m, me, { x: 0, z: 6 }, { light: 0.3 }) < front);
});

test('walls muffle hearing', () => {
  const m = createMind('a'), noise = { x: 0, z: -4, reach: 10 };
  assert.ok(hear(m, me, noise, { walls: () => 1 }) < hear(m, me, noise));
});

test('notices gradually, then loses with a guess of where they went', () => {
  const m = createMind('a'), p = { id: 'p', x: -2, z: 8 };
  const events = [];
  for (let i = 0; i < 20; i++) { p.x += 0.2; events.push(...think(m, me, [p], 0.1)); }
  assert.deepEqual(events.map((e) => e.type), ['suspected', 'seen']);
  const [lost] = think(m, me, [p], 0.1, { blocked: () => true });
  assert.equal(lost.type, 'lost');
  assert.ok(lost.guess.x > lost.last.x);
  assert.ok(run(m, p, 10, { blocked: () => true }).some((e) => e.type === 'unaware'));
  assert.equal(run(m, p, 2).find((e) => e.type === 'seen').again, true);
});

test('a noise behind turns into suspicion', () => {
  const m = createMind('a'), p = { id: 'p', x: 0, z: -3 };
  const events = run(m, p, 0.5, {}, [{ by: 'p', x: 0, z: -3, reach: 10 }]);
  assert.equal(events[0].type, 'suspected');
});

test('news spreads, weakens, and follows what the person looks like', () => {
  const a = createMind('a'), b = createMind('b'), c = createMind('c');
  remember(a, 'p', 'broke the fence', -0.8, { hat: 'red' });
  assert.equal(tell(a, b), 1);
  assert.equal(tell(b, c), 1);
  assert.ok(Math.abs(attitude(c, 'p', { hat: 'red' })) < Math.abs(attitude(b, 'p', { hat: 'red' })));
  assert.equal(attitude(c, 'p', { hat: 'blue' }), 0);
  assert.equal(tell(c, a), 0);
});

test('far characters think less', () => {
  assert.ok(interval(5) < interval(30));
  assert.equal(interval(500), Infinity);
});
