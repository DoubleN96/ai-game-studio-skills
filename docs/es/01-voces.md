# 1. Voces: personajes que se contestan

[English](../en/01-voices.md) · [Todos los tutoriales](../../LEEME.md#tutoriales)

> Ejecuta las órdenes desde la carpeta `ai-game-studio-skills`, en una terminal nueva y con las [herramientas](../../LEEME.md#herramientas-para-los-tutoriales) instaladas.

Vas a pasar de una ficha de personaje a una escena en la que hablan cuatro personas, con subtítulos y botón de silenciar.

**Primero, escucha.** Todas estas voces están hechas con IA. No se ha grabado ni imitado a nadie real.

- [Doce platos, versión de modelos abiertos](../../examples/voice-scene/doce-platos-open.mp3) (MP3, 43 s)

También la hicimos con ChatGPT / Codex Sound, que es lo que explican los apartados 2 y 3. Ese audio no está aquí porque no hemos podido confirmar que se pueda repartir: mira el [apartado 6](#6-antes-de-vender-nada).

La escena es de nuestro RPG en desarrollo. Para verla con retratos:

```bash
python3 -m http.server 8000 --directory examples/voice-scene
# abre http://localhost:8000 y pulsa Ctrl+C aquí cuando termines
```

## 1. Escribe a la persona y luego la voz

Empieza por quién es. La voz sale de ahí.

| Ficha | Nuestra cocinera, Eusebia |
|---|---|
| Quién es | 66 años. Lleva cuarenta cocinando para todo el pueblo. |
| Qué esconde | Su marido murió en un puente y sabe más de lo que dice. |
| Cómo habla | Órdenes cortas. El cariño le sale en forma de comida. |
| Qué no hace nunca | Llorar delante de la gente. Levantar la voz. |

### Para que se les reconozca sin el nombre

En [nuestra prueba a ciegas](08-revision-de-guion.md#nuestros-números), los lectores reconocían a un personaje solo por sus frases el 91 % de las veces, y a otro, el 40 %. Antes de escribir más diálogo, añade estas líneas a la ficha. Este es Pell, el señor mayor de [nuestra escena de ejemplo](../../examples/dialogue-judge/stuck-lift.txt):

| Línea de la ficha | Pell, 74 años |
|---|---|
| Qué quiere siempre | No llegar. |
| Cómo construye una frase | Larga y educada. La pulla va al final. |
| Qué evita decir, y qué dice en su lugar | «Me da miedo perder mi casa». Dice que la habitación es muy bonita. |
| Con qué bromea | Con su edad y con el teatro. Nunca con el miedo del niño. |
| Cómo cambia cuando dice la verdad | La frase se acorta. |
| Qué no es | Un abuelo dulce que da consejos. |

Después escribe tres frases que solo pueda decir él y léeselas a alguien sin el nombre.

**No lo arregles con una muletilla.** Saca buena nota en la prueba, y a la tercera vez cansa. La voz sale de lo que esa persona quiere y de lo que rodea para no decirlo.

Ahora pásalo a sonido: edad, acento, altura, textura, ritmo, actitud y grabación. Nos funcionó mejor en inglés:

> Woman, 66 years old, native speaker of Castilian Spanish from central Spain: clear theta for c and z, apical s, raspy j, tapped and trilled r, no English or Latin American traces. Dry, low female alto, around 155 Hz, audibly in her sixties, chest resonance with a faint worn grain. Measured rhythm and decisive downward endings. Quiet authority and dry, practical tenderness, never sugary or witch-like. Natural screen acting, close and calm. Clean dry studio recording, single speaker, no music.

Describe solo a gente inventada. No pidas nunca «una voz como la de» alguien real.

Lo que cambió el resultado:

- **Nombra el acento por sus sonidos.** Con «acento español» salía un inglés intentándolo. Con «clear theta, apical s, tapped r» salió España.
- **Di lo que no debe ser.** «Never sugary», «not a child».
- **La edad en número puede engañar.** Con 19 años sonaba a niña. Con una voz grave de 22 o 23 quedó bien.
- **Que el reparto contraste.** Si dos voces tienen la misma altura y el mismo ritmo, cambia una.

## 2. Crea la voz

Usamos el complemento Sound de Codex con una cuenta de ChatGPT Plus, en diciembre de 2026. Los nombres y los límites pueden cambiar.

```text
Use the Sound plugin. Create ONE voice with this description:
<tu descripción>
Script hint: <una frase neutra de 8 a 12 segundos que diría esa persona>
Give me the voice id and the audio. Do not buy anything.
```

La versión abierta la hicimos como cuenta el [apartado 6](#6-antes-de-vender-nada): la misma idea con otras herramientas. Las descripciones que usó están en [scene.json](../../examples/voice-scene/scene.json).

Guarda el identificador en tus notas privadas, no en un repositorio público. Haz dos o tres candidatas y elige con los ojos cerrados.

## 3. Pide las frases en contexto

Una frase suelta como «Siéntese.» pierde el acento y el tono. Rodéala de frases que el personaje diría justo antes y luego tíralas.

```json
"lines": ["Mi marido salía cada mañana a cruzar el puente, y yo le dejaba la cena hecha.",
          "¿Sabía usted adónde iba?", "Míreme."],
"keep": [1, 2]
```

Copia [takes.example.json](../../examples/voice-scene/takes.example.json), pon tu identificador de voz y ejecuta:

```bash
python3 claude-code/skills/game-voices/scripts/plan_takes.py examples/voice-scene/takes.example.json takes
```

```text
eusebia_1: 28.3 s, 8 lines -> takes/eusebia_1.txt
```

La descripción de ese archivo no es la de la ficha. La ficha **crea** la voz. La toma la **dirige**, como cuando le dices a una actriz cómo hacer la escena. A Eusebia la pedimos más vieja y más grave que en la ficha, y esa es la toma que elegimos.

Cada `.txt` es una petición lista para pegar, con el principio y el final de cada frase. El guion calcula unas 14 letras por segundo. Si sobra tiempo, la voz se arrastra. Si falta, corre.

Ahora saca el audio:

1. Abre `takes/eusebia_1.txt` y copia todo.
2. Pégalo en Codex, con el complemento Sound activado. Gasta cuota de tu plan.
3. Descarga el WAV del enlace que te da y guárdalo como `takes/eusebia_1.wav`, con el mismo nombre que el `.txt`.

¿Vas a usar modelos abiertos? Sáltate esto y el corte del apartado 4: allí cada frase ya sale en su archivo. Los pasos están en el [apartado 6](#con-modelos-abiertos-paso-a-paso).

Más cosas que aprendimos despacio:

- **Nada de acotaciones entre corchetes.** `[susurra]` nos daba soplidos y ruido. El ánimo va en la descripción de la toma.
- **Pide dos o tres tomas.** La misma voz cambia de altura entre una y otra. Quédate con la que más se parezca al resto.
- **Si una frase importa, escríbela dos veces** en la misma toma y elige la mejor.
- **Comprueba cada palabra.** Transcribe la toma, compárala con el guion y después escúchala. El transcriptor también se equivoca. Vigila que la z y la c no se vuelvan s.

## 4. Monta la escena

Primero busca dónde empieza y dónde acaba cada frase buena. Un transcriptor con tiempos ahorra trabajo. Nosotros usamos [Whisper](https://github.com/openai/whisper) en nuestro ordenador. Esta es su orden habitual, que aquí no hemos probado:

```bash
pip install openai-whisper
whisper takes/eusebia_1.wav --language es --output_format srt --output_dir takes
```

Ahora corta cada frase en su archivo, con el número de la frase como nombre:

```bash
mkdir -p mis-clips
ffmpeg -i takes/eusebia_1.wav -ss 10.45 -to 11.6 mis-clips/03.wav
```

Valen MP3 y WAV. Si prefieres no cortar, deja la toma entera, pon `"clips": "takes"` en la escena y di dónde está la frase:

```json
{"id": "03", "who": "eusebia", "text": "Míreme.", "file": "eusebia_1.wav", "from": 10.45, "to": 11.6, "pause_ms": 450}
```

Después describe tu escena. Guarda esto como `mi-escena.json` en la carpeta `ai-game-studio-skills`, con una entrada por frase:

```json
{
  "title": "La cena",
  "clips": "mis-clips",
  "lines": [
    {"id": "01", "who": "eusebia", "text": "¿Sabía usted adónde iba?", "pause_ms": 0},
    {"id": "02", "who": "olalla", "text": "No lo sabía.", "pause_ms": 800}
  ]
}
```

`"clips"` es la carpeta de tus audios y se busca **desde donde está el `.json`**. Aquí hacen falta `mis-clips/01.wav` y `mis-clips/02.wav`.

`pause_ms` es el silencio de **antes** de la frase. Ahí está la actuación. Una respuesta rápida son 250 a 500 ms. Quien no quiere contestar tarda 1000 o más.

Monta la tuya:

```bash
python3 claude-code/skills/game-voices/scripts/assemble.py mi-escena.json out/mi-escena
```

¿Aún no tienes audios? Prueba con los nuestros. La escena completa es [scene.json](../../examples/voice-scene/scene.json):

```bash
python3 claude-code/skills/game-voices/scripts/assemble.py examples/voice-scene/scene.json out/doce-platos
```

```text
out/doce-platos.mp3: 43.4 s, -16.2 LUFS, peak -2.3 dBFS, 15 lines
```

Recorta cada clip, iguala el nivel de las voces, pone tus pausas, limita los picos y busca −16 LUFS. También escribe `mi-escena.vtt` con los subtítulos y `mi-escena.json` con quién habla y cuándo.

**Nuestras voces llevan un retoque de tono.** No salieron así del modelo. En los clips que escuchas, Jara está 3,5 semitonos más grave que en la toma original; Eusebia, 1,8, y Fermín, 0,8. Para hacer lo mismo, añade `"tune"` a tu escena, al lado de `"clips"`, con los semitonos de cada personaje:

```json
"tune": {"jara": -3.5, "eusebia": -1.8, "fermin": -0.8}
```

Usa el filtro `rubberband` de ffmpeg. Para saber si tu ffmpeg lo trae: `ffmpeg -filters | grep rubberband`. Empieza con 1 o 2 semitonos: cuanto más mueves la voz, más se nota. No lo pongas en nuestra `scene.json`, porque esos clips ya están retocados.

## 5. Mételo en el juego

Usa un clip por frase, ya cortado (el reproductor no mira `from` ni `to`). Así el jugador puede saltar y tú arreglas una frase sin tocar las demás. [voice-player.js](../../examples/voice-scene/voice-player.js) no tiene dependencias:

```js
import { VoicePlayer } from './voice-player.js';
const voces = new VoicePlayer({
  base: 'clips-open/',
  onLine: frase => pintaSubtitulo(frase),        // null quiere decir: bórralo
  duck: si => musica.volume = si ? 0.35 : 0.8,   // la música se aparta mientras alguien habla
});
botonJugar.onclick = () => voces.play(escena.lines);
botonSilencio.onclick = () => voces.setMuted(!voces.muted);   // se recuerda la próxima vez
```

Los subtítulos salen siempre. Si falta un clip o el navegador bloquea el sonido, la escena sigue a velocidad de lectura. Lánzala con un toque, porque los navegadores no dejan sonar nada antes.

## 6. Antes de vender nada

Esto no es consejo legal. Es lo que encontramos el 23 de diciembre de 2026.

**ChatGPT / Codex Sound.** **No hemos encontrado confirmación escrita de que se permita el uso comercial** del audio de este complemento. Las [condiciones](https://openai.com/policies/row-terms-of-use/) de OpenAI dicen que lo que generas es tuyo. Sus [condiciones de servicio](https://openai.com/policies/service-terms/) limitan la «ChatGPT Voice Output» al uso no comercial y no dejan distribuirla como grabación suelta. Ese texto habla de las conversaciones de voz, y no hemos podido saber si alcanza al complemento. Pregunta a OpenAI antes de publicar.

**API de OpenAI.** Tiene sus propias condiciones y es la vía pensada para productos. Hemos leído la documentación, pero **no la hemos probado**. El [texto a voz](https://developers.openai.com/api/docs/guides/text-to-speech) con `gpt-4o-mini-tts` está marcado como obsoleto y cierra el 6 de enero de 2027. Las [voces creadas con una descripción](https://developers.openai.com/api/docs/guides/custom-voices) solo valen para los modelos en directo. Hay que avisar a la gente de que la voz es de IA.

**Modelos abiertos.** Es la vía más clara y la que usaríamos en un juego a la venta.

| Modelo | Para qué lo usamos | Licencia |
|---|---|---|
| [Qwen3-TTS VoiceDesign](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign) | Inventar la voz a partir de la descripción | Apache-2.0 |
| [Chatterbox Multilingual](https://github.com/resemble-ai/chatterbox), con su [paquete de castellano](https://huggingface.co/ResembleAI/Chatterbox-Multilingual-es-es) | Decir las frases con esa voz | MIT. Añade una marca de agua que no se oye. |

Los dos corrieron en un Colab gratuito sin tarjeta gráfica. Va lento y funciona.

### Con modelos abiertos, paso a paso

[generate_open.py](../../claude-code/skills/game-voices/scripts/generate_open.py) junta nuestros dos guiones. **Hemos comprobado la sintaxis, pero no hemos ejecutado esta versión unida de principio a fin.** Descarga varios GB. Cada modelo va en su propio entorno de Python, para que sus dependencias no choquen.

```bash
G=claude-code/skills/game-voices/scripts
cp examples/voice-scene/scene.json escena-abierta.json      # cambia personajes, descripciones y frases por los tuyos

python3 -m venv .venv-qwen
.venv-qwen/bin/pip install qwen-tts soundfile
.venv-qwen/bin/python $G/generate_open.py design escena-abierta.json voces
```

Si tu escena no es en español, cambia también `"language"` (por ejemplo, `"en"`) y añade `"model_language": "English"`.

Salen cuatro voces por personaje, de `voces/eusebia_1.wav` a `voces/eusebia_4.wav`. Escúchalas y quita el número a la que elijas. Hazlo con **todos** los personajes:

```bash
mv voces/eusebia_3.wav voces/eusebia.wav

python3 -m venv .venv-chatterbox
.venv-chatterbox/bin/pip install chatterbox-tts soundfile
.venv-chatterbox/bin/python $G/generate_open.py speak escena-abierta.json voces clips-abiertos
python3 claude-code/skills/game-voices/scripts/assemble.py escena-abierta.json out/escena-abierta clips-abiertos
```

**El acento no saldrá igual que en la muestra.** Este guion carga el modelo general de Chatterbox. Nosotros cargamos a mano el [paquete de castellano](https://huggingface.co/ResembleAI/Chatterbox-Multilingual-es-es), que es el que da ese acento. En su página están los archivos.

Uses lo que uses, di en el juego que las voces están hechas con IA.

## Una voz de verdad: solo la tuya, o con permiso

También puedes partir de una grabación en vez de inventar la voz. Hay dos casos y no hay un tercero:

1. **Tu propia voz.**
2. **La de alguien que ha dicho que sí por escrito**, antes de grabar.

Nunca la de otra persona: ni un actor, ni una cantante, ni un amigo «de broma», ni un trozo de internet. Da igual que la herramienta te deje.

El permiso debe decir, con palabras normales:

- quién lo da y quién lo recibe, con fecha y firma;
- qué grabaciones son, y que un modelo de IA las usará para decir **frases nuevas**;
- dónde: este juego, su tráiler, otros juegos o no;
- idiomas, cuánto dura y si se paga;
- qué no quiere decir, y si escucha las frases antes de que salgan;
- cómo puede cambiar de opinión, y qué pasa entonces con las grabaciones y los clips.

Esto no es consejo legal. Si hay dinero de por medio, pregunta a un profesional.

Cómo se hace:

1. Graba unos diez segundos limpios en el idioma del juego: habitación tranquila, sin música y con el tono sereno del personaje. El modelo copia también el ánimo y el ruido.
2. Guárdalo como `voces/<quien>.wav` y usa el paso `speak` del [apartado 6](#con-modelos-abiertos-paso-a-paso). El paso `design` no hace falta.
3. Haz tres tomas de cada frase. Transcríbelas, tira las que tengan palabras cambiadas y escucha el resto. Que las escuche también el dueño de la voz.
4. Guarda las grabaciones y el permiso en un sitio privado. **Nunca en el repositorio**, y tampoco entre los archivos del juego.

**Al publicar, dilo.** En el juego y en su página: «voz hecha con IA, con permiso de su dueño». En un vídeo, activa además la etiqueta de contenido con IA de la plataforma. La marca de agua se queda donde está.

## Que lo haga tu agente

Instala la skill [`game-voices`](../../claude-code/skills/game-voices/SKILL.md) y pídele: `/game-voices la discusión de la cocina`.

Siguiente: [personajes en píxel](02-personajes-pixel.md)
