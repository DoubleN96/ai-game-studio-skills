# 11. El arte de un JRPG: un personaje y un lugar

[English](../en/11-jrpg-art.md) · [Todos los tutoriales](../../LEEME.md#tutoriales)

> Ejecuta las órdenes desde la carpeta `ai-game-studio-skills`, en una terminal nueva y con las [herramientas](../../LEEME.md#herramientas-para-los-tutoriales) instaladas.

![El valle, antes](../img/jrpg-valley-before.webp)
![Y después](../img/jrpg-valley-after.webp)

El mismo mapa y la misma gente. Han cambiado la paleta, las plantas y el ángulo de la cámara, de 30° a 18°. Todo sale de una decisión: qué tiene que hacerte sentir este sitio. Aquí está el recorrido entero, con imágenes de nuestro RPG en desarrollo, y también lo que sigue mal.

Skill: [`jrpg-art`](../../claude-code/skills/jrpg-art/SKILL.md), en inglés. En Claude Code: `/jrpg-art la campanera y su plaza`. En Codex: *«Usa gamestudio-jrpg-art para…»*. Sirve para personajes en píxel dentro de un mundo 3D, para 2D puro y, con menos reglas, para 3D.

## 1. Una frase y tres direcciones

*«Quiero quedarme en este pueblo, y algo no va bien».* Esa frase decide más que cualquier paleta.

Antes de dibujar, pide tres direcciones que nadie pueda confundir, con la misma escena en las tres. Si dos comparten luz y colores, tienes dos, no tres. Elige una y apunta a qué renuncias.

## 2. Las reglas que no se mueven

Una página. Estas son las nuestras:

| Regla | La nuestra |
|---|---|
| Píxel del dibujo | 32 por metro, en suelo, paredes y gente |
| Personaje | Unos 60 píxeles de alto |
| Cámara | 30° hacia abajo, 18° en los caminos. No gira |
| Ancho que se ve | 14 casillas en horizontal, 6 en vertical |
| Contorno | El tono más oscuro del material. No es negro |
| Tonos | De 3 a 5 por material |
| Color de cada protagonista | Azul, cobre, verde y granate. Los vecinos no los llevan en manchas grandes |

## 3. El personaje

Primero la [ficha](02-personajes-pixel.md#1-escribe-la-ficha) y la silueta en negro, del tutorial 2. Después, una referencia con cuatro vistas:

![Cuatro vistas de la campanera sobre verde: frente, tres cuartos, lado y espalda](../img/jrpg-reference.webp)

Esto es parte del texto real. La skill trae [las plantillas](../../claude-code/skills/jrpg-art/references/prompts.md):

```text
FOUR views of her standing in one row: front, three-quarter, side facing right, back.
Each figure exactly 60 pixels tall, head 16 pixels tall and 14 wide.
[...] Posture: weight on one leg, hip slightly tilted, one hand touching the rope, chin low, looking far away.
[...] uniform big square pixels, dark violet outline, 3 tones per material, big clean colour clusters,
no dithering, no anti-aliasing, no gradients, no stray pixels. Flat pure green #00FF00 background
```

Parece pixel art. Mídelo:

```bash
S=claude-code/skills/jrpg-art/scripts
python3 $S/check_art.py docs/img/jrpg-reference.webp@60,30,350,700
```

```text
docs/img/jrpg-reference.webp@60,30,350,700
  art pixel: 10.8 px (100%), in 10 of 15 tiles
  figure: 312x624, 138 colours that matter (28999 exact)
  at 48 px: 94% of the shape survives, 64% of the box is full
  LOOK too many colours: 138, and the limit is 48
No LOOK does not mean it is good. Not checked: anatomy, things that float, direction of the light, generic shapes, composition.
```

El píxel mide 10,8, que no es un número entero. Así que ella mide 58 píxeles de alto, no los 60 que pedimos. Y hay miles de colores donde el ojo ve veinte. Los números que van detrás de `@` son el recuadro de la primera figura.

Después de [recortar y reducir](02-personajes-pixel.md#4-convierte-la-lámina-en-sprites) con código, y de algo de trabajo a mano, esto es lo que entra en el juego:

![Ocho dibujos de su ataque](../img/jrpg-attack.webp)

```bash
python3 $S/check_art.py docs/img/jrpg-attack.webp@0,0,256,160
```

Tiene 23 colores que importan. El píxel mide 2 porque hemos ampliado la imagen para esta página.

Las tiras de andar del generador cambiaban de tamaño y de pie entre dibujos. Dejamos un solo tronco y movimos las piernas con código.

### Seis retratos

![Seis retratos de la campanera](../img/jrpg-portraits.webp)

Cada uno es algo que ella quiere, no una emoción. «Alarma» es *«mira si falta algo en tu cara, no en la suya»*. En uno de los seis entra una mano.

Fíjate en el lunar. Cambia de mejilla. Lo hemos visto al escribir esta página: [la imagen, en grande](../img/jrpg-mole.webp).

### En su sitio

| Antes | Después |
|---|---|
| ![Cuatro personajes de pie, todos igual](../img/jrpg-cast-before.webp) | ![Los mismos cuatro, cada uno con su postura y su forma](../img/jrpg-cast-after.webp) |

Solo cambian los cuatro de delante. Antes estaban todos con los brazos caídos. Ahora la postura dice quiénes son.

Detrás se ve un fallo nuestro: una vecina de azul y dos con verde, colores que habíamos reservado. Y los vecinos casi no llevan contorno. Parecen de otro juego.

## 4. El lugar

**Primero, en blanco.** La cámara de verdad, las sombras de verdad y cajas. Aquí se deciden el camino y el encuadre:

![La plaza hecha con cajas grises](../img/jrpg-square-1-grey.webp)

**Luego, los materiales.** Está bien hecha y no vive nadie:

![La plaza con piedra, madera y tejas](../img/jrpg-square-2-materials.webp)

**Luego, la vida.** Vecinos, fruta, plantas y una mesa con los platos puestos:

![La plaza con vecinos, banderines, plantas y comida](../img/jrpg-square-3-life.webp)

La heroína de estas tres es la antigua. La plaza se hizo antes.

**Un camino necesita horizonte.** Antes el trigo llegaba hasta el borde de arriba. Bajamos la cámara y pusimos lo que hay lejos:

| Antes | Después |
|---|---|
| ![Trigo hasta el borde](../img/jrpg-path-before.webp) | ![Cielo, casas y lomas detrás del trigo](../img/jrpg-path-after.webp) |

**Una paleta es una decisión de la historia.** El valle del principio era tierra sobre tierra. Es donde nuestros personajes se encuentran, así que guardamos el rosa para él. Las plantas siguen reglas, no coordenadas: las altas detrás del camino y ninguna delante del grupo. Si se mueve el camino, se mueven ellas. La nube blanca es un personaje, pero es lo más claro de la imagen: el ojo va a ella antes que a la heroína, y tapa a la criatura de detrás. Sin arreglar.

**En vertical es otra composición.** El mismo sitio, a la misma hora:

![El valle en un móvil en vertical](../img/jrpg-valley-upright.webp)

Media pantalla son copas. La mantis que espera a la izquierda en la imagen ancha aquí no sale.

## 5. El golpe

![La campanera golpea a una criatura al atardecer](../img/jrpg-hit.webp)

La línea más larga de su cuerpo señala a la criatura. Pero mira la maza: la cabeza está en el suelo y las chispas salen mucho más arriba. **El arma no toca donde brilla.** El centro del destello debe estar en la punta del arma. No está arreglado. Los tiempos, las pausas y el temblor están en el [tutorial 3](03-combate.md).

Míralo también en gris, o pregunta al programa. El recuadro va alrededor de ella:

```bash
python3 $S/check_art.py docs/img/jrpg-hit.webp --figure 430,218,125,195
```

```text
docs/img/jrpg-hit.webp
  art pixel: no grid found (drawn 1:1, or smooth), in 0 of 25 tiles
  against the background: light 10.4, colour 24.3
  LOOK merges with the background: light difference 10.4, under 12: only the colour separates it (24.3)
No LOOK does not mean it is good. Not checked: anatomy, things that float, direction of the light, generic shapes, composition.
```

Solo el azul la separa del campo. Eso no está resuelto.

También dice que no hay cuadrícula de píxeles, y tú la ves. La cámara está inclinada y la deforma, así que el programa no la encuentra. **Mide el tamaño del píxel en dibujos planos, no en una captura de un mundo 3D.**

## 6. Lo que cuesta

![El camino en calidad baja](../img/jrpg-path-low.webp)

Esto es calidad baja. Compárala con la de arriba: se pierden el desenfoque, algunas plantas y algunas sombras. El sitio y el camino son los mismos.

Vestir el valle lo llevó de 59 a 70 llamadas de dibujo y de 132.338 a 184.492 triángulos, en calidad media. Nuestros topes son 180 y 250.000. **No hemos comprobado si va fluido en un móvil corriente.** Un presupuesto no es una medida.

## 7. La hoja y los cinco jueces

```bash
python3 $S/sheet.py out/hoja.webp --wide docs/img/jrpg-valley-after.webp --tall docs/img/jrpg-valley-upright.webp \
  --figures docs/img/jrpg-attack.webp@0,0,256,160 docs/img/jrpg-attack.webp@1792,0,256,160 --height 120
```

Esta es la que hicimos con el reparto entero:

![Móvil en vertical y en horizontal, en color y en gris, y el reparto en negro y a tamaño real](../img/jrpg-judges-sheet.webp)

Mira un minuto las formas negras. Del aro de soga de la campanera queda medio, y parece un brazo en jarra: cuelga por delante del vestido. A la cocinera la dibujamos como un puchero con dos asas, y las asas no están. En color no lo habíamos notado.

La skill da esta hoja a [cinco jueces](../../claude-code/skills/jrpg-art/scripts/art_judges.js): figura, luz, lectura en el móvil, piezas que casan entre sí y originalidad. Eligen los problemas de una lista cerrada, para poder contar. Ocho veces «se confunde con el fondo» es una regla mala, no ocho fallos.

### La primera ronda de verdad

Un agente dibujó esta escena siguiendo la skill, solo con código. Arriba, la primera versión. Abajo, la corregida:

![Una farera con un bastón y un faro lejano sobre un rectángulo de niebla](../img/jrpg-test-before.webp)
![La misma escena: el farol cuelga de un gancho corto y el rectángulo ya no está](../img/jrpg-test-after.webp)

Dimos cada versión a cinco jueces distintos, sin decirles que había otra. Y otros cinco miraron nuestro RPG:

| Juez | Primera versión | Corregida | Nuestro RPG |
|---|---|---|---|
| Figura | 5,5 | 6,5 | 6,5 |
| Luz | 6 | 6,5 | 6,5 |
| Lectura en el móvil | 5 | 6 | 6 |
| Piezas que casan | 5,5 | 6,5 | 6 |
| Originalidad | 5,5 | 6,5 | 6,5 |

- **Vieron lo que el programa no ve.** En la primera versión, dos jueces señalaron el bastón, que la hace parecer un mago, y los que miraron el faro, el rectángulo de debajo. `check_art.py` no había avisado de nada.
- **También vieron lo que no arreglamos bien.** En vertical, el faro corregido sigue flotando en el cielo.
- **En nuestro RPG** encontraron cosas que ya sabíamos, como la nube, los vecinos y la maza. Y otras que no: en el ataque, la campanera pierde el pañuelo y la soga, y el viejo del cayado se parece demasiado a un mago muy conocido.
- **Ninguna nota llega a 7**, que para estos jueces es «se podría vender hoy».

Es una sola ronda, y los jueces son el mismo modelo de lenguaje. Medio punto puede ser ruido. No sabemos qué diría una persona.

## Lo que no hemos conseguido

- **Las siluetas de dos personajes** no conservan su mejor idea.
- **El lunar** cambia de mejilla en tres de los seis retratos.
- **El combate al atardecer y el valle de noche** no se leen bien en gris. De noche la diferencia de luz es de unos 7, y nuestro límite es 12.
- **El golpe:** las chispas no salen de donde toca la maza.
- **Los vecinos** llevan colores reservados y casi no tienen contorno.
- **La nube** se lleva la mirada en el valle y en el camino.
- **En el camino** ganamos horizonte, pero el personaje no destaca más que antes.
- **En vertical**, algunas calles siguen con [tejados encima del personaje](../img/jrpg-roofs.webp). Esa imagen es del 27 de diciembre.
- **Los pies** aún patinan un poco al andar.
- **Un móvil de verdad:** sin medir.
- Nuestros límites (48 colores, 12 de luz, 75 % para siluetas parecidas) salen de mirar nuestras propias imágenes. No son una norma.

Todos, con el motivo y el arreglo: [nuestros fallos](../../claude-code/skills/jrpg-art/references/failures.md). Por qué funcionan juegos conocidos, con fuentes: [doce principios](../../claude-code/skills/jrpg-art/references/principles.md). Los dos están en inglés.

Las imágenes son © Stratoma AI y no entran en la licencia MIT. Haz las tuyas.

Volver al [inicio](../../LEEME.md)
