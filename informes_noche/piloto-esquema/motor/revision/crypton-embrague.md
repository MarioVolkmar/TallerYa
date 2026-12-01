<!-- json d3130353ad01 -->
# Revisión rápida · crypton-embrague

Embrague · Yamaha Crypton FI 115 · catálogo crypton-bf24 fig. 12 · página `motor/crypton-embrague.html`

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 1 avisos.
  - aviso: armado transparente: 10·10 y 25·25 muy juntos (2.3 px de radio); solo se ven al tocar la pieza
- Medición: Bloqueantes: ninguno · Medible APRUEBA · Notas estimadas (criterios medibles): 6: 5 · 8: 4.7 · 9: 5.0 · 10: 5.0 · 11: 4.8 · 12: 4.8  → promedio 4.88

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 Collarín del tambor ×1 · 2 Tambor centrífugo ×1 · 3 Soporte de zapatas ×1 · 4 Resortes de las zapatas ×3 · 5 Arandela del tambor ×1 · 6 Copa del embrague unidireccional ×1 · 7 Jaula de los rodillos ×1 · 8 Rodillos del unidireccional ×3 · 9 Resortes de los rodillos ×2 · 10 Arandela de la tuerca del tambor ×1 · 11 Tuerca del tambor ×1 · 12 Espaciador de la campana ×1 · 13 Campana del embrague ×1 · 14 Cubo del embrague ×1 · 15 Discos de acero ×2 · 16 Disco con resortes ×1 · 17 Discos de fricción ×4 · 18 Resortes de cojín ×3 · 19 Plato de presión ×1 · 20 Resortes del embrague ×4 · 21 Tornillos del plato ×4 · 22 Arandela de la campana ×1 · 23 Arandela de seguridad del cubo ×1 · 24 Tuerca del cubo ×1 · 25 Varilla larga ×1 · 26 Varilla corta ×1 · 27 Esfera ×1

## Grupos (nombre (id); tornillería aparte)
- **Plato de presión, resortes y varillas** [plato]: Plato de presión (19), Resortes del embrague (20), Varilla corta (26), Esfera (27), Varilla larga (25) · Tornillos del plato (21)
- **Discos, cubo y su tuerca** [cubo]: Discos de fricción (17), Discos de acero (15), Disco con resortes (16), Resortes de cojín (18), Cubo del embrague (14) · Tuerca y arandela de seguridad (24, 23)
- **Campana y espaciador** [campana]: Campana del embrague (13), Espaciador de la campana (12), Arandela de la campana (22)
- **Centrífugo: tambor, unidireccional y zapatas** [tambor]: Tambor centrífugo (2), Collarín del tambor (1), Arandela del tambor (5), Copa del embrague unidireccional (6), Jaula de los rodillos (7), Rodillos del unidireccional (8), Resortes de los rodillos (9), Soporte de zapatas (3), Resortes de las zapatas (4) · Tuerca y arandela del tambor (11, 10)

## Desarme
1. Tapa y plato de presión. Motor frío: drena el aceite; saca silenciador, reposapiés, pedal de arranque y tapa derecha. Afloja en cruz los tornillos (21); saca los resortes (20) y el plato de presión (19). Al armar: tornillos a 6 N·m en cruz y empaque nuevo.
2. Varilla corta y esfera. Saca la varilla corta (26) y la esfera (27) del centro del eje; guárdalas juntas, la esfera se pierde fácil. La varilla larga (25) sale después, con la campana.
3. Discos. Saca los discos de fricción (17), los discos de acero (15) y el disco con resortes (16). Mide: fricción de 2,30–2,50 mm (límite 2,20) y alabeo (torcedura) hasta 0,10 mm. Al armar: discos untados de aceite de motor.
4. Tuerca del cubo. Endereza la lengüeta de la arandela de seguridad (23), traba el cubo (14) con el soporte universal de embrague y afloja la tuerca (24). Al armar: arandela de seguridad nueva, tuerca a 70 N·m y dobla la lengüeta.
5. Cubo y campana. Saca el cubo (14), la arandela (22), la campana (13), el espaciador (12) y la varilla larga (25). Mira las garras de la campana y las estrías del cubo: con escalones, el embrague trabaja a saltos.
6. Tuerca del centrífugo. Quita la tapa izquierda (otra figura), sujeta el volante con la herramienta de sujeción del rotor y afloja la tuerca (11); saca la arandela (10) y el collarín (1). Al armar: tuerca a 50 N·m.
7. Tambor. Saca el tambor (2) con su piñón y la arandela (5). Mide el diámetro interior del tambor: 105 mm nuevo, límite 106 mm; rayado o pasado, va nuevo.
8. Embrague unidireccional. Saca los rodillos (8), la jaula (7), los resortes (9) y la copa (6). Rodillos planos o picados y resortes vencidos se cambian. Al armar: rodillos y resortes en su ventana de la jaula, untados de aceite.
9. Zapatas. Saca el soporte de zapatas (3) con sus resortes (4). Mide la ranura del forro: 1,0 mm nueva, límite 0,1 mm. Al armar: en ralentí y con cambio metido, la moto no debe avanzar; pruébalo antes de rodar.

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **1 · Collarín del tambor** · reutiliza · taller · COLLAR 1 · 1 pieza · aprox.: que, sirve, sintomas, fallas, porque, cuando
  - que: Un buje liso que va en el cigüeñal, por dentro del cubo del tambor (2).
  - sirve: El tambor gira sobre él cuando las zapatas no lo agarran.
  - porque: Sin rayas ni escalón se vuelve a poner.
  - cuando: Revísalo cada vez que saques el tambor.
  - fallas: desgaste: Se gasta si el aceite está viejo o le falta.
  - sintomas: Tambor con juego o que zumba en ralentí.
  - arrastra: Collarín gastado → el tambor (2) cabecea y roza las zapatas (3) en ralentí.
  - conecta: 2, 11 · efectos: 0
- **2 · Tambor centrífugo** · reutiliza · taller · CAJA DE EMBRAGUE COMPLETO · 1 pieza · aprox.: sirve, sintomas, fallas
  - que: Una olla de acero con el piñón primario atrás; adentro trabajan las zapatas (3).
  - sirve: Cuando las zapatas lo agarran, gira y su piñón mueve la campana (13).
  - porque: Si mide menos de 106 mm por dentro y no tiene rayas hondas, se vuelve a poner; pasado, va nuevo.
  - cuando: Mídelo cada vez que abras el centrífugo: 105 mm nuevo, límite 106 mm.
  - fallas: desgaste: Las zapatas lo rayan y lo agrandan por dentro.; calor: Patinar mucho lo azula y lo deforma.
  - sintomas: La moto patina al acelerar en subida.; Olor a quemado y vibración al arrancar.
  - arrastra: Tambor agrandado → las zapatas (3) llegan tarde y la moto patina.
  - conecta: 1, 3, 6, 13 · efectos: 0
- **3 · Soporte de zapatas** · cambia · taller · PORTADOR DE EMBRAGUE COMPLETO · 1 pieza · aprox.: que, sirve, sintomas, fallas
  - que: El plato que va en el cigüeñal con tres zapatas de forro y sus resortes (4), por dentro del tambor (2).
  - sirve: Con las rpm, las zapatas se abren y agarran el tambor: es lo que arranca la moto.
  - porque: Se vende completo con las zapatas: si la ranura del forro llega al límite, va el conjunto nuevo.
  - cuando: Mide la ranura del forro al abrir el centrífugo: 1,0 mm nueva, límite 0,1 mm.
  - fallas: desgaste: El forro se gasta hasta borrar sus ranuras.; aceite: Con aceite equivocado el forro se vidria y resbala.
  - sintomas: Vibra o sale a tirones al arrancar.; Patina o tarda en salir aunque aceleres.
  - arrastra: Forro vidriado → patina y calienta el tambor (2) y el aceite.
  - conecta: 2, 4, 6 · efectos: 0
- **4 · Resortes de las zapatas** · cambia · taller · RESORTE CONTRAPESO EMBRAGUE 1 · 3 piezas · aprox.: que, sirve, sintomas, fallas, porque, cuando
  - que: Tres resortes chicos del soporte (3) que tiran de las zapatas hacia adentro.
  - sirve: Las mantienen recogidas en ralentí y deciden a qué rpm agarran.
  - porque: Vienen con el soporte; uno estirado o roto se nota en ralentí.
  - cuando: Revísalos con el soporte de zapatas.
  - fallas: fatiga: El calor los estira: las zapatas agarran antes de tiempo.
  - sintomas: La moto avanza en ralentí con cambio metido.; Arranca a tirones.
  - arrastra: Resorte estirado → las zapatas (3) rozan el tambor (2) en ralentí.
  - conecta: 3 · efectos: 0
- **5 · Arandela del tambor** · reutiliza · taller · ARANDELA PLANA · 1 pieza · aprox.: que, sirve, sintomas, fallas, porque, cuando
  - que: Un aro plano entre el tambor (2) y el embrague unidireccional.
  - sirve: Evita que el tambor roce contra la copa (6).
  - porque: Plana y sin marcas se vuelve a poner.
  - cuando: Revísala al sacar el tambor.
  - fallas: desgaste: Se marca si falta aceite.
  - sintomas: Ruido de roce al girar en ralentí.
  - arrastra: — falta
  - conecta: 2, 6 · efectos: 0
- **6 · Copa del embrague unidireccional** · reutiliza · taller · COPA DE CAJA DE EMBRAGUE · 1 pieza · aprox.: que, sirve, sintomas, fallas, porque, cuando
  - que: Un anillo suelto, junto al cubo del tambor (2), con rampas por dentro donde corren los rodillos (8).
  - sirve: Con la jaula (7) y los rodillos, deja que la rueda arrastre el motor en una sola dirección.
  - porque: Sin escalones en las rampas se vuelve a poner.
  - cuando: Revísala cada vez que abras el centrífugo.
  - fallas: desgaste: Los rodillos le marcan escalones en las rampas.
  - sintomas: No hay freno de motor al soltar el acelerador.; Golpe al cerrar el acelerador.
  - arrastra: Rampas marcadas → los rodillos (8) se traban o resbalan.
  - conecta: 2, 7, 8 · efectos: 0
- **7 · Jaula de los rodillos** · reutiliza · taller · MEDITOR · 1 pieza · aprox.: que, sirve, sintomas, fallas, porque, cuando
  - que: Un aro con ventanas donde van los rodillos (8) y sus resortes (9).
  - sirve: Mantiene los rodillos en su puesto dentro de la copa (6).
  - porque: Sin grietas se vuelve a poner.
  - cuando: Revísala con la copa.
  - fallas: golpe: Se raja si se traba uno de los rodillos.
  - sintomas: Freno de motor que va y viene.
  - arrastra: — falta
  - conecta: 6, 8, 9 · efectos: 0
- **8 · Rodillos del unidireccional** · cambia · taller · PASADOR DE CLAVIJA · 3 piezas · aprox.: que, sirve, sintomas, fallas, porque, cuando
  - que: Tres rodillos de acero que van en la jaula (7), entre la copa (6) y el soporte.
  - sirve: Se encajan en las rampas en un sentido y se sueltan en el otro.
  - porque: Gastados o picados, van nuevos los tres.
  - cuando: Revísalos al abrir el centrífugo.
  - fallas: desgaste: Se aplanan o se pican.
  - sintomas: Sin freno de motor.; Clac al cerrar el acelerador.
  - arrastra: Rodillo plano → la copa (6) patina y no hay freno de motor.
  - conecta: 6, 7, 9 · efectos: 0
- **9 · Resortes de los rodillos** · cambia · taller · RESORTE DE COMPRESION · 2 piezas · aprox.: que, sirve, sintomas, fallas, porque, cuando
  - que: Resortes chicos de la jaula (7), uno por rodillo (el manual trae 3; el catálogo lista 2) que empujan los rodillos (8) contra las rampas.
  - sirve: Hacen que los rodillos agarren al instante.
  - porque: Baratos: si están cortos o torcidos, nuevos.
  - cuando: Revísalos con los rodillos.
  - fallas: fatiga: Se vencen con el calor.
  - sintomas: El freno de motor tarda en entrar.
  - arrastra: — falta
  - conecta: 7, 8 · efectos: 0
- **10 · Arandela de la tuerca del tambor** · reutiliza · taller · ARANDELA PLANA · 1 pieza · aprox.: que, sirve, sintomas, fallas, porque, cuando
  - que: Un aro plano bajo la tuerca (11) del centrífugo.
  - sirve: Reparte el apriete de la tuerca.
  - porque: Plana se vuelve a poner.
  - cuando: Revísala al soltar la tuerca.
  - fallas: golpe: Se marca si la tuerca se aprieta sin sujetar el volante.
  - sintomas: Ruido de la tuerca del tambor.
  - arrastra: — falta
  - conecta: 11, 1 · efectos: 0
- **11 · Tuerca del tambor** · reutiliza · taller · TUERCA · 1 pieza · aprox.: que, sirve, sintomas, fallas, porque
  - que: La tuerca que sujeta el collarín (1) y el tambor (2) en la punta del cigüeñal.
  - sirve: Mantiene todo el centrífugo en su sitio.
  - porque: Con la rosca sana se vuelve a poner, a su torque.
  - cuando: Al armar: 50 N·m sujetando el volante.
  - fallas: apriete: Floja, el tambor cabecea; pasada, daña la rosca del cigüeñal.
  - sintomas: Ruido metálico a la derecha del motor.
  - arrastra: Tuerca floja → el tambor (2) cabecea y se gasta el collarín (1).
  - conecta: 10, 1, 2 · efectos: 0
- **12 · Espaciador de la campana** · reutiliza · taller · ESPACIADOR · 1 pieza · aprox.: que, sirve, sintomas, fallas, porque, cuando
  - que: Un buje que va en el eje de la caja, por dentro de la campana (13).
  - sirve: La campana gira libre sobre él.
  - porque: Liso se vuelve a poner.
  - cuando: Revísalo al sacar la campana.
  - fallas: desgaste: Se raya si el aceite está viejo.
  - sintomas: Zumbido de la campana con el embrague suelto.
  - arrastra: — falta
  - conecta: 13 · efectos: 0
- **13 · Campana del embrague** · reutiliza · taller · CAMPANA DE EMBRAGUE · 1 pieza · aprox.: que, sirve, sintomas, fallas, porque, cuando
  - que: La canasta con el engranaje primario atrás: la mueve el piñón del tambor (2) y en sus garras entran las orejas de los discos de fricción (17).
  - sirve: Recibe la fuerza del centrífugo y se la pasa a los discos.
  - porque: Las rebabas leves se quitan; con escalones hondos, campana nueva; con juego entre los engranajes, van nuevos la campana y el tambor, que trae el piñón.
  - cuando: Revísala cada vez que cambies los discos.
  - fallas: desgaste: Las orejas de los discos marcan escalones en las garras.; desgaste: Juego entre su engranaje y el piñón del tambor.
  - sintomas: Golpeteo al soltar el pedal de cambio.; Zumbido con la moto andando.
  - arrastra: Garras con escalones → los discos (17) se traban y el embrague arrastra.
  - conecta: 12, 17, 22, 2 · efectos: 0
- **14 · Cubo del embrague** · reutiliza · taller · CUBO, DE EMBRAGUE · 1 pieza · aprox.: que, sirve, sintomas, fallas, porque, cuando
  - que: La pieza con estrías por fuera, en el eje de la caja: en ellas entran los discos de acero (15).
  - sirve: Le pasa la fuerza de los discos al eje de la caja.
  - porque: Sin escalones en las estrías se vuelve a poner.
  - cuando: Revisa sus estrías al cambiar los discos.
  - fallas: desgaste: Los discos de acero marcan las estrías.
  - sintomas: El embrague agarra a saltos.
  - arrastra: Estrías marcadas → los discos de acero (15) se pegan y el embrague arrastra.
  - conecta: 15, 16, 24, 22 · efectos: 0
- **15 · Discos de acero** · reutiliza · taller · PLACA DE EMBRAGUE · 2 piezas · aprox.: que, sirve, sintomas, fallas, porque
  - que: Dos discos lisos de acero que van entre los discos de fricción (17), enganchados al cubo (14).
  - sirve: Son la cara contra la que aprietan los discos de fricción.
  - porque: Planos y sin azul se vuelven a poner; torcidos, van nuevos.
  - cuando: Mide su alabeo al cambiar los de fricción: hasta 0,10 mm.
  - fallas: calor: Patinar los tuerce y los azula.
  - sintomas: Embrague que arrastra al cambiar.; Discos azulados.
  - arrastra: Disco torcido → el embrague arrastra y el cambio entra duro.
  - conecta: 17, 14, 16 · efectos: 0
- **16 · Disco con resortes** · reutiliza · taller · PLACA DE PRESION COMPLETA · 1 pieza · aprox.: que, sirve, sintomas, fallas, porque, cuando
  - que: Un disco de acero como los otros, con tres resortes (18) de cojín; va después del primer disco de fricción, cerca del cubo (14).
  - sirve: Hace que el embrague agarre suave, sin tirón.
  - porque: Plano y con sus resortes enteros se vuelve a poner.
  - cuando: Revísalo con los demás discos.
  - fallas: fatiga: Los resortes de cojín se aplastan.
  - sintomas: Tirón al soltar el pedal de cambio.
  - arrastra: — falta
  - conecta: 18, 17, 14 · efectos: 0
- **17 · Discos de fricción** · cambia · taller · PLACA DE FRICCION · 4 piezas · aprox.: que, sirve, sintomas, fallas
  - que: Cuatro discos con forro y orejas por fuera que entran en las garras de la campana (13).
  - sirve: Al apretarse contra los de acero, pasan la fuerza de la campana al cubo.
  - porque: Se cambian los cuatro juntos cuando llegan a 2,20 mm o están quemados.
  - cuando: Mídelos al abrir el embrague: 2,30–2,50 mm, límite 2,20 mm.
  - fallas: desgaste: El forro se adelgaza con los kilómetros.; aceite: Con aceite de carro resbalan y se vidrian.
  - sintomas: La moto se acelera y no avanza igual en subida.; Olor a quemado.
  - arrastra: Discos gastados → patinan y calientan los discos de acero (15).
  - conecta: 13, 15, 16, 19 · efectos: 0
- **18 · Resortes de cojín** · cambia · taller · RESORTE.,COJIN · 3 piezas · aprox.: que, sirve, sintomas, fallas, porque, cuando
  - que: Tres resortes chicos del disco con resortes (16).
  - sirve: Amortiguan el primer contacto de los discos.
  - porque: Vienen con el disco; si faltan o están planos, disco nuevo.
  - cuando: Revísalos con el disco.
  - fallas: fatiga: Se aplastan con el calor.
  - sintomas: Tirón al soltar el pedal.
  - arrastra: — falta
  - conecta: 16 · efectos: 0
- **19 · Plato de presión** · reutiliza · taller · PLATO DE PRESION · 1 pieza · aprox.: que, sirve, sintomas, fallas, porque, cuando
  - que: El plato de afuera, con cuatro huecos para los tornillos (21) y los resortes (20).
  - sirve: Los resortes lo empujan y aprieta todos los discos contra el cubo (14).
  - porque: Sin grietas se vuelve a poner.
  - cuando: Revísalo al cambiar los discos.
  - fallas: calor: Se azula o se raja.
  - sintomas: Patina aunque los discos sean nuevos.
  - arrastra: Plato rajado → aprieta disparejo y los discos (17) patinan.
  - conecta: 20, 21, 17, 26 · efectos: 0
- **20 · Resortes del embrague** · cambia · taller · RESORTE DE EMBRAGUE 1 · 4 piezas · aprox.: que, sirve, sintomas, fallas
  - que: Cuatro resortes entre los tornillos (21) y el plato de presión (19).
  - sirve: Su fuerza es la que mantiene los discos pegados.
  - porque: Si alguno mide menos de 31,50 mm, se cambian los cuatro.
  - cuando: Mídelos al cambiar los discos: 33,50 mm libres, mínimo 31,50 mm.
  - fallas: fatiga: Se acortan con el calor.
  - sintomas: Patina en subida o con pasajero.
  - arrastra: Resortes cortos → los discos (17) patinan.
  - conecta: 19, 21 · efectos: 0
- **21 · Tornillos del plato** · reutiliza · taller · TORNILLO, CABEZA HEXAGONAL · 4 piezas · aprox.: que, sirve, sintomas, fallas, porque
  - que: Cuatro tornillos con arandela que roscan en el cubo (14) a través de los resortes (20).
  - sirve: Comprimen los resortes contra el plato (19).
  - porque: Con la rosca sana se vuelven a poner.
  - cuando: Al armar: 6 N·m, en cruz y parejo.
  - fallas: apriete: Pasados de torque, rompen la rosca del cubo.
  - sintomas: Resortes del plato flojos o sueltos en el aceite.
  - arrastra: — falta
  - conecta: 19, 20, 14 · efectos: 0
- **22 · Arandela de la campana** · reutiliza · taller · ARANDELA · 1 pieza · aprox.: que, sirve, sintomas, fallas, porque, cuando
  - que: Un aro plano entre la campana (13) y el cubo (14).
  - sirve: Evita que la campana roce contra el cubo.
  - porque: Plana se vuelve a poner.
  - cuando: Revísala al sacar el cubo.
  - fallas: desgaste: Se marca si falta aceite.
  - sintomas: Roce de la campana contra el cubo.
  - arrastra: — falta
  - conecta: 13, 14 · efectos: 0
- **23 · Arandela de seguridad del cubo** · cambia · taller · ARANDELA DE CIERRE · 1 pieza · aprox.: que, sirve, sintomas, fallas
  - que: Una arandela con lengüeta que se dobla contra la tuerca (24).
  - sirve: Impide que la tuerca se afloje.
  - porque: Va nueva cada vez que se suelta la tuerca.
  - cuando: Al armar: nueva, con su ranura sobre el saliente del cubo.
  - fallas: uso: La lengüeta se rompe al doblarla otra vez.
  - sintomas: La tuerca del cubo se afloja.
  - arrastra: — falta
  - conecta: 24, 14 · efectos: 0
- **24 · Tuerca del cubo** · reutiliza · taller · TUERCA · 1 pieza · aprox.: que, sirve, sintomas, fallas, porque
  - que: La tuerca que sujeta el cubo (14) en el eje de la caja.
  - sirve: Mantiene el multidisco en su sitio.
  - porque: Con la rosca sana se vuelve a poner, a su torque.
  - cuando: Al armar: 70 N·m trabando el cubo con el soporte universal.
  - fallas: apriete: Floja, el cubo golpea en el eje.
  - sintomas: Ruido metálico del embrague.
  - arrastra: Tuerca floja → el cubo (14) golpea y daña sus estrías.
  - conecta: 23, 14 · efectos: 0
- **25 · Varilla larga** · reutiliza · taller · VARILLA DE EMPUJE 2 · 1 pieza · aprox.: que, sirve, sintomas, fallas
  - que: Una varilla delgada que va por dentro del eje de la caja.
  - sirve: Lleva el empuje del brazo de desembrague hasta la esfera (27) y la varilla corta (26).
  - porque: Recta (hasta 0,30 mm de flexión) se vuelve a poner.
  - cuando: Mide su flexión al sacarla: límite 0,30 mm.
  - fallas: golpe: Se dobla si se fuerza al armar.
  - sintomas: El embrague no suelta del todo al cambiar.
  - arrastra: Varilla doblada → el plato (19) no se aleja parejo y el embrague arrastra.
  - conecta: 27, 26 · efectos: 0
- **26 · Varilla corta** · reutiliza · taller · VARILLA DE EMPUJE 1 · 1 pieza · aprox.: que, sirve, sintomas, fallas, porque, cuando
  - que: Una varilla corta con cabeza: entra en el centro del eje y su cabeza empuja el plato de presión (19).
  - sirve: Recibe el empuje de la esfera (27) y aleja el plato.
  - porque: Sin desgaste en la cabeza se vuelve a poner.
  - cuando: Revísala al quitar el plato.
  - fallas: desgaste: La cabeza se gasta con el roce.
  - sintomas: El embrague no suelta del todo.
  - arrastra: — falta
  - conecta: 27, 19, 25 · efectos: 0
- **27 · Esfera** · reutiliza · taller · ESFERA · 1 pieza · aprox.: que, sirve, sintomas, fallas, porque, cuando
  - que: Una bola de acero entre la varilla larga (25) y la varilla corta (26).
  - sirve: Deja que las varillas giren distinto sin gastarse.
  - porque: Lisa se vuelve a poner.
  - cuando: Cuídala al sacar las varillas.
  - fallas: perdida: Se pierde fácil al desarmar; sin ella el embrague no suelta.
  - sintomas: El embrague no suelta al cambiar.
  - arrastra: — falta
  - conecta: 25, 26 · efectos: 0

## Cómo funciona
1. 1 · Ralentí. El cigüeñal gira el soporte, pero sus resortes recogen las zapatas: no tocan el tambor. Aunque tengas un cambio metido, la moto no avanza.
2. 2 · Aceleras. Con más rpm, la fuerza centrífuga abre las zapatas contra el tambor: primero rozan y la moto sale suave; con más gas ya no patinan.
3. 3 · La fuerza pasa al multidisco. El piñón del tambor mueve la campana; los resortes aprietan los discos contra el cubo y el eje de la caja gira con ella: la moto anda.
4. 4 · Pisas el pedal de cambio. El mismo pedal mueve el mecanismo de desembrague, que empuja las varillas: el plato de presión se aleja, los discos se sueltan y el cambio entra sin golpe.
5. 5 · Sueltas el pedal. Los resortes vuelven a apretar los discos en la marcha nueva. Si sueltas el pedal de golpe con mucho acelerador, la moto da un tirón y los discos sufren.
6. 6 · Cierras el acelerador en bajada. Las rpm caen y las zapatas se recogen, pero el embrague unidireccional deja que la rueda mueva el motor: así tienes freno de motor (aprox.).

## Si falla
- **Aceite viejo o para carro**: Discos de fricción: Los discos de fricción resbalan y se vidrian. → Soporte de zapatas: El calor de los discos que patinan pasa al aceite y el forro de las zapatas se vidria: la moto patina al salir. → Tambor centrífugo: El tambor se recalienta y se azula. → Resortes del embrague: El calor de patinar cansa los resortes.
- **Desembrague mal ajustado**: Varilla corta: La varilla corta queda empujando el plato aunque sueltes el pedal. → Plato de presión: El plato de presión no aprieta del todo. → Discos de fricción: Los discos patinan y se queman. → Discos de acero: Los discos de acero se azulan y se tuercen.
- **Forro de las zapatas al límite**: Soporte de zapatas: La ranura del forro desaparece y las zapatas patinan. → Tambor centrífugo: Si sigue rodando, el forro se acaba y el metal raya el tambor y lo agranda. → Campana del embrague: Los tirones del arranque golpean el engranaje de la campana.

## Cuándo
- Aceite del motor (baña el embrague): El primero a los 1.000 km y después cada 2.000 km: SAE 10W-40, 0,80 L en el cambio. Que sea para moto con embrague en aceite. · Manual del propietario Yamaha Crypton FI (T115FL-5, códigos BF2), copia entregada por el usuario, cuadro de mantenimiento (cap. 7; columnas 1.000 km o 1 mes, 3.000 o 4, 5.000 o 7, 7.000 o 10, 9.000 o 13; después se repite el ciclo cada 2.000 km), fila 20 'Aceite de motor: cambiar. En los primeros 1000 km y cada 2000 km'; consultado el 14-nov-2026 Seguro
- Discos y resortes: Cuando patine: fricción 2,30–2,50 mm (límite 2,20) y resortes de 33,50 mm (mínimo 31,50). · manual de taller Crypton FI 115, «Embrague» (PDF p. 30, impresa 4-47) y manual de taller Crypton FI 115, «Embrague» (PDF p. 31, impresa 4-48) Seguro
- Zapatas y tambor: Cuando la moto patine al salir o avance en ralentí (resortes de las zapatas): ranura del forro hasta 0,1 mm y tambor hasta 106 mm. · manual de taller Crypton FI 115, «Embrague» (PDF p. 32, impresa 4-49) y manual de taller Crypton FI 115, «Embrague» (PDF p. 33, impresa 4-50) Seguro

## Fuentes y certezas
- Seguro: Números, nombres, códigos y cantidades: catálogo de partes Yamaha Crypton FI 115 (BF24), fig. 12 «Embrague» (p. 13).
- Seguro: Orden de desarme, herramientas, torque de los tornillos del plato (6 N·m), valores 50 y 70 N·m y medidas: manual de taller Crypton FI 115, «Embrague» (PDF p. 28-35, impresas 4-45 a 4-52).
- Seguro: Aceite SAE 10W-40, 0,80 L y cambio cada 2.000 km: manual del propietario Crypton FI (cuadro de mantenimiento).
- Aprox.: Proporciones y vista del dibujo: deducidas del plano del catálogo, en vista caballera con los ejes hacia ti; el centrífugo va abajo a la izquierda del multidisco, como en el motor.
- Aprox.: Cómo trabajan el centrífugo y el unidireccional, y las rpm de «Cómo funciona»: práctica de taller, no del manual.
- Aprox.: Qué tuerca lleva 70 N·m y cuál 50 N·m: por el dibujo de la página 4-51 del manual (50 junto a la tuerca del centrífugo, 70 junto a la del cubo).

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `manual-propietario-crypton-fi.pdf` (manual de propietario, sin torques de chasis ni motor; 97 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 33 (impresa 5-2, 3 piezas), 69 (impresa 7-32, 4 piezas), 70 (impresa 7-33, 3 piezas), 71 (impresa 7-34, 5 piezas), 89 (impresa 13-5, 3 piezas), 92 (impresa 13-8, 2 piezas)
- `manual-taller-crypton-fi-115.pdf` (manual de servicio; 199 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 28 (impresa 4-45, 8 piezas), 29 (impresa 4-46, 6 piezas), 34 (impresa 4-51, 9 piezas), 87 (impresa 6-2, 5 piezas), 96 (impresa 6-17, 5 piezas), 101 (impresa 6-22, 5 piezas)
- `manual-usuario-crypton-fi.pdf` (manual de propietario, sin torques de chasis ni motor; 101 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 31 (impresa 4-3, 3 piezas), 49 (impresa 6-11, 3 piezas), 68 (impresa 6-30, 3 piezas), 69 (impresa 6-31, 3 piezas), 70 (impresa 6-32, 5 piezas), 84 (impresa 10-1, 3 piezas)
  claves buscadas: arandela, campana, collarín, crypton, disco, discos, embrague, esfera, espaciador, jaula, plato, resortes, rodillos, soporte, tambor, tornillos, tuerca, varilla · para más: `buscar_manual.py crypton-bf24 "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- El mecanismo de desembrague y su tornillo de ajuste van en otra figura (ajuste: cap. 3 del manual de taller). De qué lado empuja (la varilla larga cruza el eje y lleva retén) queda por confirmar: los textos no lo nombran.
- Torques según el dibujo de la p. 4-51 (revisora del 28-nov): tuerca del centrífugo 50 N·m y del cubo 70 N·m; la 3.ª sesión los tenía al revés.
- El manual lista 3 resortes de los rodillos y el catálogo 2 (ref. 9): se dibujan 2, como el catálogo.
