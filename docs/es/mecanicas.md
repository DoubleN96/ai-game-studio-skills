# Mecánicas que se tocan

[English](../en/mechanics.md) · [Jugarlas en la web](https://doublen96.github.io/ai-game-studio-skills/mecanicas.html)

Doce ideas pequeñas que cambian cómo se siente un juego. En la web, cada una tiene un interruptor para jugarla con y sin.

Los valores son puntos de partida: los que usa la demostración y, en el combate, los del [tutorial 3](03-combate.md). No son leyes. Cambia uno, juega y vuelve a mirar.


## La parada
<!-- demo: parry -->
Espera el golpe y para justo antes de que llegue. Con aviso, el golpe se ve venir. Sin él, solo queda adivinar.

- **Fíjate:** Mira la barra de abajo: la zona amarilla es la ventana que perdona, y la marca es tu dedo.
- **Cuándo usarla:** Duelos, jefes y combates por turnos en los que no quieres que el jugador se quede mirando.
- **Cuidado:** Si hay muchos enemigos a la vez o el sonido llega tarde, como en unos cascos sin cable. Da siempre otra forma de defenderse.
- **Valores:** ventana de 180 ms · aviso de 650 ms, nunca menos de 200 · ritmo variable, para que no se pare de memoria
- **En el repositorio:** [Tutorial 3, combate](03-combate.md) · [fighting](../../claude-code/genres/chipsets/fighting.md) · [soulslike](../../claude-code/genres/chipsets/soulslike.md)


## El golpe que pesa
<!-- demo: hit -->
El mismo golpe dos veces. En uno, el mundo se para un instante, el muñeco se aplasta y saltan chispas.

- **Fíjate:** Baja la pausa a cero y verás que la sacudida sola no pesa. Es la pausa la que convence.
- **Cuándo usarla:** Cualquier impacto importante: un martillazo, un remate, una caída.
- **Cuidado:** En cada golpe de una ráfaga: cansa. Para solo a quien pega y a quien recibe, y sigue leyendo los mandos durante la pausa.
- **Valores:** pausa de 30 a 40 ms si es ligero, 65 si es fuerte, 110 a 150 en un remate · sacudida de 200 a 260 ms · destello de 50 ms, y nunca más de tres por segundo
- **En el repositorio:** [Tutorial 3, combate](03-combate.md) · [hit-feel](../../examples/hit-feel/) · [team-combat](../../claude-code/skills/team-combat/SKILL.md)


## Coyote time y salto guardado
<!-- demo: coyote -->
Corre solo; tú saltas. Puedes saltar un poco después de dejar el borde, y un poco antes de tocar el suelo.

- **Fíjate:** Las banderas señalan los saltos que se habrían perdido. Cuéntalas: casi nunca te habrías dado cuenta.
- **Cuándo usarla:** En todo juego con saltos. Es la ayuda más barata que existe.
- **Cuidado:** Si el margen se nota, sobra. Con más de unos 150 ms el personaje parece flotar.
- **Valores:** coyote de 100 ms · salto guardado de 120 ms · son puntos de partida: pruébalos en tu juego
- **En el repositorio:** [platformer · forgiving-jump](../../claude-code/genres/chipsets/platformer.md) · [endless-runner](../../claude-code/genres/chipsets/endless-runner.md)


## Doble salto
<!-- demo: double -->
Llega a la estrella. Mantén pulsado para subir más, y vuelve a pulsar en el aire.

- **Fíjate:** Cambia la fuerza de la caída. Un salto que cae más deprisa de lo que sube se controla mejor.
- **Cuándo usarla:** Para corregir en el aire, para explorar hacia arriba o como llave que abre sitios ya vistos.
- **Cuidado:** Si el nivel se mide en saltos exactos: el segundo salto se salta también tu diseño.
- **Valores:** el segundo salto, al 85 % del primero · la caída, 1,8 veces más fuerte que la subida
- **En el repositorio:** [metroidvania](../../claude-code/genres/chipsets/metroidvania.md) · [platformer · jump-control](../../claude-code/genres/chipsets/platformer.md)


## Golpes al compás
<!-- demo: beat -->
Toca en cada pulso. Con la ayuda, todo el decorado late; sin ella, solo queda contar.

- **Fíjate:** Cada punto es uno de tus golpes: a la izquierda, pronto; a la derecha, tarde. Si todos caen al mismo lado, mueve el retraso.
- **Cuándo usarla:** Juegos de ritmo, y también remates y menús que caen en la música sin exigir nada.
- **Cuidado:** Si acertar es obligatorio y no se puede calibrar el retraso, dejas fuera a quien juega con cascos sin cable.
- **Valores:** ventana de ±90 ms · mide con el reloj del audio, no con los fotogramas · ofrece calibrar
- **En el repositorio:** [rhythm](../../claude-code/genres/chipsets/rhythm.md) · [game-music](../../claude-code/skills/game-music/SKILL.md)


## Seguir o plantarse
<!-- demo: luck -->
Cada escalón paga más y puede hundirse. Baja otro, o sube con lo que llevas.

- **Fíjate:** Esconde las probabilidades y fíjate en lo que cambia: ya no decides, apuestas a ciegas.
- **Cuándo usarla:** Minas, pesca, mazmorras: donde haya algo que perder y un sitio al que volver.
- **Cuidado:** Nunca con dinero de verdad. Y si enseñas un número, que sea el mismo que usa el código.
- **Valores:** riesgo del 8 % que sube 6 puntos por escalón · el valor esperado te dice cuándo deja de compensar
- **En el repositorio:** [mining · greedy](../../claude-code/genres/chipsets/mining.md) · [fishing](../../claude-code/genres/chipsets/fishing.md)


## Curva de dificultad
<!-- demo: curve -->
Esquiva lo que cae durante cuarenta segundos. La gráfica es la partida: sube, afloja y vuelve a subir.

- **Fíjate:** Apaga la curva y tendrás la dificultad media desde el primer segundo. No hay más peligro en total, pero cuesta más entrar.
- **Cuándo usarla:** Al ordenar niveles, oleadas o jefes. Dibuja la curva antes que los niveles.
- **Cuidado:** Una cuesta sin descansos agota. Un descanso demasiado largo aburre.
- **Valores:** empieza al 15 % · descansos de un tercio · el descanso, justo después de cada pico
- **En el repositorio:** [difficulty-curve](../../claude-code/docs/templates/difficulty-curve.md) · [balance-check](../../claude-code/skills/balance-check/SKILL.md)


## Números que crecen
<!-- demo: idle -->
Toca para sumar y compra prensas que sumen por ti. La pantalla se llena de lo que has ganado.

- **Fíjate:** Apágalo: el número crece igual, pero no sabes para qué. Lo que engancha es ver la próxima compra.
- **Cuándo usarla:** Incrementales, y la economía de cualquier juego con mejoras.
- **Cuidado:** Si el precio crece poco, comprar deja de ser una decisión. Si crece mucho, solo queda esperar.
- **Valores:** cada compra cuesta 1,15 veces la anterior · enseña siempre cuánto falta para la próxima
- **En el repositorio:** [idle-incremental](../../claude-code/genres/chipsets/idle-incremental.md) · [economy-model](../../claude-code/docs/templates/economy-model.md)


## Cámara que se adelanta
<!-- demo: camera -->
Corre y salta las púas. La cámara enseña más de lo que viene que de lo que dejas atrás.

- **Fíjate:** El plano de arriba enseña el truco: el recuadro es lo que ves. Quita la anticipación y las púas llegan sin avisar.
- **Cuándo usarla:** Todo lo que se mueve deprisa: plataformas, carreras, persecuciones.
- **Cuidado:** En salas que caben en la pantalla, deja la cámara quieta. Y si se mueve demasiado, marea.
- **Valores:** anticipación de 150 px, un cuarto de la pantalla · suavizado de 0,35 s · zona muerta de 40 px
- **En el repositorio:** [platformer · look-ahead](../../claude-code/genres/chipsets/platformer.md) · [metroidvania · room-camera](../../claude-code/genres/chipsets/metroidvania.md)


## Romper en pedazos
<!-- demo: break -->
Toca el muro. Detrás hay algo encendido.

- **Fíjate:** Sin fragmentos, el ladrillo desaparece y no ha pasado nada. Con ellos, sabes desde dónde has pegado.
- **Cuándo usarla:** Muros, cajas y jefes. Mejor si el agujero sirve para algo: pasar, encontrar, dejar caer.
- **Cuidado:** En un móvil, los trozos cuestan. Pon un tope y borra los más viejos.
- **Valores:** nueve trozos por ladrillo · salen en la dirección del golpe · 160 a la vez como mucho en esta página
- **En el repositorio:** [sandbox · breaks-with-weight](../../claude-code/genres/chipsets/sandbox.md) · [sprite-2d](../../claude-code/skills/sprite-2d/SKILL.md)


## Debilidad y guardia rota
<!-- demo: turns -->
Prueba los tres ataques y busca el que le duele. Cuando se le acaban los escudos, pierde el turno y recibe el doble.

- **Fíjate:** Sin guardia, los tres botones son el mismo. Con ella, el orden de los ataques importa.
- **Cuándo usarla:** Combates por turnos en los que atacar siempre igual es la mejor opción. Esto lo arregla.
- **Cuidado:** Si hay que adivinar la debilidad cada vez, es una lotería. Recuérdala en pantalla en cuanto se descubra.
- **Valores:** tres escudos · daño por dos con la guardia rota · avisa del golpe grande un turno antes
- **En el repositorio:** [turn-based-jrpg](../../claude-code/genres/chipsets/turn-based-jrpg.md) · [balance-check](../../claude-code/skills/balance-check/SKILL.md)


## Capas de profundidad
<!-- demo: layers -->
Pasea por la calle. Lo cercano pasa deprisa, lo lejano casi no se mueve, y el desenfoque dice dónde mirar.

- **Fíjate:** Apágalo: el dibujo es el mismo, pero todo queda pegado al cristal.
- **Cuándo usarla:** Píxel en escenarios con fondo: pueblos, bosques, puertos. Es la base del estilo que se suele llamar HD-2D.
- **Cuidado:** Con mucho desenfoque no se lee el camino. En un móvil modesto, píntalo ya borroso en la imagen.
- **Valores:** cuatro planos como mínimo: algo muy cerca, el camino, un fondo a la vista y la lejanía · desenfoque solo fuera del camino
- **En el repositorio:** [map-2d](../../claude-code/skills/map-2d/SKILL.md) · [jrpg-art](../../claude-code/skills/jrpg-art/SKILL.md)
