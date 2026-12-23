import assert from 'node:assert/strict';
import { WebSocket } from 'ws';
import { start } from './server.js';

const server = await start();
const client = async () => {
  const ws = new WebSocket(`ws://127.0.0.1:${server.port}`), box = [];
  ws.on('message', m => box.push(JSON.parse(m))); await new Promise(r => ws.once('open', r));
  return { send: m => ws.send(typeof m === 'string' ? m : JSON.stringify(m)), close: () => ws.close(),
    next: async t => { for (let i = 0; i < 200; i++) { const k = box.findIndex(m => m.t === t); if (k >= 0) return box.splice(k, 1)[0]; await new Promise(r => setTimeout(r, 10)); } throw new Error('no answer: ' + t); }, box };
};
const host = await client(), a = await client(), b = await client();
host.send({ t: 'create', name: '<b>Ana</b>' });
const { code, id: hostId } = await host.next('hello');
assert.match(code, /^[A-Z]{4}$/);
assert.equal((await host.next('room')).players[0].name, 'bAnab', 'names are cleaned');
a.send({ t: 'join', code: 'ZZZZZ' }); assert.equal((await a.next('err')).e, 'noroom');
a.send({ t: 'join', code: code.toLowerCase(), name: 'Leo' }); const { id: aId } = await a.next('hello');
b.send({ t: 'join', code, name: 'Mia' }); await b.next('hello');
a.send({ t: 'relay', d: { jump: 1 }, from: 'forged' }); assert.deepEqual(await host.next('relay'), { t: 'relay', from: aId, d: { jump: 1 } });
host.send({ t: 'relay', to: aId, d: 'only you' }); assert.equal((await a.next('relay')).d, 'only you');
host.send({ t: 'relay', d: 'all' }); assert.equal((await b.next('relay')).d, 'all'); assert.equal((await a.next('relay')).from, hostId);
a.send('not json'); a.send({ t: 'constructor' }); a.send({ t: 'ping' }); await a.next('pong');
host.close(); await a.next('closed'); await b.next('closed');
server.stop(); console.log('relay ok: rooms, names, forwarding, forged sender, bad input, host exit');
