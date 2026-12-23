// Tiny room relay: the host runs the game, guests send inputs, the server only checks and forwards.
// create {name} | join {code,name} | relay {d,to?} | ping    ->    hello {id,code} | room {...} | relay {from,d} | closed | err {e}
import { randomInt, randomUUID } from 'node:crypto';
import { createServer } from 'node:http';
import { fileURLToPath } from 'node:url';
import { WebSocketServer } from 'ws';

const MAX_PLAYERS = 4, MAX_ROOMS = 200, MAX_FRAME = 16 * 1024, RATE = 60, LETTERS = 'ABCDEFGHJKLMNPQRSTUVWXYZ';

export function start(port = 0) {
  const rooms = new Map();
  const send = (ws, m) => { if (ws.readyState === 1 && ws.bufferedAmount < 256 * 1024) ws.send(JSON.stringify(m)); };
  const name = s => String(s ?? '').normalize('NFKC').replace(/[^\p{L}\p{N} _-]/gu, '').trim().slice(0, 12) || 'Player';
  const code = () => { let c; do c = Array.from({ length: 4 }, () => LETTERS[randomInt(LETTERS.length)]).join(''); while (rooms.has(c)); return c; };
  const announce = r => r.players.forEach(p => send(p, { t: 'room', code: r.code, host: r.host.id, players: r.players.map(q => ({ id: q.id, name: q.name })) }));
  const enter = (ws, r, m) => { ws.id = randomUUID().slice(0, 8); ws.name = name(m.name); ws.room = r; r.players.push(ws); r.host ??= ws; send(ws, { t: 'hello', id: ws.id, code: r.code }); announce(r); };
  const leave = ws => {
    const r = ws.room; if (!r) return;
    ws.room = null; r.players = r.players.filter(p => p !== ws);
    if (ws !== r.host) return announce(r);
    r.players.forEach(p => { p.room = null; send(p, { t: 'closed' }); }); // the host held the game: the room ends
    rooms.delete(r.code);
  };
  const handlers = {
    create: (ws, m) => { if (ws.room) return; if (rooms.size >= MAX_ROOMS) return send(ws, { t: 'err', e: 'full' }); const r = { code: code(), host: null, players: [] }; rooms.set(r.code, r); enter(ws, r, m); },
    join: (ws, m) => { if (ws.room) return; const r = rooms.get(String(m.code ?? '').toUpperCase()); if (!r) return send(ws, { t: 'err', e: 'noroom' }); if (r.players.length >= MAX_PLAYERS) return send(ws, { t: 'err', e: 'full' }); enter(ws, r, m); },
    relay: (ws, m) => { const r = ws.room; if (!r) return; const to = ws === r.host ? r.players.filter(p => p !== ws && (!m.to || p.id === m.to)) : [r.host]; to.forEach(p => send(p, { t: 'relay', from: ws.id, d: m.d })); }, // "from" is written here, never trusted
    ping: ws => send(ws, { t: 'pong' }),
  };
  const http = createServer((_, res) => res.end('ok')), wss = new WebSocketServer({ server: http, maxPayload: MAX_FRAME });
  wss.on('connection', ws => {
    ws.tokens = RATE; ws.seen = Date.now(); ws.alive = true;
    ws.on('pong', () => { ws.alive = true; }); ws.on('error', () => ws.terminate()); ws.on('close', () => leave(ws));
    ws.on('message', raw => {
      const now = Date.now(); ws.tokens = Math.min(RATE, ws.tokens + (now - ws.seen) / 1000 * RATE); ws.seen = now;
      if (ws.tokens < 1) return; ws.tokens--;
      let m; try { m = JSON.parse(raw); } catch { return; }
      if (m && Object.hasOwn(handlers, m.t)) handlers[m.t](ws, m);
    });
  });
  const beat = setInterval(() => wss.clients.forEach(ws => { if (!ws.alive) return ws.terminate(); ws.alive = false; ws.ping(); }), 15000);
  return new Promise((ok, fail) => { wss.on('error', e => { clearInterval(beat); fail(e); }); http.listen(port, () => ok({ port: http.address().port, stop: () => { clearInterval(beat); wss.clients.forEach(c => c.terminate()); http.close(); } })); });
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const port = Number(process.env.PORT) || 8080;
  try { console.log('relay on port', (await start(port)).port); }
  catch (e) { console.error(e.code === 'EADDRINUSE' ? `Port ${port} is busy. Try another one: PORT=8090 npm start` : e); process.exit(1); }
}
