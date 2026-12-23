# Animar un dibujo con un esqueleto, y pedir dolor

Un dibujo hecho con IA, cortado en piezas, y un esqueleto en código que lo mueve. El generador de imágenes no anima nada: solo da las caras y las vistas que faltan.

## Primera versión

![Primera versión: ella gira con todo el cuerpo y el monstruo apenas reacciona](../img/animation-v1.gif)

El encargo era que el combo fuera fluido. Ella giraba bien. El monstruo recibía tres mazazos con la misma cara.

## Segunda versión

![Segunda versión: el monstruo se dobla, grita y se tambalea](../img/animation-v2.gif)

La corrección fue una frase: «Falta que el enemigo reaccione al dolor». De ahí salieron dos láminas nuevas y una tabla de reacciones:

| Golpe | Qué hace el monstruo |
|---|---|
| 1 | Ojos apretados, se dobla hacia el golpe, mano a la barriga |
| 2 | Boca abierta, giro completo, se tambalea |
| 3 | Aplastado, sale despedido, cae de rodillas y falla el primer intento de levantarse |

La reacción empieza en el mismo dibujo en que toca la maza. Los brazos y las ramas llegan un poco tarde, y cada golpe suelta paja.

## Los prompts, enteros

Los dos se enviaron a GPT con una imagen de referencia: el personaje ya aprobado. Van en inglés porque así se enviaron.

### El monstruo: dolor, mareo, agotamiento y espalda

```text
Expression and turn-around sheet of the straw scarecrow monster in the attached reference image. Exactly FOUR figures in one single row, left to right, wide green gaps, same monster, same size, same proportions, same straw body with a stitched pale patch on the belly, violet scarf, pale shoulder patches, twigs and spiky straw hair, arms on hips, legs in the same place in all four.
Figure 1: PAIN. Same front pose. Both eyes squeezed tightly shut into thick dark slanted creases ( > < ), brows crushed together over them, mouth WIDE OPEN in a howl: a big dark irregular hole in the straw with a few broken straw teeth, cheeks pushed up.
Figure 2: DAZED. Same front pose. One eye shut tight, the other half open with its small pupil looking away, mouth crooked and half open, brow lifted on one side.
Figure 3: EXHAUSTED. Same front pose. Heavy eyelids covering most of both eyes, brows sloping sadly outwards, mouth a drooping open line, panting.
Figure 4: BACK VIEW of the same monster: only straw on the head and back, no face, the violet scarf knotted behind, a sewn patch, the twigs growing from its back.
No blood, no tears, no wounds.
PIXEL FORMAT: true low-resolution game sprite enlarged, same chunky pixel art technique as the attached reference; every art pixel is one large uniform square, no smoothing, no blur, no dithering, no text, no numbers, no grid lines, no shadow, no effects, flat pure #00FF00 green background everywhere including inside holes. Each figure is about 66 art pixels wide and 99 art pixels tall. Wide landscape image.
```

### Ella: esfuerzo, grito y concentración

```text
Head sheet of the young woman in the attached reference image (all four figures are the same character). Only her HEAD, cut at the neck, no scarf, no body. A grid of 5 columns x 3 rows, wide green gaps, every head the same size, the same face, the same long black hair cut off just under the jaw.
Columns are the turn of the head, each exactly 45 degrees more: column 1 FRONT, column 2 THREE-QUARTER looking right, column 3 exact PROFILE looking right, column 4 THREE-QUARTER BACK (seen from behind her, only cheek edge and ear, looking away to the right), column 5 BACK.
Rows are the face. Row 1 EFFORT: brows down hard, eyes narrowed, clenched teeth showing. Row 2 SHOUT: brows down, eyes open and fierce, mouth wide open. Row 3 CONCENTRATION: calm lowered brows, steady narrowed eyes, lips closed and firm.
She is an adult woman, beautiful and determined.
PIXEL FORMAT: true low-resolution game sprite enlarged, same chunky pixel art technique as the attached reference, each head only about 15 art pixels wide and 15 art pixels tall; every art pixel is one large uniform square, no smoothing, no blur, no dithering, no text, no numbers, no grid lines, no shadow, flat pure #00FF00 green background everywhere. Wide landscape image.
```

## Qué cambió al pedirlo

- **De «fluido» a gestos concretos.** «Ojos apretados en dos pliegues oscuros y la boca abierta como un agujero en la paja» se puede dibujar. «Que le duela», no.
- **Todas las caras en una lámina.** Así salen del mismo tamaño y se pueden cambiar sin que la cabeza salte.
- **Lo que no debe cambiar, escrito.** Mismo cuerpo, misma pose, mismas piernas.
- **El tamaño en píxeles de verdad.** El generador se acerca, pero no obedece: después hay que ajustarlo con código.

## Con cuidado

Es una prueba con dos personajes. Un cuerpo de paja perdona mucho; uno con ropa y pelo cuesta bastante más. El código del esqueleto todavía no está en este repositorio.
