<!-- json dccf2e5fcbb5 -->
# Revisión rápida · nmax-fig3

Válvulas y balancines · Yamaha NMAX 155 · catálogo nmax-bbe4 fig. 3 · página `motor/nmax-fig3.html`

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 1 avisos.
  - aviso: armado transparente: 9·9 y 12·12 muy juntos (1.9 px de radio); solo se ven al tocar la pieza
- Medición: - · 

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 Válvula de admisión ×2 · 2 Válvula de escape ×2 · 3 Retén de válvula ×4 · 4 Resorte de válvula ×4 · 5 Seguros de válvula ×8 · 6 Platillo del resorte ×4 · 7 Asiento del resorte ×4 · 8 Balancín de admisión (VVA) ×1 · 9 Tornillo de ajuste ×2 · 10 Tuerca del tornillo de ajuste ×2 · 11 Resorte del balancín ×1 · 12 Plaquita del eje ×1 · 13 Balancín de escape ×1 · 14 Tornillo de ajuste (escape) ×2 · 15 Tuerca (escape) ×2 · 16 Eje del balancín ×2 · 17 Tornillos allen de la placa ×2 · 18 Placa de los ejes ×1 · 19 Tornillo de la placa ×1

## Grupos (nombre (id); tornillería aparte)
- **Placa y ejes de los balancines** [placa]: Placa de los ejes (18), Eje del balancín (16), Plaquita del eje (12) · Tornillos allen de la placa (17) · Tornillo de la placa (19)
- **Balancín de admisión (VVA)** [bal-adm]: Balancín de admisión (VVA) (8), Tornillo de ajuste (9), Tuerca del tornillo de ajuste (10), Resorte del balancín (11)
- **Balancín de escape** [bal-esc]: Balancín de escape (13), Tornillo de ajuste (escape) (14), Tuerca (escape) (15)
- **Válvulas y resortes** [valvulas]: Válvula de admisión (1), Válvula de escape (2), Retén de válvula (3), Resorte de válvula (4), Seguros de válvula (5), Platillo del resorte (6), Asiento del resorte (7)

## Desarme
1. Placa (taller). Motor frío, tapa de la culata fuera (fig. 1) y PMS de compresión (fig. 4). Para la holgura basta hasta aquí. Quita los dos tornillos allen (17) y el tornillo (19) y saca la placa (18). Al armar: tornillos al torque del manual de servicio.
2. Ejes (taller). Saca la plaquita (12) y tira de los ejes (16) de los balancines con el martillo deslizante (herramienta especial) enroscado en su punta. Marca cuál es de admisión y cuál de escape. Al armar: aceite de motor en los ejes.
3. Balancines (taller). Saca el balancín de admisión (8) con su resorte (11) y el de escape (13), cada uno con sus tornillos de ajuste (admisión (9), escape (14)) y tuercas (admisión (10), escape (15)). Al armar: aceite en el rodillo y holgura en frío con galga.
4. Válvulas (taller). Culata y árbol de levas fuera (figs. 1 y 4): comprime el resorte (4) con prensa de válvulas y saca los seguros (5), el platillo (6) y el resorte; luego la válvula (1), el retén (3) y el asiento (7). Igual las otras tres (escape (2)). Al armar: retén nuevo.

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **1 · Válvula de admisión** · cambia · taller · VALVE, INTAKE · 2 piezas · aprox.: sirve, sintomas, fallas, porque
  - que: Las dos válvulas de acero de cabeza ancha, del lado del cuerpo de aceleración.
  - sirve: Abren para dejar entrar la mezcla de aire y gasolina al cilindro y cierran para la compresión.
  - porque: Torcida, quemada o con el vástago gastado va nueva y se asienta. Las dos de admisión se revisan juntas.
  - cuando: Holgura de válvulas: a los 1.000 km y luego cada 6.000 km o 6 meses, en frío y en el taller.
  - fallas: maluso: Sin holgura no cierran del todo y el asiento se quema.; desgaste: Carbón en la cabeza por aceite que pasa por el retén.
  - sintomas: Mínimo inestable, cuesta prender en frío y falta fuerza.; Contra explosión en la admisión.
  - arrastra: Holgura cerrada → la válvula no asienta → pierde compresión → no prende en frío.
  - conecta: 4, 8, 3 · efectos: 0
- **2 · Válvula de escape** · cambia · taller · VALVE, EXHAUST · 2 piezas · aprox.: sirve, sintomas, fallas, porque, que
  - que: Las dos válvulas del lado del escape, de cabeza un poco más chica que las de admisión.
  - sirve: Abren para dejar salir los gases quemados y cierran para la compresión.
  - porque: Quemada o torcida va nueva y se asienta; es la que más calor aguanta.
  - cuando: Holgura de válvulas: a los 1.000 km y luego cada 6.000 km o 6 meses, en frío y en el taller.
  - fallas: maluso: Sin holgura no cierran y se queman con el calor de los gases.; desgaste: El asiento se gasta y la holgura se cierra con los kilómetros.
  - sintomas: Mínimo inestable, cuesta prender en frío y falta fuerza.; Explosiones en el escape al soltar el acelerador.
  - arrastra: Holgura cerrada → la válvula no asienta → los gases la queman → pierde compresión.
  - conecta: 4, 13, 3 · efectos: 0
- **3 · Retén de válvula** · cambia · taller · SEAL, VALVE STEM · 4 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Los cuatro retenes de caucho que abrazan el vástago de cada válvula encima de su guía.
  - sirve: No dejan que el aceite de la culata baje por el vástago al cilindro.
  - porque: Se cambian siempre que saques las válvulas: no se reutilizan.
  - cuando: Cada vez que saques las válvulas.
  - fallas: edad: El caucho se endurece con el calor.
  - sintomas: Humo azul al prender en frío o al soltar el acelerador en bajada.; Baja el aceite sin goteras.
  - arrastra: Retén duro → aceite al cilindro → humo azul → carbón en la válvula.
  - conecta: 1, 2 · efectos: 0
- **4 · Resorte de válvula** · cambia · taller · SPRING, VALVE INNER · 4 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Los cuatro resortes de acero, uno por válvula, entre el asiento (7) y el platillo (6).
  - sirve: Cierran la válvula con fuerza después de que la leva la abre.
  - porque: Más corto que el nuevo o torcido va nuevo; se cambian los cuatro juntos. La medida está en el manual de servicio.
  - cuando: Cuando saques las válvulas.
  - fallas: desgaste: Pierden fuerza con el calor y los kilómetros.
  - sintomas: Pierde fuerza arriba de rpm.; Si uno se parte: cuesta prender y la válvula no cierra.
  - arrastra: Resorte cansado → la válvula rebota a altas rpm → pierde fuerza → puede tocar el pistón.
  - conecta: 5, 6, 7, 1, 2 · efectos: 0
- **5 · Seguros de válvula** · cambia · taller · LOCK, VALVE SPRING RETAINER · 8 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Las ocho medias cuñas de acero, dos por válvula, que entran en la ranura del vástago.
  - sirve: Sostienen el platillo (6) en el vástago para que el resorte (4) quede montado.
  - porque: Gastados o con filo van nuevos. Al armar, mira que queden parejos en la ranura.
  - cuando: Cuando saques las válvulas.
  - fallas: maluso: Mal puestos al armar se saltan.
  - sintomas: Tic-tac fuerte de repente; si se salen, golpe y el motor se para.
  - arrastra: Seguro mal puesto → se suelta la válvula → cae al cilindro → daño grave del motor.
  - conecta: 6, 4, 1, 2 · efectos: 0
- **6 · Platillo del resorte** · cambia · taller · RETAINER, VALVE SPRING · 4 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Los cuatro platillos de acero de arriba del resorte (4), con el hueco cónico de los seguros (5).
  - sirve: Reciben la fuerza del resorte y la pasan a la válvula por los seguros.
  - porque: Con el cono gastado va nuevo, con seguros nuevos.
  - cuando: Cuando saques las válvulas.
  - fallas: desgaste: El cono se gasta y los seguros quedan flojos.
  - sintomas: Tic-tac metálico en la culata, más claro en mínimo.
  - arrastra: Cono gastado → seguros flojos → la válvula se suelta.
  - conecta: 5, 4 · efectos: 0
- **7 · Asiento del resorte** · cambia · taller · SEAT, VALVE SPRING 2 · 4 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Las cuatro arandelas de acero de abajo del resorte (4), apoyadas en la culata.
  - sirve: Protegen la culata de aluminio del roce del resorte.
  - porque: Marcada o partida va nueva.
  - cuando: Cuando saques las válvulas.
  - fallas: desgaste: Se marca con el roce del resorte.
  - sintomas: No da síntomas solo.
  - arrastra: Sin asiento → el resorte se come la culata → pierde fuerza.
  - conecta: 4 · efectos: 0
- **8 · Balancín de admisión (VVA)** · cambia · taller · VALVE ROCKER ARM ASSY · 1 pieza · aprox.: sirve, sintomas, fallas, porque, que
  - que: El balancín doble de las válvulas de admisión, con dos rodillos y un pasador que, con el VVA, une el de la leva alta al balancín: es la pieza del VVA.
  - sirve: Pasa el empuje de la leva a las dos válvulas de admisión; con el VVA cambia de la leva baja a la alta.
  - porque: Con el rodillo picado o el pasador pegado va nuevo: viene armado con sus tornillos de ajuste.
  - cuando: Holgura de válvulas: a los 1.000 km y luego cada 6.000 km o 6 meses, en frío y en el taller.
  - fallas: desgaste: El rodillo y su eje se gastan si el aceite está viejo.; maluso: El pasador del VVA se pega con aceite sucio.
  - sintomas: Tic-tac metálico en la culata, más claro en mínimo.; Prende la luz del VVA pero el motor no tira arriba.
  - arrastra: Aceite viejo → el pasador del VVA se pega → la moto no tira arriba.
  - conecta: 9, 10, 11, 16, 1 · efectos: 0
- **9 · Tornillo de ajuste** · cambia · taller · SCREW, VALVE ADJUSTING · 2 piezas · aprox.: sirve, sintomas, fallas, porque
  - que: Los dos tornillos con ranura del balancín de admisión (8), que tocan la punta de cada válvula de admisión.
  - sirve: Con ellos se ajusta la holgura de las válvulas.
  - porque: Con la punta gastada va nuevo, con su tuerca.
  - cuando: Holgura de válvulas: a los 1.000 km y luego cada 6.000 km o 6 meses, en frío y en el taller.
  - fallas: desgaste: La punta se gasta y la holgura se abre.
  - sintomas: Tic-tac metálico en la culata, más claro en mínimo.
  - arrastra: Punta gastada → holgura grande → tic-tac.
  - conecta: 10, 8, 1 · efectos: 0
- **10 · Tuerca del tornillo de ajuste** · reutiliza · taller · NUT · 2 piezas · aprox.: sirve, sintomas, fallas, porque
  - que: Las tuercas que frenan cada tornillo de ajuste (9) en su balancín.
  - sirve: Dejan fija la holgura después de ajustarla.
  - porque: Se reutiliza si la rosca está sana; apriétala sosteniendo el tornillo para que no se mueva la holgura.
  - cuando: Holgura de válvulas: a los 1.000 km y luego cada 6.000 km o 6 meses, en frío y en el taller.
  - fallas: maluso: Floja, el tornillo se corre y la holgura cambia.
  - sintomas: Tic-tac metálico en la culata, más claro en mínimo.
  - arrastra: Tuerca floja → la holgura cambia → tic-tac o válvula sin cerrar.
  - conecta: 9 · efectos: 0
- **11 · Resorte del balancín** · cambia · taller · SPRING, COIL · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando, que
  - que: El resorte de torsión chico del balancín de admisión (8).
  - sirve: Mantiene el rodillo de la leva alta contra su leva cuando el VVA no la usa.
  - porque: Partido o flojo va nuevo.
  - cuando: Cuando saques el balancín.
  - fallas: desgaste: Pierde fuerza o se parte.
  - sintomas: Ruido en la culata en mínimo.
  - arrastra: Resorte partido → el rodillo golpea la leva → ruido.
  - conecta: 8 · efectos: 0
- **12 · Plaquita del eje** · reutiliza · taller · PLATE · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando, que
  - que: La plaquita de acero de la punta del eje del balancín de admisión.
  - sirve: Frena el eje (16) para que no gire ni se salga.
  - porque: Se reutiliza si no está doblada.
  - cuando: Cuando saques los ejes.
  - fallas: maluso: Se pierde al desarmar.
  - sintomas: No da síntomas sola.
  - arrastra: Plaquita fuera → el eje se corre → el balancín roza.
  - conecta: 16 · efectos: 0
- **13 · Balancín de escape** · cambia · taller · VALVE ROCKER ARM ASSY 2 · 1 pieza · aprox.: sirve, sintomas, fallas, porque
  - que: El balancín de las dos válvulas de escape, con un rodillo.
  - sirve: Pasa el empuje de la leva de escape a las dos válvulas de escape.
  - porque: Con el rodillo picado o juego en el eje va nuevo, con sus tornillos de ajuste.
  - cuando: Holgura de válvulas: a los 1.000 km y luego cada 6.000 km o 6 meses, en frío y en el taller.
  - fallas: desgaste: El rodillo se gasta con aceite viejo.
  - sintomas: Tic-tac metálico en la culata, más claro en mínimo.
  - arrastra: Rodillo gastado → ruido → la holgura cambia.
  - conecta: 14, 15, 16, 2 · efectos: 0
- **14 · Tornillo de ajuste (escape)** · cambia · taller · SCREW, VALVE ADJUSTING · 2 piezas · aprox.: sirve, sintomas, fallas, porque
  - que: Los tornillos con ranura del balancín de escape (13), que tocan la punta de las válvulas de escape.
  - sirve: Con ellos se ajusta la holgura de las válvulas de escape.
  - porque: Con la punta gastada va nuevo, con su tuerca.
  - cuando: Holgura de válvulas: a los 1.000 km y luego cada 6.000 km o 6 meses, en frío y en el taller.
  - fallas: desgaste: La punta se gasta.
  - sintomas: Tic-tac metálico en la culata, más claro en mínimo.
  - arrastra: Holgura cerrada → la válvula de escape no asienta → se quema.
  - conecta: 15, 13 · efectos: 0
- **15 · Tuerca (escape)** · reutiliza · taller · NUT · 2 piezas · aprox.: sirve, sintomas, fallas, porque
  - que: Las tuercas que frenan los tornillos de ajuste (14) del balancín de escape.
  - sirve: Dejan fija la holgura.
  - porque: Se reutiliza con la rosca sana; apriétala sosteniendo el tornillo.
  - cuando: Holgura de válvulas: a los 1.000 km y luego cada 6.000 km o 6 meses, en frío y en el taller.
  - fallas: maluso: Floja, la holgura cambia.
  - sintomas: Tic-tac metálico en la culata, más claro en mínimo.
  - arrastra: Tuerca floja → holgura que cambia → ruido.
  - conecta: 14 · efectos: 0
- **16 · Eje del balancín** · cambia · taller · SHAFT, ROCKER 2 · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Los dos ejes de acero en los que giran los balancines, uno de admisión y otro de escape.
  - sirve: Sostienen cada balancín para que gire alineado con su leva.
  - porque: Con marcas o juego con el balancín va nuevo.
  - cuando: Cuando saques los balancines.
  - fallas: desgaste: Se gastan donde gira el balancín si el aceite está viejo.
  - sintomas: Tic-tac metálico en la culata, más claro en mínimo.
  - arrastra: Eje gastado → balancín con juego → tic-tac.
  - conecta: 8, 13, 12, 18 · efectos: 0
- **17 · Tornillos allen de la placa** · reutiliza · taller · BOLT, HEXAGON SOCKET HEAD · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Los dos tornillos de cabeza allen de la placa (18).
  - sirve: Sujetan la placa a la culata.
  - porque: Se reutilizan; al torque del manual de servicio.
  - cuando: Cuando saques la placa.
  - fallas: maluso: La cabeza allen se barre con una llave gastada.
  - sintomas: No da síntomas solos.
  - arrastra: Tornillo flojo → la placa se mueve → los ejes se corren.
  - conecta: 18 · efectos: 0
- **18 · Placa de los ejes** · reutiliza · taller · PLATE · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando, que
  - que: La placa de acero que va sobre las puntas de los ejes de los balancines.
  - sirve: Sostiene los ejes (16) en su sitio.
  - porque: Se reutiliza si está derecha.
  - cuando: Cuando saques los balancines.
  - fallas: maluso: Se dobla si se aprieta disparejo.
  - sintomas: No da síntomas sola.
  - arrastra: Placa floja → ejes que se corren → el balancín roza.
  - conecta: 17, 19, 16 · efectos: 0
- **19 · Tornillo de la placa** · reutiliza · taller · BOLT, FLANGE DEEP RECESS · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El tornillo con brida del centro de la placa (18).
  - sirve: Sujeta la placa a la culata junto con los allen.
  - porque: Se reutiliza; al torque del manual de servicio.
  - cuando: Cuando saques la placa.
  - fallas: maluso: Pasado de torque barre la rosca de la culata.
  - sintomas: No da síntomas solo.
  - arrastra: Rosca barrida → la placa no aprieta → los ejes se corren.
  - conecta: 18 · efectos: 0

## Cómo funciona
1. 1 · Cerrada. En la compresión la leva no empuja: el resorte (4) tiene la válvula (1) contra su asiento. Entre el tornillo de ajuste (9) y la válvula queda la holgura, un espacio mínimo.
2. 2 · Abre. El árbol de levas gira a la mitad del cigüeñal. La leva levanta el rodillo del balancín (8), que gira en su eje (16) y empuja la válvula: entra la mezcla y el resorte se comprime.
3. 3 · Máximo. En la punta de la leva la válvula está del todo abierta. Luego la leva baja y el resorte (4) cierra la válvula; los seguros (5) y el platillo (6) la sostienen.
4. 4 · VVA. A altas rpm la computadora une el rodillo de la leva alta al balancín de admisión (8): la válvula abre más y más tiempo. Si el indicador está activado, prende la luz del VVA en el tablero.
5. 5 · La holgura. Sin holgura la válvula no cierra y se quema; con mucha, suena tic-tac. Se revisa en frío a los 1.000 km y luego cada 6.000 km o 6 meses, en el taller.

## Si falla
- **Holgura sin revisar**: Tornillo de ajuste: La holgura se cierra con los kilómetros. → Válvula de escape: La válvula de escape no asienta y se quema. → Válvula de escape: Se pierde compresión: cuesta prender en frío.
- **Aceite viejo**: Eje del balancín: Los ejes de los balancines se gastan. → Balancín de admisión (VVA): El pasador del VVA se pega y el rodillo se pica. → Tornillo de ajuste: La holgura cambia y suena tic-tac.
- **Retén de válvula duro**: Retén de válvula: El retén deja bajar aceite por el vástago. → Válvula de admisión: Se hace carbón en la cabeza de la válvula. → Válvula de escape: El carbón también se pega en las de escape y no las deja asentar: menos compresión y fuerza.

## Cuándo
- Holgura de válvulas: Revisar y ajustar en frío a los 1.000 km y luego cada 6.000 km o 6 meses (en el taller). · Manual del propietario Yamaha NM-X 2022 B6Y4 (B6Y-F8199-S0), Yamaha Motor Argentina, cuadro general de mantenimiento (pág. 9-2 a 9-6; cada columna es 'X km o N meses'), fila 'Holgura de las válvulas' (marca en todas las columnas); consultado el 14-nov-2026 Seguro
- Retenes de válvula: Cada vez que saques las válvulas, nuevos. · Práctica de taller; no hay manual de servicio de la NMAX en la carpeta Aproximado

## Fuentes y certezas
- Seguro: Números, nombres, cantidades y códigos: catálogo de partes Yamaha NMAX 155 (BBE4, Colombia), fig. 3 «Valve».
- Seguro: Holgura de válvulas a los 1.000 km y luego cada 6.000 km o 6 meses: manual del propietario NMAX 155 (B6Y4, 2022: otra versión de la BBE4), pág. 9-2.
- Seguro: Indicador del VVA (se enciende al pasar a alta velocidad): manual del propietario NMAX 155 (B6Y4, 2022: otra versión de la BBE4), pág. 6-5.
- Aprox.: Dibujo simplificado de lado con las válvulas de pie; forma de los balancines, lugar del rodillo y del eje: proporciones del plano.
- Aprox.: Para qué sirven el resorte del balancín y las placas: plano y práctica de taller (no hay manual de servicio de la NMAX en la carpeta).
- Aprox.: Levantes y ángulos de «Cómo funciona»: aprox., para ilustrar.
- Aprox.: Fallas, síntomas y decisiones: práctica de taller.

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `yamaha-nmax-155-2022-B6Y4-manual-propietario.pdf` (manual de propietario, sin torques de chasis ni motor; 112 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 57 (impresa 7-3, 3 piezas), 89 (impresa 9-28, 3 piezas), 93 (impresa 9-32, 3 piezas), 94 (impresa 9-33, 3 piezas), 105 (impresa 11-1, 3 piezas), 109 (impresa 13-1, 3 piezas)
  claves buscadas: asiento, balancines, balancín, placa, plaquita, platillo, resorte, retén, seguros, tornillo, tornillos, tuerca, válvula, válvulas · para más: `buscar_manual.py nmax-bbe4 "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Holgura en mm, torques de la placa y de las tuercas de ajuste, largo libre del resorte y límites de vástago y guía: manual de servicio.
- Cómo salen los ejes (martillo deslizante) y a qué rpm cambia el VVA: confirmar con el manual de servicio.
- 3D: ninguno por ahora (la válvula sería candidata a `torno`).
- Resorte 11: en el plano es de torsión, junto al eje del balancín; el dibujo lo pinta como espiral (la ficha ya lo dice). Redibujarlo de torsión si se retoca el arte.
