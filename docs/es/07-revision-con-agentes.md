# 7. Revisión con agentes jugadores y críticos

[English](../en/07-agent-review.md) · [Todos los tutoriales](../../LEEME.md#tutoriales)

> Ejecuta las órdenes desde la carpeta `ai-game-studio-skills`, en una terminal nueva y con las [herramientas](../../LEEME.md#herramientas-para-los-tutoriales) instaladas.

Al agente que ha hecho el juego le parece buenísimo. Pregunta a otro.

Usamos tres filtros. Cada uno es más barato que el siguiente, así que van en este orden.

## 1. Un programa

¿Se abre, responde y no da errores en una pantalla de móvil? Para eso no hace falta IA. En una terminal, sirve la carpeta donde está el `index.html`. Aquí, nuestro laboratorio de golpes:

```bash
python3 -m http.server 8000 --directory examples/hit-feel     # Ctrl+C para pararlo
```

En otra, también desde `ai-game-studio-skills`:

```bash
cd examples/playtest
npm install
node smoke.mjs http://localhost:8000/ shots
```

```text
360x740: ok
390x844: ok
1280x720: ok
```

[smoke.mjs](../../examples/playtest/smoke.mjs) toca al azar, guarda capturas y falla si hay errores en la página, archivos que faltan o desplazamiento lateral. Usa tu Chrome. Si no lo encuentra: `CHROME=/ruta/a/chrome node smoke.mjs …`.

## 2. Jugadores

Varios agentes, cada uno con su manera de jugar. No han visto el código ni el plan. Dales esto:

```text
Eres un jugador, no un programador. No leas el código.
Quién eres: <elige: impaciente, 20 segundos de paciencia, un pulgar /
             cuidadosa, lo lee todo, busca probabilidades injustas /
             intenta romperlo: gira el móvil, toca muy rápido, pierde la conexión>
Abre <url> en una pantalla de 390x844 y juega cinco minutos. Haz una captura a 1, 5, 15, 30 y 60 s.
Dime, con el segundo y la captura:
1. ¿Qué creías que había que hacer? ¿Cuándo lo supiste?
2. El mejor momento y el más aburrido.
3. Cada fallo, con los pasos para repetirlo.
4. ¿Jugarías otra vez? Sí o no, y una razón.
No propongas cosas nuevas. Si no lo has visto, dilo.
```

Un agente mira capturas, no una imagen en movimiento. Encuentra bien botones tapados, letra pequeña y pasos rotos. No sabe decir si un salto da gusto. Para eso hace falta una persona con un móvil.

## 3. El crítico

Otro agente recibe los informes de los jugadores y las capturas, y puede decir que no.

```text
Tú decides si esto sale. No lo has hecho tú.
Pon de 0 a 10: se entiende en 5 segundos, da gusto, parece acabado, apetece otra partida.
En cada nota, señala una captura. Sin prueba, la nota es 0.
Lo que baje de 8 vuelve con UN cambio concreto.
Lista de cinco problemas como mucho, el peor primero. Di qué no has podido comprobar.
```

## La ronda

```text
construir → programa → 3 jugadores → crítico → arreglar solo lo que falla → repetir
```

- **Cada constructor tiene sus archivos.** Dos agentes en el mismo archivo se pisan el trabajo.
- **Dos o tres rondas.** Después, que juegue una persona.
- **Ojos nuevos.** Jugadores distintos en cada ronda. Los de antes ya saben dónde está el botón.
- **Arregla la causa.** Si tres jugadores no ven el botón, está mal puesto. No añadas un tutorial.

[multi-agent-game-build.example.js](../../workflows/multi-agent-game-build.example.js) lo junta todo en una plantilla: cuatro constructores con archivos separados, tres jugadores, un crítico, dos rondas y entrega. Arriba explica cómo se usa. Es una versión corta de la que usamos en Marea Chispa, y esta versión corta no se ha ejecutado de principio a fin.

Un jugador con Codex, que solo puede escribir en la carpeta actual:

```bash
codex exec -s workspace-write "$(cat jugador.txt)" </dev/null
```

Sin `</dev/null` se puede quedar esperando para siempre.

Con el estudio: `/playtest-report`, `/balance-check`, `/team-polish`.

Siguiente: [revisar un guion y sus diálogos](08-revision-de-guion.md)
