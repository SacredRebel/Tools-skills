import test from 'node:test';
import assert from 'node:assert/strict';
import { Room, Lobby, Client, link, CFG } from './core.js';

function world({ latency = 120, lagComp = true, client = {}, seats = 1, seed = 7 } = {}) {
  const w = { now: 0, room: new Room({ lagComp, seats, seed, fillMs: 500 }), peers: [] };
  w.add = (id, ms = latency, options = client) => {
    let c;
    const down = link((m, t) => c.receive(m, t), () => ms);
    const up = link((m, t) => w.room.receive(id, m, t), () => ms);
    c = new Client(m => up.send(m, w.now), options);
    w.room.join(id, w.now, m => down.send(m, w.now));
    w.peers.push({ up, down });
    return c;
  };
  w.run = (ms, each) => {
    for (const end = w.now + ms; w.now < end; ) {
      w.now += 5;
      for (const p of w.peers) { p.up.pump(w.now); p.down.pump(w.now); }
      if (w.now % CFG.TICK === 0) w.room.tick(w.now);
      each?.();
    }
  };
  return w;
}
const ready = w => { const c = w.add('a'); c.ping(0); w.run(1600); return c; };
const me = (c, w) => c.view(w.now).players.find(p => p.me);
// Stop just before the guard turns, as the player sees it on a synced clock.
function stopJustInTime(w, c) {
  const start = w.room.startAt, first = w.room.schedule(0);
  c.press(true, w.now);
  w.run(start + first.to - 30 - w.now);
  c.press(false, w.now);
  w.run(900);
}

test('clock sync finds the server time', () => {
  const w = world(); const c = w.add('a'); c.offset = -5000; c.ping(w.now); w.run(400);
  assert.ok(Math.abs(c.serverNow(w.now) - w.now) <= 10);
});
test('server ignores a client that claims a position', () => {
  const w = world(); ready(w);
  w.room.receive('a', { type: 'input', seq: 99, move: false, t: w.now, x: 999 }, w.now); w.run(500);
  assert.equal(w.room.players.get('a').x, 0);
});
test('prediction moves you before the server answers', () => {
  const on = world(), off = world({ client: { predict: false } });
  const [a, b] = [ready(on), ready(off)];
  for (const [w, c] of [[on, a], [off, b]]) { c.press(true, w.now); w.run(100); }
  assert.ok(me(a, on).x > 5); assert.equal(me(b, off).x, 0);
});
test('predicted position agrees with the server after you stop', () => {
  const w = world(); const c = ready(w);
  c.press(true, w.now); w.run(400); c.press(false, w.now); w.run(1000);
  assert.ok(Math.abs(me(c, w).x - w.room.players.get('a').x) < 0.01);
});
test('lag compensation saves a stop made in time', () => {
  const w = world({ latency: 250 }); const c = ready(w); stopJustInTime(w, c);
  assert.equal(w.room.players.get('a').status, 'running');
});
test('without lag compensation the same stop is punished', () => {
  const w = world({ latency: 250, lagComp: false }); const c = ready(w); stopJustInTime(w, c);
  assert.equal(w.room.players.get('a').status, 'caught');
});
test('a faked old timestamp only rewinds within the window', () => {
  const w = world(); ready(w);
  w.room.receive('a', { type: 'input', seq: 1, move: true, t: -999999 }, w.now);
  assert.equal(w.room.players.get('a').queue[0].t, w.now - CFG.REWIND);
});
test('interpolation makes a friend move in small steps', () => {
  const biggest = interpolate => {
    const w = world({ seats: 2 }); const a = w.add('a', 120, { interpolate }), b = w.add('b');
    a.ping(0); b.ping(0); w.run(1600); b.press(true, w.now); w.run(700);
    let prev = null, max = 0;
    w.run(500, () => { const x = a.view(w.now).players.find(p => p.id === 'b').x; if (prev !== null) max = Math.max(max, x - prev); prev = x; });
    return max;
  };
  assert.ok(biggest(true) < 1); assert.ok(biggest(false) > 3);
});
test('matchmaking fills a room, then opens another', () => {
  const lobby = new Lobby({ seats: 2 }); const none = () => {};
  const rooms = ['a', 'b', 'c'].map(id => lobby.join(id, 0, none));
  assert.equal(rooms[0], rooms[1]); assert.notEqual(rooms[1], rooms[2]);
});
test('late joiners watch and cannot move', () => {
  const w = world(); ready(w); const late = w.add('b'); late.press(true, w.now); w.run(800);
  assert.equal(late.view(w.now).status, 'watching'); assert.equal(w.room.players.get('b').x, 0);
});
