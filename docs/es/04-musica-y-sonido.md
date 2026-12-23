# 4. Música y sonido

[English](../en/04-music-and-sound.md) · [Todos los tutoriales](../../LEEME.md#tutoriales)

> Ejecuta las órdenes desde la carpeta `ai-game-studio-skills`, en una terminal nueva y con las [herramientas](../../LEEME.md#herramientas-para-los-tutoriales) instaladas.

El sonido es la mitad de un buen golpe. Puedes empezar solo con Python y `numpy`.

```bash
python3 examples/sound/synth.py out/sonidos
```

```text
out/sonidos/loop.wav: 8.57 s
out/sonidos/hit.wav: 0.60 s
out/sonidos/coin.wav: 0.40 s
out/sonidos/jump.wav: 0.16 s
out/sonidos/error.wav: 0.35 s
```

[Escucha el bucle](../../examples/sound/loop.mp3). Es sencillo a propósito. Todo sale de [un guion corto](../../examples/sound/synth.py) sin muestras grabadas, así que no hay licencias de las que preocuparse. Cambia los acordes, el ritmo y las notas, o pídeselo a tu agente.

Así hicimos toda la música y los efectos de [Bolas de Feria](https://stratomai.com/juegos/bolas-de-feria), con un guion más largo.

## Un golpe tiene tres capas

1. **Clic:** un ruido cortísimo. Da precisión.
2. **Cuerpo:** una nota grave que cae deprisa. Da peso.
3. **Cola:** polvo, metal, madera. Dice a qué le has dado.

Cambia un poco el tono cada vez, entre 0,95 y 1,05. El mismo sonido repetido cien veces es una ametralladora.

```js
source.playbackRate.value = 0.95 + Math.random() * 0.1;
```

## La mezcla dentro del juego

- **Con ocho sonidos a la vez sobra.** Si llegan más, quita el más antiguo de los flojos.
- **La música se aparta** cuando alguien habla o empieza un remate. El [reproductor de voces](01-voces.md#5-mételo-en-el-juego) tiene una función `duck` para eso.
- **Notas que suben en las cadenas.** Cada golpe seguido sube una nota de la escala. Si se corta, vuelta a empezar.
- **Mide el volumen.** Buscamos unos −16 LUFS en la **mezcla completa**, con todo sonando. El bucle solo tiene que quedar por debajo, para dejar sitio a los efectos y a las voces. El nuestro da −19,8:

```bash
ffmpeg -hide_banner -i out/sonidos/loop.wav -af ebur128 -f null - 2>&1 | grep "I:" | tail -1
```

- **Bucles sin hueco.** Usa Web Audio con `source.loop = true` y WAV u OGG. El MP3 añade un poco de silencio en las puntas.
- Botones separados para música, efectos y voces. Recuerda la elección.
- No suena nada antes del primer toque. Páralo todo cuando se oculta la pestaña.

## Qué usamos en cada juego

| Herramienta | Dónde | Comprueba antes de vender |
|---|---|---|
| Nuestros propios guiones | Bolas de Feria, música de Zarpitas y de Gomi Asedio | Nada. Es tu código. |
| [Mirli Soundbox](https://github.com/mirli-ai/soundbox), efectos a partir de una descripción | Zarpitas, Gomi Asedio, Chispa Abisal | Su licencia y la del modelo que descarga |
| Google Flow Music | Marea Chispa (música y efectos), Chispa Abisal | Las condiciones de uso comercial de tu plan |

Un sonido gratis no siempre se puede subir a un repositorio público. Muchas licencias dejan usarlo dentro de un juego, pero no repartir el archivo suelto. Por eso aquí solo hay sonidos hechos por nosotros.

Con el estudio: `/team-audio pelea con el jefe`.

Siguiente: [multijugador](05-multijugador.md)
