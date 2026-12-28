// Real network version. Run: npm install && npm start, then open http://<this-computer>:2567 on two phones.
import http from 'node:http';
import { readFile } from 'node:fs/promises';
import { randomUUID } from 'node:crypto';
import { WebSocketServer } from 'ws';
import { Lobby, CFG } from './core.js';

const files = { '/': ['play.html', 'text/html'], '/core.js': ['core.js', 'text/javascript'], '/draw.js': ['draw.js', 'text/javascript'] };
const web = http.createServer(async (req, res) => {
  const f = files[req.url];
  if (!f) return res.writeHead(404).end();
  res.writeHead(200, { 'content-type': f[1] }).end(await readFile(new URL(f[0], import.meta.url)));
});
const lobby = new Lobby();
const now = () => Math.round(performance.now());
new WebSocketServer({ server: web, maxPayload: 256 }).on('connection', ws => {
  const id = randomUUID();
  const room = lobby.join(id, now(), m => ws.readyState === ws.OPEN && ws.send(JSON.stringify(m)));
  let count = 0; const limit = setInterval(() => (count = 0), 1000);
  ws.on('message', data => {
    if (++count > 60) return ws.close(1008, 'too many messages');
    try { room.receive(id, JSON.parse(data) ?? {}, now()); } catch { ws.close(1003, 'bad message'); }
  });
  ws.on('error', () => {});
  ws.on('close', () => { clearInterval(limit); room.leave(id); });
});
setInterval(() => lobby.tick(now()), CFG.TICK);
web.listen(process.env.PORT || 2567, () => console.log(`Listening on port ${web.address().port}`));
