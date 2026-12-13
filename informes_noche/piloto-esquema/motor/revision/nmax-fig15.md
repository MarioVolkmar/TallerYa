<!-- json 4a40fad914db -->
# Revisión rápida · nmax-fig15

Guardabarros · Yamaha NMAX 155 · catálogo nmax-bbe4 fig. 15 · página `motor/nmax-fig15.html`

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 4 avisos.
  - aviso: armado transparente: 14·14 y 15·15 muy juntos (4.4 px de radio); solo se ven al tocar la pieza
  - aviso: regresión: «torque» aparecía 8 vez(es) antes de la corrección y ahora 4; revisa que no se perdiera un aviso o un paso
  - aviso: regresión: «manual de servicio» aparecía 8 vez(es) antes de la corrección y ahora 4; revisa que no se perdiera un aviso o un paso
  - aviso: pasos[4]: «las tapas», pero el catálogo trae 1
- Medición: Bloqueantes: ninguno · Medible APRUEBA · Notas estimadas (criterios medibles): 6: 5 · 8: 5.0 · 9: 4.3 · 10: 5.0 · 11: 4.7 · 12: 4.8  → promedio 4.8

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 Guardabarros delantero ×1 · 2 Sello del guardabarros delantero ×1 · 3 Tornillos del guardabarros delantero ×4 · 4 Guardabarros interior ×1 · 5 Remaches del guardabarros interior ×8 · 6 Guardabarros trasero ×1 · 7 Tornillos del guardabarros trasero ×2 · 8 Tornillos de atrás del guardabarros ×2 · 9 Plancha de abajo del guardabarros ×1 · 10 Tornillos de la plancha ×3 · 11 Tapa de la bocallave ×1 · 12 Cerradura de emergencia del asiento ×1 · 13 Soporte de la cerradura ×1 · 14 Tornillo del soporte de la cerradura ×1 · 15 Tuerca de resorte del soporte ×1 · 16 Calcomanías del guardabarros ×2

## Grupos (nombre (id); tornillería aparte)
- **Guardabarros delantero** [delantero]: Guardabarros delantero (1), Sello del guardabarros delantero (2), Calcomanías del guardabarros (16) · Tornillos del guardabarros delantero (3)
- **Guardabarros interior** [interior]: Guardabarros interior (4) · Remaches del guardabarros interior (5)
- **Plancha de abajo** [plancha]: Plancha de abajo del guardabarros (9) · Tornillos de la plancha (10)
- **Cerradura de emergencia del asiento** [cerradura]: Tapa de la bocallave (11), Cerradura de emergencia del asiento (12), Soporte de la cerradura (13) · Tornillo y tuerca del soporte de la cerradura (14, 15)
- **Guardabarros trasero** [trasero]: Guardabarros trasero (6) · Tornillos del guardabarros trasero (7, 8)

## Desarme
1. Guardabarros delantero. Moto en el caballete central, en piso plano. Quita los cuatro tornillos (3), dos por barra de la horquilla, y baja el guardabarros (1) hacia adelante sin rayarlo. Al armar: tornillos parejos, sin apretar de más.
2. Guardabarros interior. Sin el delantero (paso 1) llegas mejor; gira el manubrio para alcanzar cada uno. Saca los ocho remaches (5): hunde el pasador del centro y tira de la cabeza. Sale el interior (4). Al armar: remache partido, nuevo.
3. Plancha de abajo. Por debajo del guardabarros trasero (6), quita los tres tornillos (10) y saca la plancha (9). Al armar: son tornillos de rosca para plástico; apriétalos suave para no barrer el hueco.
4. Cerradura de emergencia (taller). Contacto apagado; abre y quita asiento y baúl (fig. 20). Saca la tapa (11), suelta la guaya (fig. 20), quita el tornillo (14) (con su tuerca (15) de resorte) y salen el soporte (13) y la cerradura (12). Al armar: prueba la llave mecánica.
5. Guardabarros trasero (taller). Sin baúl (fig. 20) ni las tapas laterales y del stop (fig. 16), desconecta la luz de la placa si va en él (fig. 37). Quita los dos tornillos (7) y los dos de atrás (8); saca el guardabarros (6) hacia arriba sin forzar cables.

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **1 · Guardabarros delantero** · cambia · facil · FENDER, FRONT · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando, que
  - que: La tapa pintada, del color de la moto, que va sobre la rueda delantera, atornillada a las dos barras de la horquilla.
  - sirve: Ataja el agua, el barro y las piedras que levanta la llanta y no deja que lleguen a la horquilla, al escudo y a ti.
  - porque: Rajado se puede pegar por dentro si la grieta es corta; partido o con un hueco roto, nuevo (viene pintado; el código cambia con el color).
  - cuando: Míralo al lavar la moto: grietas junto a los tornillos.
  - fallas: golpe: Una caída o un andén lo rajan.; maluso: Tornillos apretados de más rajan el plástico alrededor del hueco.
  - sintomas: Barro en las barras de la horquilla después de lluvia.; Traqueteo adelante al pasar huecos.; Grieta junto a un tornillo.
  - arrastra: Guardabarros flojo → vibra → toca la llanta en un hueco.
  - conecta: 3, 2, 16 · efectos: 0
- **2 · Sello del guardabarros delantero** · cambia · facil · SEAL · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando, que
  - que: La tira delgada pegada al guardabarros (1), junto a una barra de la horquilla (el catálogo solo dice «seal»).
  - sirve: Rellena la luz entre el plástico y la barra para que no rocen ni suenen, aprox.
  - porque: Despegada, nueva: es barata.
  - cuando: Mírala cuando quites el guardabarros.
  - fallas: edad: El pegante se seca y se despega.
  - sintomas: Traqueteo adelante.; Tira despegada o perdida.
  - arrastra: Sello perdido → el plástico roza la barra → ruido y marca en el plástico.
  - conecta: 1 · efectos: 0
- **3 · Tornillos del guardabarros delantero** · reutiliza · facil · BOLT · 4 piezas · aprox.: sirve, sintomas, fallas, porque, que
  - que: Los cuatro tornillos que unen el guardabarros (1) a la horquilla, dos por barra.
  - sirve: Lo sostienen firme sobre la rueda.
  - porque: Sanos se vuelven a poner; con la rosca dañada, nuevos. Al armar: torque del manual de servicio, no a ojo.
  - cuando: Cada 6.000 km o 6 meses: que el taller compruebe las fijaciones del chasis (fila 13, pág. 9-5).
  - fallas: maluso: Apretados de más rajan el plástico; flojos, se pierden con la vibración.
  - sintomas: Guardabarros que vibra.; Tornillo flojo o perdido.
  - arrastra: Tornillo perdido → el guardabarros vibra → se raja en el hueco.
  - conecta: 1 · efectos: 0
- **4 · Guardabarros interior** · cambia · facil · FENDER, INNER · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando, que
  - que: La pieza de plástico negro detrás de la rueda delantera, bajo el escudo de piernas, con una rejilla.
  - sirve: Ataja lo que la llanta lanza hacia atrás y protege lo que va dentro del escudo y adelante del motor.
  - porque: Rajado o sin orejas, nuevo; no se pega bien porque trabaja con vibración.
  - cuando: Míralo al lavar la moto o al quitar el guardabarros delantero.
  - fallas: golpe: Una piedra o un hueco fuerte lo rajan.; maluso: Remaches partidos que no se cambian lo dejan flojo.
  - sintomas: Barro dentro del escudo y en el piso.; Ruido de plástico suelto adelante.; Pieza rajada o caída de un lado.
  - arrastra: Interior flojo → suena y se mueve → se raja en las orejas.
  - conecta: 5 · efectos: 0
- **5 · Remaches del guardabarros interior** · cambia · facil · RIVET · 8 piezas · aprox.: sirve, sintomas, fallas, porque, cuando, que
  - que: Los ocho remaches de plástico, de pasador central, que sujetan el guardabarros interior (4).
  - sirve: Lo sujetan sin tornillos: salen y entran a mano.
  - porque: Partido, nuevo: es barato y se pone a mano.
  - cuando: Cada vez que quites el guardabarros interior.
  - fallas: maluso: Se parten si se hace palanca sin hundir el pasador.; edad: El plástico se reseca y se quiebra.
  - sintomas: Interior flojo.; Remache sin cabeza o perdido.
  - arrastra: Remache perdido → el interior se suelta de un lado → vibra y se raja.
  - conecta: 4 · efectos: 0
- **6 · Guardabarros trasero** · cambia · taller · FENDER, REAR · 1 pieza · aprox.: sirve, sintomas, fallas, porque, que
  - que: La bandeja grande de plástico negro bajo el asiento y el baúl, con la cola que baja sobre la rueda trasera.
  - sirve: Ataja el agua y el barro de la rueda trasera, sostiene la cerradura de emergencia (12) y la plancha (9) y cierra por debajo lo que va bajo el asiento.
  - porque: Rajado de verdad, nuevo; una grieta corta lejos de los tornillos se puede pegar por dentro.
  - cuando: Cada 6.000 km o 6 meses: que el taller compruebe las fijaciones del chasis (fila 13, pág. 9-5).
  - fallas: golpe: Una caída de lado la raja.; maluso: Exceso de carga sobre la cola la parte.
  - sintomas: Barro dentro del baúl o bajo el asiento.; Traqueteo atrás.; Grieta en la cola o junto a un tornillo.
  - arrastra: Guardabarros rajado → entra agua bajo el asiento → se moja el baúl y la cerradura se oxida.
  - conecta: 7, 8, 9, 12, 15 · efectos: 0
- **7 · Tornillos del guardabarros trasero** · reutiliza · taller · BOLT · 2 piezas · aprox.: sirve, sintomas, fallas, porque, que
  - que: Los dos tornillos de la bandeja: uno adelante y otro abajo, junto a la cola.
  - sirve: Unen el guardabarros trasero (6) al chasis, aprox.
  - porque: Sanos se vuelven a poner. Al armar: torque del manual de servicio, no a ojo.
  - cuando: Cada 6.000 km o 6 meses: que el taller compruebe las fijaciones del chasis (fila 13, pág. 9-5).
  - fallas: maluso: Apretados de más rajan el plástico.
  - sintomas: Guardabarros flojo.; Tornillo perdido.
  - arrastra: Tornillo flojo → la bandeja vibra → se raja en el hueco.
  - conecta: 6 · efectos: 0
- **8 · Tornillos de atrás del guardabarros** · reutiliza · taller · BOLT · 2 piezas · aprox.: sirve, sintomas, fallas, porque, que
  - que: Los dos tornillos de la parte de atrás, arriba, del guardabarros trasero (6).
  - sirve: Sostienen la cola del guardabarros.
  - porque: Sanos se vuelven a poner. Al armar: torque del manual de servicio, no a ojo.
  - cuando: Cada 6.000 km o 6 meses: que el taller compruebe las fijaciones del chasis (fila 13, pág. 9-5).
  - fallas: maluso: Apretados de más rajan el plástico.
  - sintomas: Cola que vibra.; Tornillo perdido.
  - arrastra: Tornillo perdido → la cola vibra → se raja.
  - conecta: 6 · efectos: 0
- **9 · Plancha de abajo del guardabarros** · cambia · facil · FENDER 2 · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando, que
  - que: La plancha de plástico atornillada por debajo del guardabarros trasero (6) (el catálogo la llama «fender 2»).
  - sirve: Cierra por debajo la bandeja: el agua de la rueda trasera no sube a la cerradura (12) ni bajo el asiento.
  - porque: Rajada o perdida, nueva.
  - cuando: Mírala al lavar la moto.
  - fallas: golpe: Una piedra la raja.; maluso: Tornillos barridos la dejan colgando.
  - sintomas: Barro en la cerradura o bajo el asiento.; Plancha que suena o cuelga.
  - arrastra: Plancha perdida → el agua sube → la cerradura se oxida.
  - conecta: 10, 6 · efectos: 0
- **10 · Tornillos de la plancha** · reutiliza · facil · SCREW,TAPPING · 3 piezas · aprox.: sirve, sintomas, fallas, porque, cuando, que
  - que: Los tres tornillos de rosca para plástico de la plancha de abajo (9).
  - sirve: La sujetan al guardabarros trasero.
  - porque: Sanos se vuelven a poner; si el hueco está barrido, un tornillo un poco más grueso o la pieza nueva.
  - cuando: Cuando quites la plancha.
  - fallas: maluso: Apretados de más barren el hueco del plástico.
  - sintomas: Plancha floja.; Tornillo que gira sin apretar.
  - arrastra: Hueco barrido → la plancha cuelga → se pierde.
  - conecta: 9 · efectos: 0
- **11 · Tapa de la bocallave** · cambia · facil · CAP, ROTOR · 1 pieza · aprox.: sintomas, fallas, porque, cuando, que
  - que: La tapa redonda de caucho que cierra la bocallave de la cerradura de emergencia (12), por debajo del guardabarros.
  - sirve: No deja entrar agua ni barro a la cerradura.
  - porque: Perdida o rajada, nueva: protege la cerradura.
  - cuando: Mírala cuando uses la llave mecánica y déjala siempre puesta: el manual lo pide (pág. 6-17).
  - fallas: edad: El caucho se reseca y se pierde.
  - sintomas: Tapa perdida.; Bocallave con barro.
  - arrastra: Tapa perdida → entra barro → la cerradura se traba.
  - conecta: 12 · efectos: 0
- **12 · Cerradura de emergencia del asiento** · cambia · taller · ROTOR COMP. · 1 pieza · aprox.: sintomas, fallas, porque, cuando, que
  - que: El cilindro con bocallave, arriba adelante del guardabarros trasero (6), que tira del seguro del asiento por una guaya (fig. 20).
  - sirve: Abre el asiento con la llave mecánica cuando la llave inteligente no puede, por ejemplo con la batería descargada.
  - porque: Pegada, primero lubricante para cerraduras; si no gira, nueva. Nunca la fuerces con otra llave.
  - cuando: Pruébala con la llave mecánica de vez en cuando, para que no te falle el día que la batería se descargue.
  - fallas: humedad: El agua y el barro la oxidan si falta la plancha de abajo.; edad: Sin uso por años se pega.
  - sintomas: La llave mecánica entra dura o no gira.; El asiento no abre con la llave mecánica.
  - arrastra: Cerradura oxidada → no gira → con la batería descargada no puedes abrir el asiento.
  - conecta: 11, 13, 14, 6 · efectos: 0
- **13 · Soporte de la cerradura** · reutiliza · taller · STAY, LOCK · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando, que
  - que: La platina de acero que sostiene la cerradura de emergencia (12) sobre el guardabarros.
  - sirve: La mantiene firme en su sitio mientras giras la llave.
  - porque: Sano se vuelve a poner; doblado, nuevo.
  - cuando: Cuando cambies la cerradura.
  - fallas: maluso: Forzar la llave lo dobla.
  - sintomas: La cerradura se mueve al girar la llave.; Platina doblada.
  - arrastra: Soporte doblado → la cerradura se mueve → la llave no alcanza a soltar el seguro.
  - conecta: 12, 14, 15 · efectos: 0
- **14 · Tornillo del soporte de la cerradura** · reutiliza · taller · BOLT, FLANGE · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando, que
  - que: El tornillo con brida que une el soporte (13) al guardabarros.
  - sirve: Mantiene firme la cerradura.
  - porque: Sano se vuelve a poner. Al armar: torque del manual de servicio, no a ojo.
  - cuando: Cuando cambies la cerradura.
  - fallas: maluso: Apretado de más barre la tuerca de resorte.
  - sintomas: Cerradura floja.
  - arrastra: Tornillo flojo → la cerradura se mueve → no abre el asiento.
  - conecta: 13, 15 · efectos: 0
- **15 · Tuerca de resorte del soporte** · cambia · taller · NUT, SPRING · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando, que
  - que: La tuerca de lámina, en U, que se mete a presión en una oreja del guardabarros trasero (6) y recibe el tornillo (14).
  - sirve: Le da rosca de acero al tornillo sobre el plástico.
  - porque: Abierta u oxidada, nueva: es barata.
  - cuando: Cuando cambies la cerradura.
  - fallas: maluso: Apretar de más la abre y pierde agarre.
  - sintomas: El tornillo gira sin apretar.
  - arrastra: Tuerca abierta → el tornillo no aprieta → la cerradura queda floja.
  - conecta: 14, 13 · efectos: 0
- **16 · Calcomanías del guardabarros** · cambia · facil · GRAPHIC, 3 · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando, que
  - que: Las dos calcomanías, una por lado, sobre el guardabarros delantero (1).
  - sirve: Son la decoración de fábrica del guardabarros.
  - porque: Pelada, nueva: se pega sobre el plástico limpio y seco.
  - cuando: Cuando cambies el guardabarros o se pelen.
  - fallas: edad: El sol y el lavado a presión las levantan.
  - sintomas: Calcomanía levantada o pelada.
  - arrastra: Lavado a presión de cerca → la calcomanía se levanta → se despega.
  - conecta: 1 · efectos: 0

## Cómo funciona
1. 1 · Moto quieta. Los guardabarros (1) no hacen nada hasta que la rueda gira: son tapas de plástico que cubren la llanta por arriba y por detrás.
2. 2 · Lluvia adelante. Con la rueda girando, la llanta lanza el agua por la tangente, arriba y adelante. El delantero (1) la ataja y la devuelve al piso, lejos de la horquilla; lo que sale hacia atrás lo ataja el interior.
3. 3 · Sin guardabarros delantero. El chorro sube libre: te moja las piernas y llena de barro la horquilla y el escudo. Por eso no se anda sin él.
4. 4 · Atrás. La rueda trasera lanza el agua hacia arriba y adelante; el trasero (6) y la plancha (9) la atajan. Rotos o sin plancha, el agua sube: bajo el asiento se moja todo y la cerradura (12) se oxida.
5. 5 · Batería descargada. La llave inteligente no abre el asiento. Abre la tapa (11), mete la llave mecánica en la cerradura (12) y gírala en el sentido del reloj: suelta el seguro del asiento. Luego vuelve a poner la tapa (pág. 6-17).

## Si falla
- **Plancha de abajo perdida**: Plancha de abajo del guardabarros: La plancha se cae porque sus tornillos barrieron el plástico. → Guardabarros trasero: El agua de la rueda trasera sube por la bandeja abierta. → Cerradura de emergencia del asiento: La cerradura de emergencia se oxida: el día que la batería se descarga, no abre el asiento.
- **Remache partido**: Remaches del guardabarros interior: Uno de los remaches se parte al desarmar y se vuelve a armar sin él. → Guardabarros interior: El interior queda flojo de un lado: suena en cada hueco. → Guardabarros interior: Con la vibración se raja en las orejas y hay que cambiarlo.
- **Tornillo apretado de más**: Tornillos del guardabarros delantero: El tornillo se aprieta de más sobre el plástico. → Guardabarros delantero: El guardabarros se raja alrededor del hueco y queda flojo. → Guardabarros delantero: Vibra y, en un hueco, toca la llanta.

## Cuándo
- Fijaciones del chasis: comprobar: Cada 6.000 km o 6 meses, en el concesionario: todos los herrajes y fijaciones, tornillos de los guardabarros incluidos. · manual del propietario NMAX 155 (B6Y4, 2022: otra versión de la BBE4), fila 13 (pág. 9-5) Seguro
- Cerradura de emergencia del asiento: Pruébala de vez en cuando con la llave mecánica, para que no falle el día que la batería se descargue. · Práctica de taller Aproximado
- Remaches del guardabarros interior: Nuevos los que se partan al desarmar. · Práctica de taller Aproximado

## Fuentes y certezas
- Seguro: Números, nombres, cantidades y códigos (el delantero en cinco colores): catálogo de partes Yamaha NMAX 155 (BBE4, Colombia), fig. 15 «Fender».
- Seguro: Fijaciones del chasis cada 6.000 km o 6 meses (fila 13, pág. 9-5); el asiento se abre con la llave mecánica tras abrir la tapa de la bocallave (págs. 3-3 y 6-17); botón «SEAT» de la llave inteligente (pág. 3-9): manual del propietario NMAX 155 (B6Y4, 2022: otra versión de la BBE4).
- Aprox.: Dibujo simplificado, de lado izquierdo (el plano lo muestra de tres cuartos).
- Aprox.: Lugar exacto de la bocallave de la cerradura de emergencia: deducido del plano; confirmar con una foto.
- Aprox.: Lugar de cada tornillo, la luz de la placa en la cola del guardabarros y qué es el sello 2: deducidos del plano (no hay manual de servicio de la NMAX en la carpeta).
- Aprox.: Orden del desarme: práctica de taller y manual del propietario.
- Aprox.: Cifras de «Cómo funciona»: aproximadas, para mostrar la idea.
- Aprox.: Fallas, síntomas y decisiones: práctica de taller.

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `yamaha-nmax-155-2022-B6Y4-manual-propietario.pdf` (manual de propietario, sin torques de chasis ni motor; 112 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 57 (impresa 7-3, 3 piezas), 78 (impresa 9-17, 2 piezas), 79 (impresa 9-18, 2 piezas), 80 (impresa 9-19, 2 piezas), 93 (impresa 9-32, 2 piezas), 94 (impresa 9-33, 2 piezas)
  claves buscadas: bocallave, calcomanías, cerradura, guardabarros, plancha, remaches, sello, soporte, tornillo, tornillos, tuerca · para más: `buscar_manual.py nmax-bbe4 "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Torques de los tornillos de los guardabarros y del soporte de la cerradura: no hay manual de servicio de la NMAX.
- Confirmar con una foto dónde queda la bocallave de la cerradura de emergencia.
- Qué es exactamente el sello 2 y si la luz de la placa y el reflector (fig. 37) van en la cola del guardabarros trasero.
- 3D: ninguno (las piezas se entienden en el dibujo).
