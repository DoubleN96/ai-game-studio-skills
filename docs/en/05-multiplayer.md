# 5. Multiplayer with a small relay

[Español](../es/05-multijugador.md) · [All tutorials](../../README.md#tutorials)

> Run the commands from the `ai-game-studio-skills` folder, in a new terminal, with the [tools](../../README.md#tools-for-the-tutorials) installed.

Two friends, a four-letter code, and they play. For that you do not need a server that understands your game. You need one that passes messages.

```mermaid
flowchart LR
  A[Guest] -- buttons --> S[Relay] -- buttons --> H[Host: runs the game]
  H -- positions, score --> S -- positions, score --> A
```

One player is the **host**. Their browser runs the real game. Guests send what they press and draw what the host tells them. The relay knows nothing about enemies or points.

## Run it

You need Node 20 or later.

```bash
cd examples/relay
npm install
npm test
npm start
```

```text
relay ok: rooms, names, forwarding, forged sender, bad input, host exit
relay on port 8080
```

If 8080 is busy, use another port: `PORT=8090 npm start`. Change the number in the `ws://` address of your game too.

[server.js](../../examples/relay/server.js) is under 50 lines and has one dependency, `ws`.

## Connect your game

```js
const ws = new WebSocket('ws://localhost:8080');      // wss:// on the internet
const send = m => ws.readyState === 1 && ws.send(JSON.stringify(m));
let me, isHost = false;

ws.onopen = () => send(codeFromFriend ? { t: 'join', code: codeFromFriend, name } : { t: 'create', name });
ws.onmessage = e => {
  const m = JSON.parse(e.data);
  if (m.t === 'hello') { me = m.id; showCode(m.code); }
  if (m.t === 'room') isHost = m.host === me;
  if (m.t === 'relay') isHost ? applyInput(m.from, m.d) : applyState(m.d);
  if (m.t === 'closed') backToMenu('The host has left');
  if (m.t === 'err') showError(m.e);                  // noroom, full
};

setInterval(() => {                                   // 15 times a second is enough for most games
  if (me) send({ t: 'relay', d: isHost ? gameState() : myButtons() });
}, 66);
```

Draw guests a little in the past, about 100 ms, moving smoothly between the last two states. If you draw each state as it arrives, everything jumps.

## Do not trust the messages

- The relay writes `from`. A player cannot pretend to be another.
- The host checks each input: is it a number, is it in range?
- Names are cleaned on the server. In your page, put them in with `textContent`, never `innerHTML`.
- There are limits: size of each message, messages per second, players, rooms.

The host can cheat. For a game with friends that is fine. For rankings or prizes, the game has to run on the server.

In a game for small children, do not send names or free text at all. We use "Player 1" and "Player 2".

## What ours adds

Ours grew from this idea. It keeps your seat for 30 seconds if the connection drops, and skips old positions when a phone is slow. In our test, 50 full rooms with 235 connections used 78 MB of memory and 28 % of one processor core, and every message arrived. That is a test on our machine, not a promise for yours. We have not measured the small example here under load.

## Before you open it to people

Browsers need `wss://` from an `https://` page, so put the relay behind a proxy with a certificate, such as Caddy or nginx. Also limit connections for each address there: this example does not.

Next: [from web to APK](06-web-to-apk.md)
