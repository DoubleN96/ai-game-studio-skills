# 5. Multijugador con un relevo pequeño

[English](../en/05-multiplayer.md) · [Todos los tutoriales](../../LEEME.md#tutoriales)

> Ejecuta las órdenes desde la carpeta `ai-game-studio-skills`, en una terminal nueva y con las [herramientas](../../LEEME.md#herramientas-para-los-tutoriales) instaladas.

Dos amigos, un código de cuatro letras y a jugar. Para eso no hace falta un servidor que entienda tu juego. Basta con uno que pase mensajes.

```mermaid
flowchart LR
  A[Invitado] -- botones --> S[Relevo] -- botones --> H[Anfitrión: lleva el juego]
  H -- posiciones, puntos --> S -- posiciones, puntos --> A
```

Un jugador es el **anfitrión**. El juego de verdad corre en su navegador. Los invitados mandan lo que pulsan y dibujan lo que les dice el anfitrión. El relevo no sabe nada de enemigos ni de puntos.

## Ponlo en marcha

Necesitas Node 20 o posterior.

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

Si el 8080 está ocupado, usa otro puerto: `PORT=8090 npm start`. Cambia también el número en la dirección `ws://` de tu juego.

[server.js](../../examples/relay/server.js) no llega a 50 líneas y tiene una sola dependencia, `ws`.

## Conecta tu juego

```js
const ws = new WebSocket('ws://localhost:8080');      // wss:// en internet
const manda = m => ws.readyState === 1 && ws.send(JSON.stringify(m));
let yo, soyAnfitrion = false;

ws.onopen = () => manda(codigoDelAmigo ? { t: 'join', code: codigoDelAmigo, name } : { t: 'create', name });
ws.onmessage = e => {
  const m = JSON.parse(e.data);
  if (m.t === 'hello') { yo = m.id; ensenaCodigo(m.code); }
  if (m.t === 'room') soyAnfitrion = m.host === yo;
  if (m.t === 'relay') soyAnfitrion ? aplicaBotones(m.from, m.d) : aplicaEstado(m.d);
  if (m.t === 'closed') alMenu('El anfitrión se ha ido');
  if (m.t === 'err') ensenaError(m.e);                // noroom, full
};

setInterval(() => {                                   // 15 veces por segundo basta en casi todos los juegos
  if (yo) manda({ t: 'relay', d: soyAnfitrion ? estadoDelJuego() : misBotones() });
}, 66);
```

En los invitados, dibuja un poco en pasado, unos 100 ms, moviéndote con suavidad entre los dos últimos estados. Si dibujas cada estado según llega, todo va a saltos.

## No te fíes de los mensajes

- `from` lo escribe el relevo. Nadie puede hacerse pasar por otro.
- El anfitrión comprueba cada botón: ¿es un número, está dentro de lo normal?
- Los nombres se limpian en el servidor. En tu página, ponlos con `textContent`, nunca con `innerHTML`.
- Hay topes: tamaño de cada mensaje, mensajes por segundo, jugadores y salas.

El anfitrión puede hacer trampas. Entre amigos da igual. Si hay clasificación o premios, el juego tiene que correr en el servidor.

En un juego para niños pequeños, no mandes nombres ni texto libre. Nosotros usamos «Jugador 1» y «Jugador 2».

## Qué añade el nuestro

El nuestro creció a partir de esta idea. Te guarda el sitio 30 segundos si se corta la conexión y se salta posiciones viejas cuando un móvil va lento. En nuestra prueba, 50 salas llenas con 235 conexiones gastaron 78 MB de memoria y el 28 % de un núcleo, y llegaron todos los mensajes. Es una prueba en nuestra máquina, no una promesa para la tuya. El ejemplo pequeño de aquí no lo hemos medido con carga.

## Antes de abrirlo a la gente

Desde una página `https://` los navegadores exigen `wss://`, así que pon el relevo detrás de un proxy con certificado, como Caddy o nginx. Limita también ahí las conexiones de cada dirección: este ejemplo no lo hace.

Siguiente: [de web a APK](06-de-web-a-apk.md)
