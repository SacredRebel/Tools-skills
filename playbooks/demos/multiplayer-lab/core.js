// Netcode core: the same file runs on the server, in the browser and in the tests.
export const CFG = { STEP: 10, TICK: 50, SPEED: 0.08, INTERP: 100, REWIND: 300, GRACE: 150, FINISH: 1000, SEATS: 4, FILL_MS: 3000 };

export const stepX = (x, moving, ms) => Math.min(CFG.FINISH, x + (moving ? CFG.SPEED * ms : 0));

// Stop/go schedule. Times are server milliseconds; only the server knows the seed.
export function makeSchedule(seed) {
  const list = []; let s = seed >>> 0, t = 0;
  const rnd = () => (s = (s * 1664525 + 1013904223) >>> 0) / 4294967296;
  return at => {
    while (t <= at + 10000) {
      const go = 1500 + rnd() * 1500, watch = 1200 + rnd() * 800;
      list.push({ from: t, to: (t += go), watch: false }, { from: t, to: (t += watch), watch: true });
    }
    return list.find(p => at >= p.from && at < p.to) || list[0];
  };
}

// The authoritative room. Clients send what they are pressing, never where they are.
export class Room {
  constructor({ seed = 1, lagComp = true, seats = CFG.SEATS, fillMs = CFG.FILL_MS } = {}) {
    Object.assign(this, { lagComp, seats, fillMs, players: new Map(), sim: 0, startAt: null, openedAt: null });
    this.schedule = makeSchedule(seed);
  }
  join(id, now, send) {
    this.openedAt ??= now;
    const spectator = this.startAt !== null || this.racers().length >= this.seats;
    this.players.set(id, { id, send, x: 0, move: false, queue: [], seq: 0, ack: 0, lastT: 0, status: spectator ? 'watching' : 'running' });
    if (!spectator && this.racers().length === this.seats) this.start(now);
  }
  leave(id) { this.players.delete(id); }
  racers() { return [...this.players.values()].filter(p => p.status !== 'watching'); }
  start(now) { this.startAt = now + 1000; this.sim = this.startAt; }
  receive(id, msg, now) {
    const p = this.players.get(id);
    if (!p) return;
    if (msg.type === 'ping') return p.send({ type: 'pong', c: msg.c, s: now });
    if (msg.type !== 'input' || p.status !== 'running' || !Number.isInteger(msg.seq) || msg.seq <= p.seq) return;
    p.seq = msg.seq;
    // Lag compensation: believe the player's own timestamp, but only within a bounded window.
    const claimed = this.lagComp && Number.isFinite(msg.t) ? msg.t : now;
    p.lastT = Math.max(p.lastT, Math.min(now, Math.max(now - CFG.REWIND, claimed)));
    p.queue.push({ seq: msg.seq, move: msg.move === true, t: p.lastT });
  }
  tick(now) {
    if (this.startAt === null && this.openedAt !== null && this.racers().length && now - this.openedAt >= this.fillMs) this.start(now);
    if (this.startAt !== null) {
      // Judge the recent past, so inputs still in flight can arrive before the verdict.
      const until = now - (this.lagComp ? CFG.REWIND : 0);
      while (this.sim + CFG.STEP <= until) {
        const at = this.sim - this.startAt, phase = this.schedule(at);
        for (const p of this.players.values()) {
          while (p.queue.length && p.queue[0].t <= this.sim) { const i = p.queue.shift(); p.move = i.move; p.ack = i.seq; }
          if (p.status !== 'running') continue;
          if (phase.watch && p.move && at >= phase.from + CFG.GRACE) { p.status = 'caught'; p.move = false; continue; }
          p.x = stepX(p.x, p.move, CFG.STEP);
          if (p.x >= CFG.FINISH) p.status = 'finished';
        }
        this.sim += CFG.STEP;
      }
    }
    const at = this.startAt === null ? -1 : now - this.startAt;
    const snap = { type: 'snap', sim: this.sim, startAt: this.startAt, watch: at >= 0 && this.schedule(at).watch,
      players: [...this.players.values()].filter(p => p.status !== 'watching').map(p => ({ id: p.id, x: p.x, status: p.status, move: p.move })) };
    for (const p of this.players.values()) p.send({ ...snap, you: p.id, ack: p.ack, status: p.status });
  }
}

// Matchmaking: fill the open room first, open a new one when it has started.
export class Lobby {
  constructor(options = {}) { this.options = options; this.rooms = []; this.n = 0; }
  join(id, now, send) {
    let room = this.rooms.find(r => r.startAt === null);
    if (!room) this.rooms.push(room = new Room({ ...this.options, seed: (now + ++this.n) >>> 0 }));
    room.join(id, now, send);
    return room;
  }
  tick(now) {
    this.rooms = this.rooms.filter(r => r.players.size);
    for (const r of this.rooms) r.tick(now);
  }
}

// One player's view: clock sync, prediction with reconciliation, interpolation of everyone else.
export class Client {
  constructor(send, { predict = true, interpolate = true } = {}) {
    Object.assign(this, { send, predict, interpolate, offset: 0, bestRtt: Infinity, seq: 0, inputs: [], snaps: [] });
  }
  serverNow(now) { return now + this.offset; }
  ping(now) { this.send({ type: 'ping', c: now }); }
  press(move, now) {
    const i = { type: 'input', seq: ++this.seq, move, t: this.serverNow(now) };
    this.inputs.push(i); this.send(i);
  }
  receive(msg, now) {
    if (msg.type === 'pong') {
      const rtt = now - msg.c;
      if (rtt <= this.bestRtt) { this.bestRtt = rtt; this.offset = msg.s + rtt / 2 - now; }
      return;
    }
    // How old a snapshot is when it lands, on this device's own clock.
    const age = now - msg.sim;
    // Ignore snapshots from before the round starts, while server time stands still.
    if (msg.sim > (this.snaps.at(-1)?.sim ?? Infinity)) this.age = this.age === undefined ? age : this.age + (age - this.age) * 0.1;
    this.snaps.push(msg);
    while (this.snaps.length > 40) this.snaps.shift();
  }
  view(now) {
    const last = this.snaps.at(-1);
    if (!last) return { players: [], status: 'connecting', watch: false };
    const t = this.serverNow(now), back = now - (this.age ?? 0) - CFG.INTERP;
    let a = this.snaps[0], b = last;
    for (let i = 1; i < this.snaps.length; i++) if (this.snaps[i].sim >= back) { a = this.snaps[i - 1]; b = this.snaps[i]; break; }
    const k = this.interpolate && b.sim > a.sim ? Math.min(1, Math.max(0, (back - a.sim) / (b.sim - a.sim))) : 1;
    const players = last.players.map(p => {
      if (p.id === last.you) return { ...p, x: this.mine(p, last, t), me: true };
      if (!this.interpolate) return { ...p };
      const pa = a.players.find(q => q.id === p.id) ?? p, pb = b.players.find(q => q.id === p.id) ?? p;
      return { ...p, x: pa.x + (pb.x - pa.x) * k, status: pb.status };
    });
    return { players, status: last.status, watch: last.watch, startsIn: last.startAt === null ? null : last.startAt - t };
  }
  // Start from the server's answer, then replay the inputs it has not judged yet.
  mine(p, snap, t) {
    this.inputs = this.inputs.filter(i => i.seq > snap.ack);
    if (!this.predict || p.status !== 'running' || snap.startAt === null) return p.x;
    let x = p.x, move = p.move, at = Math.max(snap.sim, snap.startAt), n = 0;
    for (; at + CFG.STEP <= t; at += CFG.STEP) {
      while (n < this.inputs.length && this.inputs[n].t <= at) move = this.inputs[n++].move;
      x = stepX(x, move, CFG.STEP);
    }
    return x;
  }
}

// Test network: delay plus jitter, delivered in order like a WebSocket.
export function link(deliver, latency, jitter = 0, random = Math.random) {
  const queue = []; let last = 0;
  return {
    send(msg, now) { last = Math.max(last, now + latency() + random() * jitter); queue.push([last, structuredClone(msg)]); },
    pump(now) { while (queue.length && queue[0][0] <= now) deliver(queue.shift()[1], now); },
  };
}
