<!-- json ce14fb2cf78a -->
# Revisión rápida · akt-embrague

Clutch slipper · AKT NKD 125 · catálogo akt-nkd125 fig. E4 · página `motor/akt-embrague.html`

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 4 avisos.
  - aviso: armado transparente: 6·6 y 10·10 muy juntos (8.2 px de radio); solo se ven al tocar la pieza
  - aviso: regresión: «torque» aparecía 3 vez(es) antes de la corrección y ahora 2; revisa que no se perdiera un aviso o un paso
  - aviso: regresión: «en cruz» aparecía 4 vez(es) antes de la corrección y ahora 3; revisa que no se perdiera un aviso o un paso
  - aviso: regresión: «manual de servicio» aparecía 5 vez(es) antes de la corrección y ahora 4; revisa que no se perdiera un aviso o un paso
- Medición: Bloqueantes: ninguno · Medible APRUEBA (faltan las notas a ojo 1-5 y 7: --ojo) · Notas estimadas (criterios medibles): 6: 5 · 8: 4.7 · 9: 5.0 · 10: 5.0 · 11: 4.8 · 12: 4.8  → promedio 4.88

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 Manzana Slipper Clutch Cta 125NKD ×1 · 2 Corona del clutch ×1 · 3 Portadiscos ×1 · 4 Presionador (rampas del slipper) ×1 · 5 Discos de fricción ×1 · 6 Discos separadores ×1 · 7 Jgo Disco Separadores Sliper Clutch CGR ×1 · 8 Resortes del clutch ×3 · 9 Portabalinera ×1 · 10 Empujador ×1 · 11 Balinera del empujador ×1 · 12 Arandela del portadiscos ×1 · 13 Seguro del portadiscos ×1 · 14 Tornillos de la portabalinera ×3 · 15 Centro Clutch Slipper CGR ×1

## Grupos (nombre (id); tornillería aparte)
- **Empujador y balinera** [mando]: Empujador (10), Balinera del empujador (11)
- **Resortes y portabalinera** [resortes]: Portabalinera (9), Resortes del clutch (8) · Tornillos de la portabalinera (14)
- **Portadiscos, discos y presionador** [discos]: Portadiscos (3), Discos de fricción (5), Discos separadores (6), Presionador (rampas del slipper) (4) · Seguro y arandela del eje (13, 12)
- **Corona (canasta del clutch)** [corona]: Corona del clutch (2)

## Desarme
1. Cable, tapa y empujador. Primero afloja el cable en la palanca. Con el motor frío, drena el aceite y quita la tapa del clutch (otra lámina): la leva sale con ella. Saca el empujador (10).
2. Resortes y portabalinera. Afloja los tornillos (14) en cruz, media vuelta cada uno, hasta soltar los resortes (8). Saca la portabalinera (9) con su balinera (11). Al armar: en cruz y parejo (torque: manual de servicio).
3. Seguro y arandela. Con un alicate de seguros saca el seguro (13) y la arandela (12) del eje. Al armar: seguro nuevo, con el lado filoso hacia afuera y bien sentado en su canal.
4. Portadiscos y discos. Saca el portadiscos (3), los discos de fricción (5), los separadores (6) y el presionador (4). Anota el orden. Al armar: discos remojados en aceite del motor y las torres del presionador por las ventanas del portadiscos.
5. Corona. Saca la corona (2). Revisa las ventanas de la canasta y los dientes: si las ventanas tienen escalones, los discos se traban.

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **2 · Corona del clutch** · cambia · taller · Manza Clutch Slipper 125NKD · 1 pieza (73 dientes; la nota del catálogo dice «6 resortes», pero el juego de resortes trae 3) · también en el kit ref. 1 (clutch completo, 500280465-0001) · aprox.: porque, cuando
  - que: La canasta exterior del clutch, con una corona de 73 dientes atrás.
  - sirve: El piñón del cigüeñal la mueve siempre que el motor gira; sus ventanas arrastran los discos de fricción (5).
  - porque: Con escalones hondos o dientes picados se cambia: limarla no dura.
  - cuando: Revísala cada vez que cambies los discos.
  - fallas: desgaste: Las orejas de los discos marcan escalones en las ventanas.; golpe: Arrancar muy revolucionado parte o marca los dientes.
  - sintomas: Ruido de matraca en ralentí, que cambia al apretar la palanca.; Los cambios entran duro: los discos se traban.
  - arrastra: Ventanas con escalones → los discos (5) se traban y el clutch arrastra.
  - conecta: 5, 3 · efectos: 0
- **3 · Portadiscos** · cambia · taller · Portadiscos Slipper CGR · 1 pieza · también en el kit ref. 1 (clutch completo, 500280465-0001) · también en el kit ref. 15 (centro slipper armado, PrensCluSliCGR) · aprox.: porque, cuando
  - que: El centro del clutch: va con estrías en el eje de la caja y tiene tres ventanas ovaladas.
  - sirve: Recibe la fuerza de los separadores (6) y la pasa al eje de la caja. En él se apoyan los resortes (8) y por sus ventanas pasan las torres del presionador (4). Lo sujetan el seguro (13) y la arandela (12).
  - porque: Con escalones en los dientes se cambia: limarlo no dura.
  - cuando: Revísalo cada vez que cambies los discos.
  - fallas: desgaste: Los dientes de los separadores le marcan escalones.
  - sintomas: Golpeteo o clutch que no suelta parejo.
  - arrastra: Portadiscos con escalones → los separadores (6) se traban y el clutch arrastra.
  - conecta: 6, 4, 13, 12, 8 · efectos: 0
- **4 · Presionador (rampas del slipper)** · cambia · taller · Presionador Clutch Slip CGR · 1 pieza · también en el kit ref. 1 (clutch completo, 500280465-0001) · también en el kit ref. 15 (centro slipper armado, PrensCluSliCGR) · aprox.: porque, cuando
  - que: El plato que aprieta los discos. Tiene tres torres para los tornillos y rampas que se apoyan contra las del portadiscos (3).
  - sirve: Los resortes (8), por medio de la portabalinera y los tornillos (14), lo tiran contra los discos. Al rebajar de golpe, las rampas lo separan un poco: el clutch patina y la rueda trasera no salta.
  - porque: Rampas marcadas o plato torcido no se arreglan: va nuevo. El centro slipper también se vende armado (mira «Para pedirla»).
  - cuando: Revisa las rampas cada vez que abras el clutch.
  - fallas: desgaste: Las rampas se marcan y dejan de deslizar.; calor: Se azula si el clutch patina mucho.
  - sintomas: La rueda trasera brinca al rebajar de golpe.; Patina con discos y resortes buenos.
  - arrastra: Rampas marcadas → el slipper no actúa y la corona (2) recibe el golpe del freno de motor.
  - conecta: 3, 8, 5 · efectos: 0
- **5 · Discos de fricción** · cambia · taller · Jgo Discos Clutch 125 x 6 · 1 juego (6 discos) · también en el kit ref. 1 (clutch completo, 500280465-0001) · también en el kit ref. 7 (juego de discos slipper, JGO_DIS_SLIP_CG) · aprox.: porque, cuando
  - que: Discos de acero con material de fricción y orejas que entran en la corona (2).
  - sirve: Al apretarse contra los separadores (6) unen la corona con el eje de la caja.
  - porque: Se cambian todos juntos cuando están delgados o vitrificados (espesor mínimo: manual de servicio). El catálogo vende también un juego de discos y separadores slipper (mira «Para pedirla»): pide el que lleva tu moto.
  - cuando: Revísalos cuando patine; al armar, remójalos en aceite del motor.
  - fallas: desgaste: El material se adelgaza con los arranques.; calor: Se vitrifican si patinan mucho.; maluso: Aceite de carro con aditivos los hace resbalar.
  - sintomas: El clutch patina en subida o con pasajero.; Olor a quemado.
  - arrastra: Discos gastados → los resortes (8) no alcanzan a apretar y el clutch patina.
  - conecta: 2, 6, 8 · efectos: 0
- **6 · Discos separadores** · cambia · taller · Jgo Separad Clutch x4 125S · 1 juego (4 separadores) · también en el kit ref. 1 (clutch completo, 500280465-0001) · también en el kit ref. 7 (juego de discos slipper, JGO_DIS_SLIP_CG) · aprox.: porque, cuando
  - que: Discos de acero lisos con dientes por dentro que entran en el portadiscos (3).
  - sirve: Van entre los discos de fricción (5) y giran con el eje de la caja.
  - porque: Torcidos o azulados se cambian: no se enderezan.
  - cuando: Revísalos sobre un vidrio cada vez que cambies los discos.
  - fallas: calor: Se azulan y se tuercen si el clutch patina.
  - sintomas: El clutch arrastra: la moto se mueve con la palanca apretada.
  - arrastra: Separador torcido → los discos (5) rozan siempre y el clutch arrastra.
  - conecta: 5, 3 · efectos: 0
- **8 · Resortes del clutch** · cambia · taller · Resorte Clutch 125S · 3 piezas · también en el kit ref. 1 (clutch completo, 500280465-0001) · aprox.: porque, cuando
  - que: Tres resortes de espiral entre el portadiscos (3) y la portabalinera (9).
  - sirve: Dan la fuerza que aprieta los discos. Al apretar la palanca los comprimes un poco más.
  - porque: Se cambian los tres juntos si alguno está más corto (largo libre: manual de servicio).
  - cuando: Mídelos cada vez que cambies los discos.
  - fallas: calor: El calor de patinar los cansa y se acortan.; edad: Pierden fuerza con los años.
  - sintomas: Patina con discos buenos.; Palanca muy blanda.
  - arrastra: Resortes cansados → los discos (5) patinan y se queman.
  - conecta: 9, 14, 4, 3 · efectos: 0
- **9 · Portabalinera** · reutiliza · taller · Portabalinera Sliper Clutch · 1 pieza · también en el kit ref. 1 (clutch completo, 500280465-0001) · también en el kit ref. 15 (centro slipper armado, PrensCluSliCGR) · aprox.: porque, cuando
  - que: La placa triangular de afuera: lleva la balinera (11) en el centro y los tres tornillos (14).
  - sirve: Los resortes (8) la empujan hacia afuera y, con los tornillos (14), tira del presionador. Al apretar la palanca, el empujador (10) la empuja hacia adentro y suelta los discos.
  - porque: Si no está torcida ni rajada, se vuelve a poner.
  - cuando: Revísala cada vez que abras el clutch.
  - fallas: desgaste: El alojamiento de la balinera se agranda.
  - sintomas: Clutch que no suelta parejo.
  - arrastra: Portabalinera torcida → el presionador (4) se va de lado y el clutch arrastra.
  - conecta: 11, 14, 8, 10 · efectos: 0
- **10 · Empujador** · cambia · taller · Empujador Clutch 125CGR/200Sm · 1 pieza · también en el kit ref. 1 (clutch completo, 500280465-0001) · aprox.: porque, cuando
  - que: Una varilla corta con un collar, en el centro de la balinera (11).
  - sirve: La leva de la tapa lo empuja cuando aprietas la palanca, y él empuja la portabalinera (9).
  - porque: Con la punta gastada o doblado se cambia: es barato.
  - cuando: Revísalo cada vez que quites la tapa del clutch.
  - fallas: desgaste: La punta se gasta contra la leva.
  - sintomas: Palanca dura o clutch que no suelta del todo.
  - arrastra: Empujador gastado → la leva no alcanza y el clutch arrastra.
  - conecta: 11, 9 · efectos: 0
- **11 · Balinera del empujador** · cambia · taller · Balinera 16003/P6 125CGR · 1 pieza (16003) · también en el kit ref. 1 (clutch completo, 500280465-0001) · aprox.: porque, cuando
  - que: Una balinera 16003 en el centro de la portabalinera (9).
  - sirve: Deja girar la portabalinera mientras el empujador (10) la empuja quieto.
  - porque: Si raspa o tiene juego al girarla con el dedo, va nueva.
  - cuando: Gírala con el dedo cada vez que abras el clutch.
  - fallas: desgaste: Raspa o tiene juego con los años.
  - sintomas: Chillido al apretar la palanca.
  - arrastra: Balinera trabada → el empujador (10) se gasta y la palanca chilla.
  - conecta: 9, 10 · efectos: 0
- **12 · Arandela del portadiscos** · reutiliza · taller · Arandela Presionador 125CGR · 1 pieza · también en el kit ref. 1 (clutch completo, 500280465-0001) · aprox.: porque, cuando
  - que: Una arandela con estrías por dentro, entre el portadiscos (3) y el seguro (13).
  - sirve: Hace de tope plano entre el seguro y el portadiscos y reparte el empuje sobre el seguro.
  - porque: Si está plana y sin marcas, se vuelve a poner.
  - cuando: Revísala cada vez que saques el seguro.
  - fallas: desgaste: Se marca o se adelgaza.
  - sintomas: Juego del portadiscos en el eje.
  - arrastra: Arandela gastada → el portadiscos (3) queda con juego y golpetea.
  - conecta: 3, 13 · efectos: 0
- **13 · Seguro del portadiscos** · cambia · taller · Pin Prensa Clutch 125CGR · 1 pieza · también en el kit ref. 1 (clutch completo, 500280465-0001) · aprox.: porque, cuando
  - que: El anillo elástico que traba el portadiscos (3) en el eje de la caja. En el catálogo figura con otro nombre (mira «Para pedirla»), pero en la foto es un seguro.
  - sirve: Impide que el portadiscos se salga del eje.
  - porque: Cada vez que lo saques, va uno nuevo. Un seguro abierto puede soltarse andando.
  - cuando: Cámbialo cada vez que lo saques.
  - fallas: maluso: Se abre de más al sacarlo y ya no aprieta.
  - sintomas: Ruido metálico dentro del clutch; al abrir, el seguro está abierto o fuera de su canal.
  - arrastra: Seguro flojo → el portadiscos (3) se corre y destroza los discos (5).
  - conecta: 3, 12 · efectos: 0
- **14 · Tornillos de la portabalinera** · reutiliza · taller · Tornillo Prensa Clutch 6x25 125 · 3 piezas (6 × 25) · también en el kit ref. 1 (clutch completo, 500280465-0001) · también en el kit ref. 15 (centro slipper armado, PrensCluSliCGR) · aprox.: porque, cuando
  - que: Tres tornillos de 6 × 25 (medida del catálogo) que pasan por la portabalinera (9) y los resortes (8) y se enroscan en las torres del presionador (4).
  - sirve: Unen la portabalinera con el presionador: así los resortes, apoyados en el portadiscos, tiran del presionador contra los discos.
  - porque: Si la rosca y la cabeza están sanas, se vuelven a poner. Al armar, en cruz y con el torque del manual de servicio: no a ojo.
  - cuando: Revísalos cada vez que abras el clutch.
  - fallas: maluso: Si se aprietan de más, la rosca se barre; si quedan flojos, se sueltan.
  - sintomas: Un tornillo flojo o con la cabeza redondeada.
  - arrastra: Tornillo flojo → uno de los resortes (8) aprieta menos y el clutch patina de un lado.
  - conecta: 9, 8, 4 · efectos: 0

## Cómo funciona
1. 1 · Ralentí en neutro. Con la palanca suelta, los resortes aprietan los discos: el cigüeñal mueve la corona y la corona mueve el eje de la caja, pero en neutro la rueda no se mueve.
2. 2 · Aprietas la palanca. El cable gira la leva de la tapa, el empujador mueve la portabalinera y el presionador se aleja: los discos se separan y el eje de la caja se queda quieto.
3. 3 · Metes primera. Con los discos sueltos el eje está quieto y el cambio entra sin golpe. Si suena «clac» fuerte, el clutch está arrastrando.
4. 4 · Sueltas despacio. En el punto de fricción los discos se rozan y patinan un poco: el eje arranca despacio y la moto sale suave. Aquí es donde más se gastan.
5. 5 · Palanca suelta. Los resortes aprietan del todo: el eje gira con la corona y toda la fuerza va a la rueda.
6. 6 · Rebajas de golpe. La rueda empuja al motor: las rampas separan un poco el presionador y los discos patinan a propósito. Así la rueda trasera no brinca. Si el cable no tiene juego libre, el clutch patina siempre, no solo al rebajar.

## Si falla
- **Cable sin juego libre**: Empujador: El cable queda tenso y la leva sigue empujando el empujador. → Presionador (rampas del slipper): El presionador no aprieta del todo los discos. → Discos de fricción: Los discos patinan en subida y se queman. → Discos separadores: Los separadores se recalientan, se azulan y se tuercen.
- **Aceite viejo o equivocado**: Discos de fricción: Con aceite para carro o muy viejo, los discos resbalan y se vitrifican. → Resortes del clutch: El calor de patinar cansa los resortes. → Presionador (rampas del slipper): El presionador se azula y aprieta disparejo: patina aunque cambies los discos.
- **Corona con escalones**: Corona del clutch: Las orejas de los discos marcan escalones en las ventanas de la corona. → Discos de fricción: Los discos se traban en los escalones y no se separan bien. → Discos separadores: Los separadores siguen arrastrando: la moto se mueve con la palanca apretada. → Portadiscos: El portadiscos recibe golpes y se marca también.

## Cuándo
- Cambiar aceite del motor: Según el plan de tu moto (km aproximados). Baña el clutch: SAE 20W-50, API SN o superior, JASO MA2. · Manual del propietario AKT NKD 125 (versión anterior, escaneado), pp. 43-44 (impresas 41-42): cada 2.000 a 2.500 km y SAE 20W50. Seguro
- Revisar juego de la palanca del clutch: En cada cambio de aceite. O antes, si el clutch patina o arrastra. · Práctica de taller; el manual escaneado no se leyó en esta parte. Aproximado
- Revisar discos, resortes y rampas: Si patina con el juego bien ajustado. O si la rueda trasera brinca al rebajar. · Práctica de taller. Aproximado

## Fuentes y certezas
- Seguro: Números, nombres, códigos y cantidades de las 15 piezas: catálogo de partes AKT NKD 125 CBS 2025, fig. E-4 «Sistema clutch slipper» (p. 5).
- Seguro: Aceite 20W-50, API SN, JASO MA2: manual del propietario AKT NKD 125 (versión anterior), pp. 43-44.
- Aprox.: Proporciones, vista y orden del dibujo: tomados de las fotos del catálogo, en vista caballera con el eje de la caja hacia ti.
- Aprox.: Orden interno (presionador adentro, portadiscos afuera) y cómo actúan las rampas del slipper: deducido de las fotos del catálogo y de la práctica de taller.
- Aprox.: Torques, largo libre de los resortes, espesor de los discos y juego libre de la palanca: no están en lo leído del manual; van como «manual de servicio» o «sin dato».
- Aprox.: Vista de la lámina: de frente y de tres cuartos (caballera), para que se vea la pila de discos.

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `manual-usuario-nkd125.pdf`: sin texto con esas piezas (¿escaneado?)
  claves buscadas: arandela, balinera, clutch, corona, discos, empujador, portabalinera, portadiscos, presionador, resortes, seguro, slipper, tornillos · para más: `buscar_manual.py akt-nkd125 "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Confirmar con el manual de servicio el orden interno (¿presionador adentro y portadiscos afuera?) y cómo se sujeta el centro (seguro y arandela).
- El catálogo anota «6 resortes» en la corona (ref. 2) pero vende 3 resortes (ref. 8) y 3 tornillos: confirmar. Aprox.: el slipper suele ser también asistido (las rampas aprietan más los discos al acelerar), y por eso le alcanzan 3 resortes.
- Refs. 5 (6 discos) y 6 (4 separadores «125S») frente al juego slipper (ref. 7): confirmar cuáles lleva la CBS 2025 y cuántos discos de cada uno.
- Torque de los tornillos de la portabalinera, largo libre de los resortes, espesor mínimo de los discos y juego libre de la palanca: manual de servicio.
- garaje/intervalos/akt_nkd_125.json no tiene tarea de clutch y la de aceite va sin km: las filas de «Cuándo» del clutch van sin «tarea».
- Ref. 9 y ref. 14 no traen código en el catálogo.
- Los kits (refs. 1, 7 y 15) van en «kits», sin dibujo: falta un aviso propio en el panel de la derecha (propuesta para el motor).
- Aceite: el manual del propietario (p. 43, impresa 41) dice cada 2.000 a 2.500 km; garaje/intervalos/akt_nkd_125.json lo tiene sin km (llenarlo allí).
