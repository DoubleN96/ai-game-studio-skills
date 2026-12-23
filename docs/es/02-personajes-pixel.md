# 2. Personajes en píxel con carácter

[English](../en/02-pixel-characters.md) · [Todos los tutoriales](../../LEEME.md#tutoriales)

> Ejecuta las órdenes desde la carpeta `ai-game-studio-skills`, en una terminal nueva y con las [herramientas](../../LEEME.md#herramientas-para-los-tutoriales) instaladas.

![Animación de ataque de una campanera en píxel](../img/bell-ringer-preview.gif) ![Animación de ataque de una cortadora de hielo en píxel](../img/jara-attack.gif)

La primera versión de nuestras heroínas era correcta y no la recordaba nadie. Este es el método con el que les dimos carácter. Las láminas nuevas son **pruebas para nuestro RPG en desarrollo**, no arte final.

| Antes | Después |
|---|---|
| ![Plaza del pueblo, versión antigua](../img/square-before.webp) | ![Plaza con los personajes nuevos](../img/square-after.webp) |

![Seis retratos antiguos](../img/portraits-before.webp)
![Las mismas seis expresiones, dibujadas de nuevo](../img/portraits-after.webp)

## 1. Escribe la ficha

Copia esto y rellénalo antes de dibujar nada:

```text
En una frase:      qué hace y qué esconde
Silueta:           la forma que reconocerías en negro y de lejos
Postura:           dónde tiene el peso y las manos cuando está quieta
Tic:               un gesto pequeño que se repite, con sus tiempos
Cara:              forma, nariz, cejas, ojos, boca y algo que no sea simétrico
Pelo:              una masa grande, una mediana y una pequeña
Ropa:              qué se ha gastado y por qué. ¿Qué ha heredado?
Color:             uno que no lleve nadie más del reparto
Ataque:            ¿cómo mueve el peso? ¿Qué le ha enseñado su oficio?
Seis expresiones:  qué quiere en cada una, no solo «triste» o «enfadada»
```

Nuestra campanera, por ejemplo: un rollo de soga tan grande como su torso. Sonríe con un solo lado de la boca. Los dedos tocan la soga: largo, largo, corto. No mueve el badajo como una espada. Lo deja caer y va detrás.

Marca lo que se tiene que **ver a 60 píxeles** y lo que va **solo en el retrato**. Un lunar en una figura pequeña es suciedad.

## 2. Prueba la silueta

![Cuatro siluetas negras, en grande y a tamaño de juego](../img/silhouettes.webp)

Pinta el reparto de negro y redúcelo a su tamaño real. Si no sabes quién es quién, vuelve a la ficha. El color no lo va a salvar.

## 3. Genera una buena referencia y luego las animaciones

Usamos [agent-sprite-forge](https://github.com/0x0funky/agent-sprite-forge) (MIT, de 0x0funky) con la generación de imágenes de Codex. Gasta cuota de tu plan. Sin `--execute` solo enseña lo que haría.

Haz primero la **maestra**: el personaje de frente y de lado. Descarga la herramienta al lado de este repositorio y copia nuestros dos textos para empezar:

```bash
git clone https://github.com/0x0funky/agent-sprite-forge ../agent-sprite-forge
cp examples/pixel-character/bell-ringer-master-prompt.txt ../agent-sprite-forge/master.txt
cp examples/pixel-character/bell-ringer-attack-prompt.txt ../agent-sprite-forge/attack.txt
cd ../agent-sprite-forge
python3 skills/generate2dmedia/scripts/cli_media.py image --route codex-cli \
  --prompt-file master.txt --output-dir gen/master --project-dir . --execute
```

Escribe tu personaje en `master.txt`. Corrígelo hasta que esté bien, con una lista corta de cambios cada vez y un `--output-dir` nuevo en cada intento. Después usa la imagen como referencia en todas las animaciones:

```bash
python3 skills/generate2dmedia/scripts/cli_media.py image --route codex-cli \
  --prompt-file attack.txt --reference gen/master/generated.png --output-dir gen/attack --project-dir . --execute
cd ../ai-game-studio-skills
```

Si no quieres gastar cuota, pasa al punto 4: nuestra lámina terminada está en este repositorio.

Estos son los textos reales de la animación de arriba: [maestra](../../examples/pixel-character/bell-ringer-master-prompt.txt) y [ataque](../../examples/pixel-character/bell-ringer-attack-prompt.txt). Por qué funcionan:

- Una frase por dibujo: guardia, carga, carga, punto alto, latigazo, golpe, pausa, vuelta.
- Dicen dónde está el **peso** y qué llega tarde: pelo, falda, soga.
- Fondo liso `#00FF00`, cuadrícula de 4 por 2 y aire alrededor de cada figura.
- Dicen lo que no es: «never a sword pose».

## 4. Convierte la lámina en sprites

Los modelos de imagen dibujan «píxeles» que no encajan en una cuadrícula. Este guion recorta el fondo, reduce a píxeles de verdad, pone todos los pies en la misma línea y da una sola paleta a todos los dibujos.

```bash
python3 examples/pixel-character/sheet_to_sprites.py \
  examples/pixel-character/bell-ringer-attack-sheet.webp out/campanera \
  --grid 4x2 --height 64 --colors 28 --ms 140,120,120,160,50,90,120,140
```

```text
8 frames of 78x80, 28 colours, green background -> out/campanera/
```

![Los ocho dibujos terminados](../img/bell-ringer-strip.png)

Con tu lámina, cambia la primera ruta por `../agent-sprite-forge/gen/attack/generated.png`. También salen `silhouettes.png` y `preview.gif`. El guion mira las esquinas para saber si el fondo es verde (`#00FF00`) o magenta (`#FF00FF`). Con otro color se para y te avisa. Elige el que tu personaje **no** lleve: si va de verde, pide el fondo magenta; si va de rosa o morado, pídelo verde.

## 5. El tiempo es el carácter

Mira los números de `--ms`. El punto alto dura 160 ms y el latigazo, 50. Esa diferencia es el golpe. Con los mismos dibujos y tiempos iguales parece una marioneta.

Las láminas enteras, con paseo, retratos y siluetas: [campanera](../img/sheet-olalla.webp), generada con la herramienta de arriba, y [cortadora de hielo](../img/sheet-jara.webp), dibujada con nuestro propio código.

## 6. Revísalo

- Míralo a tamaño real y sobre el fondo real.
- Tapa la cara. ¿Sigue siendo ella?
- Pon a dos personajes haciendo lo mismo. Tienen que hacerlo distinto.
- Busca un sexto dedo, un cinturón que cambia de lado o una cicatriz que salta a la otra mejilla.

Siguiente: [combate con golpes que se sienten](03-combate.md)
