# 8. Revisar un guion y sus diálogos

[English](../en/08-script-review.md) · [Todos los tutoriales](../../LEEME.md#tutoriales)

> Ejecuta las órdenes desde la carpeta `ai-game-studio-skills`, en una terminal nueva. Solo hace falta Python 3.

Al agente que ha escrito tu historia le parece emocionante. Así conseguimos nosotros una respuesta sincera, y esto fue lo que pasó al pedirla.

Hay dos jueces y no se mezclan. Uno mira la **historia**. El otro escucha las **conversaciones**. Las buenas frases tapan una escena hueca, y una buena escena tapa que todos hablan igual.

## 1. La historia

Skill: [`script-judge`](../../claude-code/skills/script-judge/SKILL.md).

- **Una escala fija y con anclas.** Un 7 es una buena película de estudio, que se rodaría casi como está. Un 5 es correcto, y un estudio pediría otra versión. Sin anclas, todo saca un 8. [La escala entera](../../claude-code/skills/script-judge/references/scale.md), en inglés.
- **Ocho criterios:** conflicto, subtexto, voces, humor, emoción, estructura, imagen y claridad.
- **Dos citas literales por nota**, una a favor y otra en contra. [Un programa](../../claude-code/skills/script-judge/scripts/check_quotes.py) las busca en el texto. Si la cita es inventada, la nota no vale.
- **Un lector por capítulo y otro para el arco.** No se ven entre ellos.
- **Un juez final que corrige.** Nada de medias: abre los textos, comprueba las escenas que más pesan y explica cada nota que cambia.
- **Jueces nuevos en cada ronda.** No ven las notas de antes ni saben qué has arreglado.

En Claude Code: `/script-judge design/guion/`. El [workflow](../../claude-code/skills/script-judge/scripts/script_judge.js) recibe tus archivos en `args`. Con otra herramienta, léelo como una receta: cada `agent(...)` es una conversación nueva.

¿Está la cita de verdad? Prueba el programa con un veredicto pequeño, de dos citas:

```bash
mkdir -p out
echo '[{"quote": "Nobody touch the panel."}, {"quote": "I am so afraid of lifts."}]' > out/verdict.json
python3 claude-code/skills/script-judge/scripts/check_quotes.py out/verdict.json examples/dialogue-judge/stuck-lift.txt
```

```text
NOT FOUND: I am so afraid of lifts.
1 of 2 quotes found
```

## 2. Las conversaciones

Skill: [`dialogue-judge`](../../claude-code/skills/dialogue-judge/SKILL.md).

El juez lee cada conversación **como si la oyera en un bar**. ¿Esto lo diría una persona? ¿Contesta a lo que le acaban de decir? Cada frase floja recibe un problema de una lista cerrada, y una frase nueva o `CUT` (quitar). La lista es cerrada para poder contar y descubrir tus manías.

Luego viene la prueba que más nos gusta: **¿quién habla?** Los lectores reciben unas frases de cada personaje con su nombre, y otras sin él.

Pruébala con [una escena que escribimos para esto](../../examples/dialogue-judge/stuck-lift.txt), en inglés: tres personas en un ascensor parado, y ninguna quiere que arranque.

```bash
B=claude-code/skills/dialogue-judge/scripts/blind_test.py
python3 $B prepare examples/dialogue-judge/stuck-lift.txt out/blind --samples 5 --blind 6
```

```text
3 characters, 18 blind lines -> out/blind/readers
```

Abre `out/blind/readers/samples.md` y `out/blind/readers/blind.md`, y adivina. O dáselos a un agente, en una conversación nueva:

```text
Abre solo samples.md y blind.md. Di quién dice cada frase de blind.md, solo por la manera de hablar.
Contesta a todas, en JSON: [{"n": 1, "who": "PELL"}, ...]
```

Guarda la respuesta como `out/answers.json` y cuenta:

```bash
python3 $B score out/blind/key.json out/answers.json
```

Sale el porcentaje de cada personaje, a quién confunden con quién y cuánto se acertaría al azar. No le des `key.json` al lector.

Con tu guion en español funciona igual: una línea por frase, `NOMBRE: lo que dice`.

## Nuestros números

Son de nuestro RPG en desarrollo, en diciembre de 2026. Todos los jueces eran modelos de lenguaje. Todavía no lo ha puntuado ninguna persona.

**La historia: 6,5 y otra vez 6,5.** Nuestro listón era un 7.

| Parte | Ronda 1 | Ronda 2 |
|---|---|---|
| Capítulo 1 | 6,7 | 6,7 |
| Capítulo 2 | 6,4 | 6,3 |
| Capítulo 3 | 6,6 | 6,8 |
| Capítulo 4 | 6,8 | 6,7 |
| Plan de lo que falta | 5,8 | 5,9 |
| **Conjunto** | **6,5** | **6,5** |

Entre las dos hicimos doce retoques que había pedido el primer juez: una decisión que ahora cuesta algo, frases que explicaban de más, escenas que acaban antes. También rehicimos el plan. Puede que las escenas sean mejores. La nota no se movió.

Nunca hemos puntuado dos veces el mismo texto, así que no sabemos cuánto de una décima es ruido. No celebres una décima.

**Las conversaciones: 7, 7, 7 y 7,3**, una nota por capítulo. La misma manía salió en los cuatro: demasiadas cajas acaban en una frase corta e ingeniosa, y así todos llevan el mismo compás.

**Quién habla: 62 % de aciertos.** Ocho personajes, 120 frases y tres lectores. Al azar sería un 12,5 %. El mejor personaje llegó al 91 % y el peor se quedó en el 40 %. Ese es protagonista. Los lectores confundían una y otra vez a nuestras dos protagonistas, porque las dos hacen preguntas cortas y secas.

**Lo que hemos aprendido:**

- **Retocar no subió la nota.** Los dos jueces dijeron que los momentos más duros pasan fuera de escena, o los cuenta alguien después.
- **Por eso lo siguiente que probamos es escribir las escenas que habíamos evitado.** Aún no tenemos resultado. Cuando lo haya, estará aquí, también si es malo.
- Un juez que dice que no sirve aunque el número no se mueva. Nos dio una lista, y en orden.

## Lo que no hace

No se ríe, no se aburre y no llora. Encuentra una escena vacía y dos personajes con la misma voz. Para saber si la historia le importa a alguien, siéntate al lado de una persona y mírale la cara.

Antes de juzgar, escribe: la [guía de oficio](oficio-de-guion.md) tiene las siete ideas que miramos en cada capítulo. Si solo tienes una idea, [empieza por el tutorial 10](10-de-idea-a-escena.md).

Volver al [principio](../../LEEME.md)
