# 3. Combate: golpes que se sienten y remates

[English](../en/03-combat.md) · [Todos los tutoriales](../../LEEME.md#tutoriales)

> Ejecuta las órdenes desde la carpeta `ai-game-studio-skills`, en una terminal nueva y con las [herramientas](../../LEEME.md#herramientas-para-los-tutoriales) instaladas.

![Una campana cae en un remate](../../gallery/rpg-in-development/09.webp)

Un golpe no es un efecto. Son muchos pequeños en el orden correcto, dentro de un tercio de segundo.

**Pruébalo.** Apaga cada uno y nota lo que falta:

```bash
python3 -m http.server 8000 --directory examples/hit-feel
# abre http://localhost:8000 y pulsa Ctrl+C aquí cuando termines
```

![El mismo golpe dos veces sin efectos, dos con ellos y después un remate](../img/hit-feel.gif)

Es [un solo HTML](../../examples/hit-feel/index.html) y un dibujo, sin librerías. Los números que vas a querer cambiar están juntos arriba, en `T`.

## El orden

| Momento | Qué pasa | Empieza por |
|---|---|---|
| Carga | El cuerpo va hacia el otro lado | 160 ms el jugador, 250 a 750 ms los enemigos |
| Golpe | Uno o dos dibujos, muy rápidos | 50 ms |
| Contacto | Todo se para | 30–40 ms flojo, 65 fuerte, 110–150 remate |
| | El enemigo se pone blanco | 50 ms |
| | Se aplasta y recupera la forma | 80–110 ms |
| | Chispas, alejándose del golpe | 8 flojo, 18–24 fuerte, 60 remate |
| | El número salta y luego sube | de 1,3× o 1,5× a 1× en 120 ms |
| Después | El enemigo resbala y se frena | 120–280 px/s, ×0,85 por fotograma |
| | La cámara tiembla y se calma | 200–260 ms |

Son los puntos de partida que usamos. Salen de desarrolladores que publican sus números y de nuestras pruebas. Ajústalos con tus dibujos en pantalla.

## Las tres reglas que más hicieron

**Para el mundo, no la cámara.** En la pausa del golpe congela personajes y partículas, pero deja que siga el temblor. Si se congela todo, parece un tirón.

```js
if (freeze > 0) { freeze -= ms; return; }   // el temblor ya se ha actualizado antes de esta línea
```

**Eleva el temblor al cuadrado.** Guarda un valor `trauma` de 0 a 1, deja que baje y mueve la cámara según `trauma * trauma`. Los golpes flojos casi no la mueven. Los fuertes sí.

**Con mucha gente, menos.** Con cuarenta enemigos en pantalla, parar 65 ms en cada golpe es injugable. En nuestro juego de supervivencia, los golpes y las muertes normales paran de 3 a 6 ms, con 95 ms como mínimo entre una pausa y la siguiente. Los críticos (13 ms) y los jefes (65 ms) se saltan esa espera, porque son raros.

## Remates

Un remate es una película diminuta. El nuestro dura unos tres segundos:

![Los ojos](../../gallery/rpg-in-development/06.webp)
![Las manos en la soga](../../gallery/rpg-in-development/07.webp)
![Llega la campana](../../gallery/rpg-in-development/08.webp)
![La imagen se rompe](../../gallery/rpg-in-development/10.webp)

1. **Silencio.** Baja la música y se oscurece el fondo. Deja una décima de segundo sin nada.
2. **Primer plano.** Ojos, mano, arma. Dice quién lo hace.
3. **Un solo color detrás.** La figura se lee al momento.
4. **El golpe.** La pausa más larga del combate, y solo una.
5. **La vuelta.** Enseña al enemigo y el resultado, y devuelve el control pronto.

Guarda la versión larga para momentos especiales y deja que se pueda saltar.

## Justo y cómodo

- El ataque de un enemigo necesita aviso. Nunca bajamos de 200 ms.
- Respeta `prefers-reduced-motion`. El ejemplo apaga el temblor y los destellos a esos jugadores.
- No más de tres destellos en un segundo.
- Pon un control para el temblor.

Pídele a tu agente: *«Usa `/team-combat` para el ataque básico. Copia el orden y los números de ../ai-game-studio-skills/docs/es/03-combate.md y enséñame una captura cada 50 ms»*. Esa ruta vale si tu juego está al lado de este repositorio.

Siguiente: [música y sonido](04-musica-y-sonido.md)
