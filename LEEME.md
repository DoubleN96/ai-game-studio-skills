# Skills de videojuegos (Claude Code Game Studios)

Un juego hecho casi entero por agentes de IA: [Marea Chispa](https://stratomai.itch.io/marea-chispa). Este repo contiene las skills y el workflow con que se construyó.

Origen: https://github.com/Donchitos/Claude-Code-Game-Studios (licencia MIT, ver LICENSE). Esta carpeta es una copia + la versión adaptada para Codex.

## Claude Code
Copia `claude-code/*` dentro de la carpeta `.claude/` de tu proyecto (o de `~/.claude/` para tenerlas siempre) y `CLAUDE.md` en la raíz del proyecto. Luego en Claude Code: `/brainstorm`, `/quick-design`, `/prototype`, `/team-combat`, `/balance-check`, `/playtest-report`, `/launch-checklist`... (unas 78 skills, más agentes y reglas).

## Codex (OpenAI)
Copia las carpetas de `skills-codex/` a `~/.codex/skills/` (ya llevan el prefijo `gamestudio-`). Reinicia Codex y pídele, por ejemplo: «usa gamestudio-brainstorm para proponer 3 juegos tipo survivors».

## Consejo
Empieza por brainstorm → quick-design → scope-check → prototype → playtest-report.

## Qué más hay
- [Pixel art con GPT, Gemini y código, comparados](docs/es/comparativa-pixel-art.md) ([in English](docs/en/pixel-art-comparison.md)).
- `workflows/multi-agent-game-build.example.js`: ejemplo anonimizado del workflow multiagente con el que construimos el juego (dueños por ficheros disjuntos + 3 jugadores de prueba + 2 rondas + entrega). Sirve de plantilla para la herramienta Workflow de Claude Code.
- Skills de vídeo/medios de terceros que usamos (no se redistribuyen aquí, instálalas desde su origen): [HyperFrames](https://github.com/heygen-com/hyperframes), [Remotion](https://github.com/remotion-dev/skills), [Manim](https://github.com/3b1b/manim).

## Cómo trabajamos (resumen)
1. Un orquestador (Claude Code) reparte; Codex (GPT-6.3 Astra, esfuerzo medio) escribe el código; Google Flow genera imágenes y música.
2. Ejecutar Codex sin interfaz: `codex exec --dangerously-bypass-approvals-and-sandbox -m gpt-6.3-astra -c model_reasoning_effort=medium "<tarea>" </dev/null` (cerrar stdin o se cuelga).
3. Cada ronda: varios agentes construyen en paralelo y 3 jugadores de prueba lo juegan y reportan fallos antes de entregar.
4. Móvil: Capacitor (Android) + PWA para iPhone. Cofres con probabilidades visibles y sin vender moneda del gacha (exigido por las tiendas).
