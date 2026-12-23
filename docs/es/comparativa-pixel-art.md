# Pixel art para un RPG: GPT, Gemini y código

![Las mismas piezas hechas con GPT, con Gemini y dibujadas por código](../img/pixel-art-gpt-gemini-codigo.png)

Prueba del 23/12/2026: dos enemigos, dos vecinos, un puesto de mercado, un suelo y una pared, hechos por tres vías a partir de la misma guía de arte.

| Vía | Herramienta | Lo mejor | Lo que falla |
|---|---|---|---|
| Gemini | Nano Banana 3, en Google Flow | Píxel limpio y regular, caras distintas, suelos y paredes tranquilos | No obedece al tamaño que le pides; al andar repite la misma pierna |
| GPT | Generador de imágenes de Codex | Poses con fuerza y mucho carácter | Más ruido en las texturas |
| Código | Sprites dibujados con Python | Control total de tamaño y paleta | Menos vida; solo dio tiempo a un enemigo |

**Con cuál nos quedamos hoy:** Gemini con Nano Banana 3 para el dibujo de partida. El código sigue haciendo falta para recortar, reducir la paleta, limpiar el contorno y animar.

## Lo que nos ha funcionado

- Describir primero la silueta y después los materiales. Si no se reconoce en negro y en pequeño, no vale.
- Fondo magenta plano (`#FF00FF`), sin suelo ni sombras, para recortar sin sufrir. Si algo del dibujo es rosa o morado, mejor verde (`#00FF00`). [Nuestro guion](02-personajes-pixel.md#4-convierte-la-lámina-en-sprites) corta los dos.
- Dar la paleta en hexadecimal y repartida por materiales.
- Para que varias figuras salgan al mismo tamaño, pedirlas juntas en una hoja y usar las anteriores como referencia.
- Llevar siempre el resultado a píxel real con código: lo que parece pixel art muchas veces no encaja en una rejilla.

## Con cuidado

Es una sola prueba con pocas piezas, y cada vía usó su propia indicación. Son dibujos sueltos, todavía sin la luz ni el movimiento del juego.
