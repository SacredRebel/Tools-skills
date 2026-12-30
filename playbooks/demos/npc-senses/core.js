// Senses and memory for game characters. No dependencies; runs in a browser or on a server.
// Own design, written from the general stealth-game ideas of confidence, memory and witnesses.
export const DEFAULTS = {
  sight: 18, cone: 130, near: 2, hearing: 1, rise: 1.6, fade: 0.25,
  suspect: 0.15, detect: 0.45, forget: 60, predict: 1.5,
};

export const createMind = (id, opts = {}) => ({ id, o: { ...DEFAULTS, ...opts }, about: new Map(), facts: new Map() });

const clamp = (v) => Math.max(0, Math.min(1, v));

/** How strongly the eyes have the target right now, 0..1. `me.yaw` 0 looks along +z. */
export function see(mind, me, target, world = {}) {
  const o = mind.o, dx = target.x - me.x, dz = target.z - me.z, d = Math.hypot(dx, dz);
  if (d > o.sight) return 0;
  const off = d ? Math.acos(Math.max(-1, Math.min(1, (dx * Math.sin(me.yaw) + dz * Math.cos(me.yaw)) / d))) : 0;
  if (d > o.near && off > (o.cone / 2) * (Math.PI / 180)) return 0;
  if (world.blocked?.(me, target)) return 0;
  const closeness = 1 - (d / o.sight) ** 2;
  return clamp(closeness * (world.light ?? 1) * (target.crouched ? 0.5 : 1));
}

/** A noise is {x, z, reach (metres)}. Each wall between halves it. */
export function hear(mind, me, noise, world = {}) {
  const reach = noise.reach * mind.o.hearing, d = Math.hypot(noise.x - me.x, noise.z - me.z);
  if (!(reach > 0) || d >= reach) return 0;
  return clamp((1 - d / reach) * 0.5 ** (world.walls?.(me, noise) ?? 0));
}

const stateFor = (o, c, was) =>
  c >= o.detect ? 'seen' : was === 'seen' || was === 'lost' ? 'lost' : c >= o.suspect ? 'suspected' : 'unaware';

/** Advance one mind by dt seconds. Returns events: {type, who, ...}. */
export function think(mind, me, targets, dt, world = {}, noises = []) {
  const events = [], o = mind.o;
  for (const t of targets) {
    let b = mind.about.get(t.id);
    const eyes = see(mind, me, t, world);
    const ears = Math.max(0, ...noises.filter((n) => n.by === t.id).map((n) => hear(mind, me, n, world)));
    const signal = Math.max(eyes, ears);
    if (!b && signal === 0) continue;
    b ??= { confidence: 0, state: 'unaware', last: null, vx: 0, vz: 0, quiet: 0, met: 0 };
    mind.about.set(t.id, b);
    if (signal > 0) {
      if (eyes > 0 && b.last && b.quiet === 0 && dt > 0) { b.vx = (t.x - b.last.x) / dt; b.vz = (t.z - b.last.z) / dt; }
      const src = eyes >= ears ? t : noises.find((n) => n.by === t.id);
      b.last = { x: src.x, z: src.z };
      b.quiet = 0;
      b.confidence = clamp(b.confidence + signal * o.rise * dt);
    } else {
      b.quiet += dt;
      b.confidence = clamp(b.confidence - o.fade * dt);
    }
    // Losing someone is about having no signal, not about confidence having drained yet.
    const next = signal === 0 && b.state === 'seen' ? 'lost'
      : signal === 0 && b.state === 'lost' ? (b.confidence > 0 ? 'lost' : 'unaware')
      : stateFor(o, b.confidence, b.state);
    if (next !== b.state) {
      const event = { type: next, who: t.id };
      if (next === 'seen') { b.met += 1; event.again = b.met > 1; }
      if (next === 'lost') Object.assign(event, { last: b.last, guess: { x: b.last.x + b.vx * o.predict, z: b.last.z + b.vz * o.predict } });
      b.state = next;
      events.push(event);
    }
    if (b.state === 'unaware' && b.quiet > o.forget && b.met === 0) mind.about.delete(t.id);
  }
  return events;
}

/** Record something a character knows, for example remember(mind, 'p1', 'helped', 0.6, {hat: 'red'}). */
export function remember(mind, who, what, feeling, looks = {}, sure = 1) {
  mind.facts.set(`${who}:${what}`, { who, what, feeling: Math.max(-1, Math.min(1, feeling)), looks: { ...looks }, sure });
}

/** Pass news to a nearby friend. It arrives a little less certain each time, and never overwrites first-hand knowledge. */
export function tell(from, to, keep = 0.7) {
  let passed = 0;
  for (const [key, f] of from.facts) {
    const sure = f.sure * keep;
    if (sure < 0.2 || (to.facts.get(key)?.sure ?? 0) >= sure) continue;
    to.facts.set(key, { ...f, looks: { ...f.looks }, sure });
    passed += 1;
  }
  return passed;
}

/** Feeling towards someone, by name if seen before, otherwise by matching what was described. -1..1. */
export function attitude(mind, who, looks = {}) {
  let total = 0;
  for (const f of mind.facts.values()) {
    const keys = Object.keys(f.looks).filter((k) => k in looks);
    const matches = f.who === who && (!keys.length || keys.every((k) => f.looks[k] === looks[k]));
    if (matches) total += f.feeling * f.sure;
  }
  return Math.max(-1, Math.min(1, total));
}

/** Seconds between thoughts: near characters think often, far ones rarely, very far ones not at all. */
export const interval = (distance) => (distance < 15 ? 0.1 : distance < 40 ? 0.4 : distance < 90 ? 2 : Infinity);
