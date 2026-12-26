# 9. De Blender a Unreal con un agente

[English](../en/09-blender-to-unreal.md) · [Todos los tutoriales](../../LEEME.md#tutoriales)

> Ejecuta las órdenes desde la carpeta `ai-game-studio-skills`. Necesitas [Blender](https://www.blender.org/download/) 4.2 o posterior. Para la última parte, Unreal Engine 5.

Estamos haciendo un juego en un portátil: RTX 4070 de 8 GB y 16 GB de memoria. Claude Code escribe guiones, Blender los ejecuta sin ventana y Unreal recibe el resultado. Este es el primer día, con las cifras y los errores.

| Antes | Después |
|---|---|
| ![Una calle con dos casas sencillas, hierba oscura y rala y el suelo pelado](../img/unreal-street-before.webp) | ![Una calle con una relojería, muros de piedra, tejas, una fuente y adoquines](../img/unreal-street-after.webp) |

El mismo motor y la misma máquina. Estas dos son fotogramas del juego en marcha, sin retocar. Nuestras primeras fotos eran mucho más claras, y eran falsas. En el apartado 3 contamos cómo lo descubrimos.

## 1. Haz una pieza

Un banco de piedra, desde cero. El [guion](../../examples/blender-prop/make_bench.py) lo modela, hornea la piedra en dos texturas y lo exporta. Después **vuelve a abrir el archivo exportado y lo mide**.

```bash
blender -b --factory-startup -P examples/blender-prop/make_bench.py -- out
```

En Mac, escribe `/Applications/Blender.app/Contents/MacOS/Blender` en lugar de `blender`. En Windows, la ruta de `blender.exe`.

```text
size 1.60 x 0.45 x 0.48 m, 564 triangles, 2 textures
ok
```

![El banco de piedra](../img/blender-bench.webp)

En `out` tienes `SM_Bench.glb`. No hace falta tarjeta gráfica. En nuestro portátil tardó unos diez segundos.

Ahora rómpelo. Cambia la línea del pivote a `(0, 0, 0.3)` y repite:

```text
FAIL: the pivot is at (0.0, 0.0, 0.3), not at the centre of the base
```

Nuestra primera comprobación **no** veía este fallo: el banco tenía buen aspecto y tocaba el suelo. En el juego, todos los bancos habrían salido enterrados o flotando. Lo descubrimos porque lo rompimos a propósito. Hazlo con cada comprobación que escriba tu agente.

## 2. Pide la siguiente

```text
Lee examples/blender-prop/make_bench.py. Con la misma estructura, escribe make_lamp.py:
una farola de hierro de 3,2 m para un pueblo que arregla relojes.
- Un solo guion, en segundo plano. Metros, pivote en el centro de la base.
- La silueta se tiene que reconocer con todo en gris.
- Límite: 6.000 triángulos y texturas de 1024.
- Vuelve a abrir el archivo exportado y comprueba tamaño, suelo, pivote, triángulos y texturas.
- Rompe el guion a propósito una vez y enséñame que la comprobación falla.
Haz una imagen y mírala antes de decirme que está terminada.
```

Una pieza por encargo. En Claude Code, el método entero es una skill: `/blender-to-unreal la calle de la relojería`.

## 3. Lo que costó nuestra calle

| Pieza | Caras | Horneado | Archivo |
|---|---|---|---|
| Casa del reloj | 176.065 | 37 s | 78 MB |
| Casa azul | 156.418 | 37 s | 80 MB |
| Suelo de adoquines | 591.589 | 40 s | 123 MB |
| Fuente | 17.628 | 7 s | 13 MB |
| Banco | 4.234 | 2,5 s | 3 MB |
| Farola | 1.620 | 2,3 s | 2 MB |

Dos minutos de horneado no son nada. **Casi 300 MB para una sola calle son demasiados**, y el suelo tiene él solo más de la mitad de las caras. La próxima versión repite un trozo pequeño de adoquines en vez de modelar cada piedra.

Después pusimos el juego en marcha a 1920 x 1080, con la misma cámara quieta y sin combate:

| Calle | Fotograma mediano | Peor 1 % |
|---|---|---|
| Antes | 11,2 ms | 12,4 ms |
| De Blender | 10,7 ms | 13,0 ms |

Las dos caben en los 16,7 ms que permiten 60 fotogramas por segundo. Es una pasada de cada una, y la calle nueva sustituye a las casas viejas, así que no demuestra que la nueva pese menos.

**Al medir salieron dos cosas que las fotos escondían:**

- En el juego todo era más oscuro. La calle estaba bien: fallaba la herramienta de captura. Comparamos una foto con un fotograma real, punto por punto, y la herramienta corregía el brillo dos veces. Habíamos estado juzgando la luz sobre una imagen falsa.
- En el juego faltaban los desconchones, porque cargaba versiones pequeñas de las texturas. Ya carga las completas, y hay que volver a medir la calle, porque puede costar más.

Antes de juzgar una luz, compara una foto de tu herramienta con un fotograma del juego en marcha.

## 4. Si gana lo viejo, quédate con lo viejo

Ese mismo día rehicimos también al protagonista en Blender. Estas dos fotos todavía son de la herramienta que lo aclaraba todo.

| Nos quedamos con este | Descartamos este |
|---|---|
| ![El protagonista actual, con una postura tensa y una cara viva](../img/unreal-hero-kept.webp) | ![El protagonista nuevo, rígido, con los hombros hinchados y las manos duras](../img/unreal-hero-rejected.webp) |

El nuevo tiene 339.045 triángulos, los hombros hinchados y las manos rígidas. Perdió. Un guion hace muy bien las casas y mal las personas.

Pon las dos versiones en el mismo motor y elige mirando, no por el trabajo que ha dado cada una.

## 5. Mira la animación en grande y después mídela

Unos días después teníamos una escena: nuestro relojero corre calle abajo con una llave gigante mientras su vecina le tira una zapatilla.

![El protagonista corre con la llave separada del cuerpo y su vecina, enfadada, corre detrás](../img/unreal-chase.webp)

Dos agentes dieron por buena la primera versión, y estaba mal: **la llave le atravesaba el cuello al correr**. Uno se había fijado en la cara. El otro miró una lámina de fotos pequeñas, donde no se veía. Una persona lo vio enseguida, viendo el vídeo.

Al repasarla en grande y fotograma a fotograma salió más. La mochila flotaba detrás de la espalda. Al mirar atrás se abría un hueco entre el cuello y la camiseta. Al frenar, la llave se le metía en el muslo.

Ahora un programa mide en cada fotograma la distancia entre la llave y el cuerpo, y da fallo si se tocan. Primero lo pasamos por la versión rechazada, para asegurarnos de que fallaba. Después, por la nueva: 3.371 fotogramas de vídeo y 2.522 de juego, sin ningún contacto. En el vídeo, la llave nunca pasa a menos de 25 cm del cuello.

```text
Revisa la animación de <escena>.
1. Abre los fotogramas a tamaño completo, uno a uno donde algo se mueva deprisa.
   Nada de láminas con fotos pequeñas.
2. En cada uno: cuello, manos, boca, lo que lleva encima, la ropa y lo que hay detrás.
3. Escribe una comprobación que mida la distancia entre <objeto> y el cuerpo en cada
   fotograma del vídeo y de una partida real. Pásala antes por la versión mala: debe fallar.
4. Dime qué no puede ver esa comprobación.
```

La última línea importa. La comprobación no sabe nada de caras: en esta misma escena, el brazo de la vecina le cruza la cara un instante, y eso solo se encuentra mirando.

## 6. Lo que seguía mal el primer día

- **Las fachadas y el protagonista están demasiado oscuros.** Con el brillo de verdad, el sol bajo los deja en sombra.
- **La calle es un decorado.** Las casas están en fila y miran a la cámara. Una tendría que girarse y otra adelantarse.
- **Las ventanas encendidas son un amarillo plano.** Detrás del cristal tiene que haber una habitación.
- **La hierba son pinchos oscuros sobre el suelo pelado.** Tiene que cubrir la tierra, tomar su color en la base y dejar pasar la luz.
- **Las hojas que vuelan son cuadrados amarillos** cuando pasan cerca de la cámara.

Escribe esta lista para tu nivel antes de añadir nada nuevo.

## Más skills para esto

Leímos estas dos colecciones gratuitas e instalamos 22 de sus skills. Son instrucciones en texto y ninguna de las que elegimos ejecuta nada por su cuenta:

- [blender-skills](https://github.com/arjun988/blender-skills) (MIT): exportación, colisiones, niveles de detalle, UV, texturas y esqueletos.
- [awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) (Apache-2.0): Niagara, Blueprints, C++ y árboles de comportamiento en Unreal.

Lee siempre una skill antes de instalarla. Es un texto que tu agente va a obedecer.
