# 10. De una idea pequeña a una escena

[English](../en/10-from-idea-to-scene.md) · [Todos los tutoriales](../../LEEME.md#tutoriales)

> Ejecuta las órdenes desde la carpeta `ai-game-studio-skills`, en una terminal nueva. Solo hace falta Python 3.

Tienes una frase. Al final tendrás el plan de una historia, un giro que estaba a la vista todo el rato y una escena con diálogo, planos, música y silencio.

![Los siete pasos: idea, regla, giros, pistas, lectores en frío, escena y jueces](../img/story-steps-es.webp)

Skill: [`game-story`](../../claude-code/skills/game-story/SKILL.md). En Claude Code:

```text
/game-story una estación donde puedes dejar el cansancio en la consigna. 20 minutos, RPG de acción.
```

En Codex: *«Usa gamestudio-game-story con esta idea…»* y el mismo texto.

La idea la inventamos para esta página. El resultado está en dos archivos, en inglés: [el plan](../../examples/game-story/left-luggage.md) y [dos escenas](../../examples/game-story/left-luggage-scenes.txt). Nadie lo ha construido, jugado ni juzgado.

Hay otro ejemplo más largo, en español: [La nueva](../../examples/game-story/la-nueva.md), de 30 minutos, con [todas sus escenas](../../examples/game-story/la-nueva-escenas.txt). La escribieron agentes con esta skill, y su primera página dice lo que no le gustó a un juez. [The Last Channel](../../examples/game-story/last-channel.md), en inglés, es una página con otro tipo de precio.

## 1. Tres preguntas, con respuesta

El agente hace tres como mucho, todas juntas, y propone las respuestas. Tú las corriges.

| Pregunta | Lo que podría proponer |
|---|---|
| ¿Quién tiene más que perder si es verdad? | Nela, de 19 años, que atiende el mostrador. O alguien a quien quiere |
| ¿Qué sentimos al final que no sentíamos al principio? | Vergüenza de habernos reído de alguien |
| ¿Cuánto dura y qué hacen las manos? | 20 minutos. Atender la cola, pelear, descansar en el mostrador |

## 2. Una regla y un coste

> **Regla**, a la vista desde el principio: dejas el cansancio, alguien firma el resguardo y sales ligero.
>
> **Coste**, escondido hasta el giro: no desaparece. Lo duerme quien firma.
>
> **Lo que dicen todos:** «Eso va para atrás».

Nadie miente. Repiten lo que resulta cómodo. Entre lo que se dice y lo que es verdad queda un hueco, y ahí cabe el giro.

## 3. Tres giros, y dos a la basura

| Candidato | ¿Por quién sentimos otra cosa? | |
|---|---|---|
| Una criatura se come el cansancio en la trastienda | Por nadie | Fuera: solo es un dato |
| La jefa de estación vende el sueño | Por Odile, un poco | Fuera: necesita una segunda regla |
| El abuelo vago firma todos los resguardos y lo duerme todo | Por Bruno, y por Nela, que usaba el mostrador a diario | **Dentro** |

El tercero también cambia el juego. El mostrador te devolvía las fuerzas gratis. Desde ese momento, no.

La [página de giros](../../claude-code/skills/game-story/references/twists.md), en inglés, tiene doce patrones, con juegos y películas para estudiar y cuándo falla cada uno. Los destripa todos.

## 4. Las personas, por lo que hacen

| | Cuando hay un problema |
|---|---|
| Nela | Cuenta y reparte tareas |
| Bruno | Pregunta por ti y ordena algo que ya estaba ordenado |
| Odile | Lee la norma en voz alta y mira el reloj |

No «gracioso», «bueno» y «estricta». Con un adjetivo no se escribe una frase.

## 5. Las pistas, revisadas por un programa

![Tres pistas, lo que pensamos de cada una y lo que era de verdad](../img/story-clues-es.webp)

Cada pista tiene otra razón para estar ahí:

| Pista | Lo que pensamos |
|---|---|
| Todos los resguardos van firmados con una «B.» | El cartel de la oficina dice *Baggage*, equipaje |
| Cuando descansas, se empaña el cristal de la trastienda | El viejo ronca |
| Bruno repite «una semana entera» y mira la cola | Admira a un hombre tan grande |

```bash
C=claude-code/skills/game-story/scripts/check_story.py
python3 $C examples/game-story/left-luggage.md
```

```text
7 scenes, 1 twists, 6 clues, 3 facts -> ok
```

Ahora rómpelo. Quita dos pistas:

```bash
mkdir -p out
sed '/^| c2 /d; /^| c3 /d' examples/game-story/left-luggage.md > out/broken.md
python3 $C out/broken.md
```

```text
FAIL: twist t1: 1 clue(s) before it, and it needs 2
7 scenes, 1 twists, 4 clues, 3 facts -> 1 to fix
```

Y ahora nadie le cuenta la verdad a Nela, pero ella sigue como si la supiera:

```bash
sed 's/| NELA: f1 | BRUNO: f1, ODILE/| - | BRUNO: f1, ODILE/' examples/game-story/left-luggage.md > out/broken.md
python3 $C out/broken.md
```

```text
FAIL: scene s6_half_past: NELA uses f1 and never learns it
7 scenes, 1 twists, 6 clues, 3 facts -> 1 to fix
```

También busca pistas que no se cobran nunca y escenas donde nadie quiere nada o nada se lo impide. Compara tablas. No sabe si la historia es buena, ni si la pista se ve en la escena.

Tu plan puede estar en español. Deja en inglés solo los títulos y las columnas de las cuatro tablas que lee el programa: están en las [plantillas](../../claude-code/skills/game-story/references/templates.md).

## 6. El combate que cuenta algo

El último bulto sin dueño nunca pega a Nela. Quiere que alguien firme por él. Le enseña la etiqueta y se le echa encima. Con cada golpe se hace más pequeño. A mitad deja de mirarla, va hacia la puerta de la trastienda y se cuela por debajo.

Hemos ganado. Los ronquidos se paran.

**Compruébalo:** cambia el bulto por un lobo. El final del combate deja de tener sentido, así que el combate contaba algo.

## 7. La escena

Primero la más dura, y en pantalla. Así se ve en un móvil de pie y tumbado:

![La misma escena en vertical y en horizontal, con un plano corto de la etiqueta](../img/story-frames-es.webp)

Este es el centro, traducido:

```text
[Vertical: del suelo hacia arriba. Una etiqueta, dos botas, el carro de equipajes donde está tumbado BRUNO y estanterías de resguardos que no se acaban.]
[Horizontal: Nela, pequeña, en la puerta, a la izquierda. Las estanterías llenan lo demás. Luego, un plano corto de la etiqueta.]
[Silencio: cinco segundos, sin música. El jugador solo puede andar, despacio.]
[BRUNO tiene la gorra en la cara y un bolígrafo en la mano. La etiqueta del último combate le cuelga de un botón. Ya está firmada: B. La tinta está fresca.]
[NELA recorre la estantería con el dedo. OAKES, UNA SEMANA. OAKES, UNA SEMANA. Los de abajo están marrones. Saca el primero.]
[Se puede leer: NELA. CUATRO DÍAS DE VIDA. NO SE DUERME. Y la misma B.]
NELA: Abuelo, ¿qué hora es? Tú siempre sabes qué hora es.
[Silencio: dos segundos. Coge aire. Mucho después, lo suelta.]
BRUNO: ¿Has dormido?
```

- **Nadie lo explica.** Lo dicen la etiqueta, la tinta y el resguardo más viejo.
- **Dos encuadres.** En vertical la etiqueta se ve, porque la cámara sube desde el suelo. En horizontal todo queda lejos y se pierde, así que lleva un plano corto para ella sola. Nuestra primera versión no lo tenía.
- **La pregunta ya estaba.** Bruno es el único que pregunta «¿Has dormido?». Dos escenas antes era buena educación.
- **La música espera.** Las cinco notas de Nela vuelven cuando ella tiene el bolígrafo, y por primera vez llegan al final.

[Cómo escribimos los planos, la música y el silencio](../../claude-code/skills/game-story/references/staging.md), en inglés.

## 8. Cinco jueces, y cada uno mira una cosa

Trama, giros y creatividad tienen un [workflow nuevo](../../claude-code/skills/game-story/scripts/story_judges.js). El guion y los diálogos van a los [jueces del tutorial 8](08-revision-de-guion.md).

Antes de escribir el giro, dos lectores en frío leen solo hasta ahí y dicen qué esperan. Si los dos lo adivinan, no sorprende. Si nada les parece raro, las pistas no se ven.

La prueba a ciegas de las voces necesita dos personajes con 25 frases cada uno, u 11 con `--samples 5 --blind 6`. *Left Luggage* no los tiene. En ese caso solo se juzgan las escenas.

No hay media. Se empieza por el juez que da la nota más baja.

Con otra herramienta, lee el workflow como una receta: cada `agent(...)` es una conversación nueva.

## Una ronda de verdad

Pasamos [La nueva](../../examples/game-story/la-nueva.md) por los tres jueces nuevos y dos lectores en frío. Eran cinco conversaciones nuevas del mismo modelo que la escribió. No sabían de quién era.

| Quién | Nota | Lo que dijo |
|---|---|---|
| Lectores en frío | los dos lo adivinaron, muy seguros | Sabían quién era ella, y también lo de la carta de él |
| Trama | 6,5 | Las puertas se suman, no se empujan una a otra |
| Giros | 6,3 | Emocionan (7,5) y casi no sorprenden (4) |
| Creatividad | 6,8 | La idea es propia. El cumpleaños al que faltó el padre, no |

Las 74 citas estaban en el texto. **La historia no llega a nuestro listón, que es un 7.** Y eso que ya la habíamos corregido una vez porque el giro se adivinaba.

Lo útil fue otra cosa. Nadie adivinó que quien lee la carta se queda con el recuerdo, así que Amparo no recuperará a su amiga. Ahí está el giro bueno. La dejamos sin arreglar para que puedas comparar el texto con lo que dijeron.

## Lo que no hemos conseguido

- **Nuestro propio RPG sacó un 6,5 sobre 10, y después otro 6,5**, en las dos rondas que hemos publicado. Nuestro listón era un 7.
- **Lo que no movió la nota:** doce retoques dentro de escenas que ya existían, y un plan nuevo para lo que faltaba.
- **Quién habla:** los lectores acertaron el 62 % de las veces. Queremos un 70 %.
- Nunca hemos puntuado dos veces el mismo texto, así que una décima puede ser ruido. Todos los jueces eran modelos de lenguaje.
- **Esta skill es lo que haríamos ahora. No hemos demostrado que funcione mejor.** Los tres jueces nuevos solo han puntuado una historia, una vez, y *Left Luggage* no tiene nota.

[Todos los números](08-revision-de-guion.md#nuestros-números). Si la usas y tu historia no mejora, cuéntanoslo en un issue. También sirve.

Antes de escribir, la [guía de oficio](oficio-de-guion.md). Cuando tengas diálogos, [ponles voz](01-voces.md).

Volver al [principio](../../LEEME.md)
