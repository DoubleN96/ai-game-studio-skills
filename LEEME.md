# AI Game Studio Skills

[English](README.md) · **[La web](https://doublen96.github.io/ai-game-studio-skills/)** · [Juega a nuestros juegos](https://stratomai.com/juegos) · [Galería](GALLERY.md) · [Tutoriales](#tutoriales)

![Trozos de nuestros juegos: un pueblo en píxel, un remate con una campana gigante, una cangreja con un faro, gominolas cortadas y una captura de una entre 769.231](docs/img/hero.gif)

**Un estudio de videojuegos hecho de agentes de IA, y todo lo que hemos aprendido usándolo.** 49 agentes, 159 skills y once tutoriales paso a paso, para Claude Code y Codex. Gratis y abierto.

Tú pones la idea y el gusto. Los agentes diseñan, programan, dibujan, prueban y discuten entre ellos.

<p>
<a href="https://stratomai.com/juegos/marea-chispa/jugar/"><img src="gallery/marea-chispa/02.webp" width="120" alt="Marea Chispa: una medusa rodeada de enemigos de élite"></a>
<a href="https://stratomai.com/juegos/gomi-asedio/jugar/"><img src="gallery/gomi-asedio/02.webp" width="120" alt="Gomi Asedio: una gominola gigante sobre la tarta"></a>
<a href="https://stratomai.com/juegos/chispa-abisal/jugar/"><img src="gallery/chispa-abisal/02.webp" width="120" alt="Chispa Abisal: una medusa arcoíris secreta, una entre 111.112"></a>
<a href="https://stratomai.com/juegos/prototipos/bolas-de-feria/"><img src="gallery/bolas-de-feria/04.webp" width="120" alt="Bolas de Feria: una supernova llena el puesto"></a>
<a href="https://stratomai.com/juegos/prototipos/aaa-1/"><img src="gallery/maralta/05.webp" width="120" alt="Maralta: el corazón abierto de la cangreja del faro"></a>
<a href="https://stratomai.com/juegos/zarpitas/jugar/"><img src="gallery/zarpitas/cover.webp" width="120" alt="Zarpitas: un gato naranja corre por el muro del puerto"></a>
</p>

Pulsa uno y juega. Van en el navegador y sin registro. [Mira todas las capturas](GALLERY.md).

## Juega con las ideas

[La web de este repositorio](https://doublen96.github.io/ai-game-studio-skills/) es un manual de instrucciones que se juega. Tiene doce mecánicas con un interruptor para notar la diferencia, 40 juegos y películas para estudiar, cómo hacemos el arte y el guion, y un buscador de skills y agentes.

## Escúchalo: cuatro personajes y una cena

Escribimos a cuatro personas, le dimos una voz a cada una y las sentamos a la mesa.

- [«Doce platos»](examples/voice-scene/doce-platos-open.mp3), hecha con modelos abiertos. MP3 de 43 segundos. Puede que GitHub lo descargue en vez de reproducirlo.
- [Cómo hacer la tuya](docs/es/01-voces.md) y verla con retratos y subtítulos

Todas las voces están hechas con IA y no se ha grabado ni imitado a nadie real. Antes de vender algo con voces, lee [lo que encontramos sobre las licencias](docs/es/01-voces.md#6-antes-de-vender-nada).

## Empieza aquí

Necesitas [Claude Code](https://claude.com/claude-code) o [Codex](https://developers.openai.com/codex), y `git`.

**1. Descárgalo**

```bash
git clone https://github.com/DoubleN96/ai-game-studio-skills.git
```

**2. Instálalo en un proyecto nuevo**

Con Claude Code:

```bash
mkdir -p mi-juego/.claude
cp -r ai-game-studio-skills/claude-code/. mi-juego/.claude/
cp ai-game-studio-skills/CLAUDE.md ai-game-studio-skills/project.yaml mi-juego/
cp -r ai-game-studio-skills/project-docs mi-juego/docs
cd mi-juego && git init && claude
```

Con Codex:

```bash
mkdir -p ~/.codex/skills mi-juego/.claude
cp -r ai-game-studio-skills/skills-codex/. ~/.codex/skills/
cp -r ai-game-studio-skills/claude-code/. mi-juego/.claude/
cp ai-game-studio-skills/project.yaml mi-juego/
cp -r ai-game-studio-skills/project-docs mi-juego/docs
cd mi-juego && git init && codex
```

**3. Pide algo pequeño**

```text
/prototype un juego de un dedo en el que un gato atrapa peces que caen.
Un solo HTML, sin librerías, que se entienda en 30 segundos. Pantalla de móvil en vertical.
```

Antes de construir te hace unas preguntas y escribe un resumen de una página. La primera pantalla puede sugerirte `/start`: déjalo para más tarde.

La carpeta `.claude` hace falta en los dos casos: las skills de Codex usan sus guiones y sus guías.

En Codex: *«Usa gamestudio-prototype para hacer…»* y el mismo texto.

**4. Juega.** Después di lo que has sentido, no lo que hay que programar: «el primer pez tarda mucho», «no noto cuándo atrapo uno». Ese es tu trabajo, y lo mejor de todo.

Para algo más grande, sigue este orden: `/brainstorm` → `/quick-design` → `/scope-check` → `/prototype` → `/playtest-report`.

Los archivos de Claude Code traen hooks, que son guiones pequeños que se ejecutan solos, y una lista de órdenes permitidas. Echa un ojo a `claude-code/hooks/` y a `claude-code/settings.json` antes de instalarlos, como con cualquier herramienta. Si tu proyecto ya tiene una carpeta `.claude`, copia con cuidado: estos archivos pueden sustituir a los tuyos.

## Tenerlo al día

En la carpeta de este repositorio:

```bash
git pull
bash tools/update.sh /ruta/a/mi-juego
```

Te enseña lo que cambia y pregunta antes de copiar. No pisa los archivos que hayas tocado ni borra los antiguos. El guion habla en inglés: contesta `y` para copiar.

Es una copia y no un plugin de Claude Code a propósito: casi todas las skills necesitan los guiones y las guías dentro de la carpeta `.claude` de tu proyecto, y un plugin no los pone ahí.

De dónde viene cada skill está en [SOURCES.md](SOURCES.md) (en inglés). Una vez a la semana, una [GitHub Action](.github/workflows/sources.yml) mira los originales y abre una incidencia si han cambiado. No integra nada sola: son instrucciones que ejecutan agentes, así que antes las lee una persona.

## Tutoriales

Cada uno trae órdenes para copiar y un ejemplo que puedes abrir. El 6 usa la escena de voces. Instala antes las [herramientas](#herramientas-para-los-tutoriales).

| | Vas a hacer | Pruébalo ya |
|---|---|---|
| 1. [Voces](docs/es/01-voces.md) | Personajes con voz que se contestan, con subtítulos | [Escena](examples/voice-scene/) |
| 2. [Personajes en píxel](docs/es/02-personajes-pixel.md) | De una ficha de personalidad a un sprite animado | [Lámina y guion](examples/pixel-character/) |
| 3. [Combate](docs/es/03-combate.md) | Golpes que se sienten y remates | [Laboratorio](examples/hit-feel/) |
| 4. [Música y sonido](docs/es/04-musica-y-sonido.md) | Un bucle y cuatro efectos desde cero | [Sintetizador](examples/sound/) |
| 5. [Multijugador](docs/es/05-multijugador.md) | Salas con un código de cuatro letras | [Relevo](examples/relay/) |
| 6. [De web a APK](docs/es/06-de-web-a-apk.md) | Tu juego en Android | [Escena de voces](examples/voice-scene/) |
| 7. [Revisión con agentes](docs/es/07-revision-con-agentes.md) | Jugadores y críticos que dicen que no | [Prueba rápida](examples/playtest/) |
| 8. [Revisión de guion](docs/es/08-revision-de-guion.md) | Jueces para la historia y los diálogos, y nuestras propias notas | [Prueba a ciegas](examples/dialogue-judge/) |
| 9. [De Blender a Unreal](docs/es/09-blender-a-unreal.md) | Una pieza hecha con un guion, medida, y una calle con lo que cuesta de verdad | [Banco de piedra](examples/blender-prop/) |
| 10. [De una idea a una escena](docs/es/10-de-idea-a-escena.md) | El plan de una historia, un giro con sus pistas revisadas y una escena | [La nueva](examples/game-story/la-nueva.md), y [La consigna](examples/game-story/left-luggage.md), en inglés |
| 11. [El arte de un JRPG](docs/es/11-arte-jrpg.md) | Un personaje y un lugar, de la idea a una pantalla que se lee en el móvil | [Imágenes para medir](docs/es/11-arte-jrpg.md#3-el-personaje) |

También: [cómo escribir una historia rara que la gente se crea](docs/es/oficio-de-guion.md), con películas para estudiar, [el mismo pixel art hecho con GPT, con Gemini y con código](docs/es/comparativa-pixel-art.md), comparado, y [cómo animamos un dibujo con un esqueleto](docs/es/animar-un-dibujo.md), con los prompts enteros.

Para tráileres y escenas animadas tenemos otro repositorio abierto: [Make Your Own Anime Studio](https://github.com/DoubleN96/make-your-own-anime-studio).

### Herramientas para los tutoriales

Las órdenes son para una terminal de Mac o de Linux. En Windows, instala [WSL](https://learn.microsoft.com/windows/wsl/install) y sigue la línea de Linux.

```bash
brew install python ffmpeg                             # Mac, con Homebrew
sudo apt install python3 python3-venv ffmpeg           # Linux y WSL
```

Después, en una **terminal nueva**, para que tu agente siga abierto en la otra:

```bash
cd ai-game-studio-skills          # este repositorio, no tu juego
python3 -m venv .venv
source .venv/bin/activate         # repite esta línea en cada terminal nueva
pip install numpy pillow
```

Ejecuta todos los tutoriales desde esa carpeta. El 5, el 6 y el 7 también necesitan [Node](https://nodejs.org) 22.

## Cómo se hicieron de verdad nuestros juegos

La forma de trabajar es común: equipos pequeños de agentes, cada uno con sus archivos, y luego otros que juegan y se quejan. Las herramientas cambian de un juego a otro. **No todos usaron las skills de este repositorio**, así que esto es lo que hemos podido comprobar en nuestras notas y en el código:

| Juego | Nuestras skills | Dibujos y sonido |
|---|---|---|
| [Marea Chispa](https://stratomai.com/juegos/marea-chispa) | Sí, varias | **Dibujos:** Google Flow y código<br>**Sonido:** Flow Music, en música y efectos |
| [Chispa Abisal](https://stratomai.com/juegos/chispa-abisal) | Sí, para el equilibrio | **Dibujos:** Google Flow<br>**Sonido:** Mirli, Flow Music |
| [Zarpitas](https://stratomai.com/juegos/zarpitas) | En el plan | **Dibujos:** Google Flow<br>**Sonido:** Código propio, Mirli |
| [Arrecife Chispa](https://stratomai.com/juegos/prototipos/proto-1/) (prototipo) | Sí | **Dibujos:** Código<br>**Sonido:** De Marea Chispa (Flow Music) |
| [Gomi Asedio](https://stratomai.com/juegos/gomi-asedio) | No consta | **Dibujos:** Google Flow<br>**Sonido:** Código propio, Mirli |
| [Bolas de Feria](https://stratomai.com/juegos/bolas-de-feria) | No consta | **Dibujos:** Con código<br>**Sonido:** Código propio |
| [Pulse Ward](https://stratomai.com/juegos/pulse-ward) | No consta | **Dibujos:** Con código<br>**Sonido:** Código propio |
| [Maralta](https://stratomai.com/juegos/maralta) | No consta | **Dibujos:** 3D con código, con three.js. La hizo Claude Opus 5.6<br>**Sonido:** Código propio |
| [Your Legend](https://stratomai.com/juegos/your-legend) | No consta | **Dibujos:** No se enseña aquí<br>**Sonido:** Sin comprobar |
| Los demás prototipos | No consta | **Dibujos:** Varios<br>**Sonido:** Varios |

La mayor parte del código la escribieron Codex y Claude Code. Las personas eligieron las ideas, jugaron y tiraron mucho a la basura.

## Qué hay dentro

```text
claude-code/    agentes, skills, reglas, hooks, guiones y guías (se copia en .claude/)
skills-codex/   las mismas skills para Codex, con el prefijo gamestudio-
docs/           tutoriales en inglés y en español, y la web (python3 docs/build.py la rehace)
examples/       cosas pequeñas que funcionan
gallery/        capturas
project-docs/   notas de cada motor que leen las skills (se copia en docs/ de tu juego)
workflows/      una plantilla multiagente
```

Lo nuevo: [`game-voices`](claude-code/skills/game-voices/SKILL.md), que te lleva de la ficha del personaje a la escena terminada, y [`game-music`](claude-code/skills/game-music/SKILL.md), de un motivo de cinco notas a una música que se repite sin corte en el juego. Para la historia, [`game-story`](claude-code/skills/game-story/SKILL.md) va de una idea pequeña al plan y las primeras escenas, [`script-judge`](claude-code/skills/script-judge/SKILL.md) la puntúa con pruebas y [`dialogue-judge`](claude-code/skills/dialogue-judge/SKILL.md) comprueba si se reconoce a cada personaje sin ver su nombre. Para decorados en 3D, [`blender-to-unreal`](claude-code/skills/blender-to-unreal/SKILL.md) va del plano a un nivel medido.

Para el arte, [`jrpg-art`](claude-code/skills/jrpg-art/SKILL.md) va de tres direcciones a una pantalla terminada, con un programa que mide y cinco jueces que miran.

Para producir en 2D, cinco skills llevan el arte hasta el juego: [`sprite-2d`](claude-code/skills/sprite-2d/SKILL.md) (personajes, objetos, iconos y efectos a partir de un dibujo aprobado), [`animate-2d`](claude-code/skills/animate-2d/SKILL.md) (un clip por acción, y se rehace solo el fotograma roto), [`map-2d`](claude-code/skills/map-2d/SKILL.md) (mapas y escenas con colisiones y una prueba jugable), [`playable-2d`](claude-code/skills/playable-2d/SKILL.md) (un minijuego en un solo HTML) y [`code-art-2d`](claude-code/skills/code-art-2d/SKILL.md) (dibujos con código cuando no hay generador de imágenes). Valen con cualquier generador: mira [`2d-image-generation.md`](claude-code/docs/2d-image-generation.md), en inglés.

De otros autores también hay: sensación de impacto (`juice-scan`, `juice-apply`), efectos de sonido (`sfxwright`), 28 skills `blender-*`, guías de Godot y Roblox (`scenario-*`), agua, cielo y sombras en `threejs-*`, revisión de tráiler y de la ficha de Steam, y dos skills de píxel. Cada descripción ocupa algo de contexto: borra las carpetas que no necesites.

## Crédito y licencia

El estudio es obra de **[Donchitos](https://github.com/Donchitos/Claude-Code-Game-Studios)** (MIT). Nosotros añadimos la versión para Codex, `game-voices`, `game-music`, `game-story`, `jrpg-art`, `script-judge`, `dialogue-judge`, `blender-to-unreal`, los tutoriales, los ejemplos y la galería. Las cinco skills de producción 2D adaptan el método de [agent-sprite-forge](https://github.com/0x0funky/agent-sprite-forge), de **0x0funky** (MIT); mira [NOTICE.md](NOTICE.md). El origen de cada skill está en [SOURCES.md](SOURCES.md). También incluimos copias revisadas, fijadas a un commit, de: [game-juice](https://github.com/m4bwav/game-juice) (Mark Rogers, MIT), [sfxwright](https://github.com/m4bwav/sfxwright) (Mark Rogers, MIT), [blender-skills](https://github.com/EL4CTEO/blender-skills) (EL4CTEO, MIT), [scenario-labs/skills](https://github.com/scenario-labs/skills) (Scenario Inc., MIT), [indie-game-marketing-skills](https://github.com/GarrettPetersen/indie-game-marketing-skills) (GarrettPetersen, MIT), [threejs-complete-set-of-skill](https://github.com/linegel/threejs-complete-set-of-skill) (Three.js WebGPU Skill Pack contributors, ISC), [pixelfx](https://github.com/patch-gg/pixelfx) (Patch, Hugo Duprez, MIT), [codixel](https://github.com/mankidev/codixel) (mankidev, MIT). Cada carpeta conserva su licencia. Si te sirven, dales también una estrella a los originales.

- **Código y textos:** MIT. Mira [LICENSE](LICENSE).
- **Capturas, personajes y retratos:** © Stratoma AI, fuera de la licencia MIT. Están aquí para enseñar el resultado. No los uses en tu juego. Haz los tuyos, que es lo divertido.
- **Voces:** muestras hechas con IA, y no para reutilizar. [Con qué herramienta se hizo cada una](LICENSE-ASSETS.md).
- La lámina de la campanera se hizo con [agent-sprite-forge](https://github.com/0x0funky/agent-sprite-forge), de 0x0funky (MIT).

¿Has hecho algo con esto? Abre un issue con el enlace. Queremos jugarlo.
