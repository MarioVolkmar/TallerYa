<!-- json 2fbbc2333a2c -->
# Revisión rápida · nmax-fig5

Bomba de agua · Yamaha NMAX 155 · catálogo nmax-bbe4 fig. 5 · página `motor/nmax-fig5.html`

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 1 avisos.
  - aviso: armado transparente: 11·11 y 7·7 muy juntos (0.0 px de radio); solo se ven al tocar la pieza
- Medición: Bloqueantes: ninguno · Medible APRUEBA · Notas estimadas (criterios medibles): 6: 4 · 8: 5.0 · 9: 5.0 · 10: 5.0 · 11: 4.8 · 12: 4.8  → promedio 4.77

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 Tapa de la bomba ×1 · 2 Sello de la bomba ×1 · 3 O-ring de la tapa ×1 · 4 Caja de la bomba ×1 · 5 Eje con rotor ×1 · 6 Seguro del eje ×1 · 7 Rodamientos del eje ×2 · 8 Tornillos de la tapa ×3 · 9 Arandela del drenaje ×1 · 10 Pasadores guía ×2 · 11 O-ring grande de la caja ×1 · 12 Tornillo corto de la caja ×1 · 13 Tornillos largos de la tapa y la caja ×2 · 14 O-ring chico de la caja ×1

## Grupos (nombre (id); tornillería aparte)
- **Tapa y drenaje** [tapa]: Tapa de la bomba (1), O-ring de la tapa (3), Arandela del drenaje (9) · Tornillos de la tapa (8) · Tornillos largos de la tapa y la caja (13)
- **Caja, eje y sello** [caja]: Caja de la bomba (4), Pasadores guía (10), O-ring grande de la caja (11), O-ring chico de la caja (14), Eje con rotor (5), Sello de la bomba (2), Rodamientos del eje (7), Seguro del eje (6) · Tornillo corto de la caja (12)

## Desarme
1. Drenaje y tapa. Motor frío. Abre el tapón del radiador y, sobre un recipiente, quita el tornillo (8) de drenaje y su arandela (9). Suelta la manguera (fig. 6), los otros dos tornillos (8), los dos largos (13) y la tapa (1) con su o-ring (3). Arandela y o-ring nuevos.
2. Caja (taller). Quita el tornillo corto (12) y saca la caja (4) derecho, sin palanca: el eje se suelta del árbol de levas. Salen los pasadores (10) y los o-rings grande (11) y chico (14) (nuevos). Gira el eje: si raspa o juega, paso 3. Al armar, que encaje sin forzar.
3. Eje y sello (taller, prensa). Quita el seguro (6) de la punta del eje y saca el eje con rotor (5) por el lado del rotor; luego a prensa los rodamientos (7) y el sello (2). Al armar: sello nuevo, rodamientos derechos, el eje y al final el seguro en su ranura.

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **1 · Tapa de la bomba** · reutiliza · facil · COVER, HOUSING · 1 pieza · aprox.: sirve, sintomas, fallas, porque
  - que: El plato de aluminio que cierra la bomba por fuera, con la boca donde entra la manguera que viene del radiador y el tornillo de drenaje con su arandela (9); la sujetan tres tornillos y los dos largos (13) de la caja.
  - sirve: Forma la cámara donde gira el rotor (5) y lleva el refrigerante frío a su centro.
  - porque: Sana se vuelve a usar con o-ring (3) nuevo; corroída o rajada, nueva. Al armar: tornillos parejos al torque del manual de servicio.
  - cuando: Cambio del refrigerante cada 24.000 km o 24 meses; nivel del depósito antes de rodar, en frío.
  - fallas: edad: El o-ring se endurece y deja de sellar.; humedad: Agua sola, sin refrigerante, la corroe por dentro con el tiempo.
  - sintomas: Gotea por el borde de la tapa.; Gotea por el tornillo de drenaje.
  - arrastra: Tapa que rezuma → baja el nivel → el motor se recalienta.
  - conecta: 3, 8, 9, 13, 5 · efectos: 0
- **2 · Sello de la bomba** · cambia · taller · SEAL · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El sello mecánico que va metido a presión en la caja (4), alrededor del eje del rotor (5).
  - sirve: Separa el refrigerante de la cámara del lado del aceite y de los rodamientos (7).
  - porque: Si gotea va nuevo, y siempre que saques el eje: no se repara. Se monta a prensa y derecho.
  - cuando: Mira si gotea en la revisión de cada 6.000 km o 6 meses; va nuevo si gotea o cuando saques el eje, y se mira con cada cambio de refrigerante (24.000 km o 2 años).
  - fallas: edad: Las caras del sello se gastan con los kilómetros.; humedad: Refrigerante viejo o agua dura deja sarro que raya el sello.
  - sintomas: Gota de refrigerante debajo de la caja.; Aceite lechoso o color café con leche.; Baja el nivel del depósito sin fuga a la vista.
  - arrastra: Sello que pasa → refrigerante al lado del aceite → aceite lechoso → desgaste del motor.
  - conecta: 5, 4, 7 · efectos: 0
- **3 · O-ring de la tapa** · cambia · facil · O-RING · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El anillo de caucho grande que sella la unión de la tapa (1) con la caja (4).
  - sirve: No deja salir refrigerante por el borde de la tapa.
  - porque: Cada vez que abras la tapa va nuevo.
  - cuando: Cuando abras la tapa.
  - fallas: edad: Se endurece con el calor.; maluso: Se pellizca si se monta seco o torcido.
  - sintomas: Gotea por el borde de la tapa.
  - arrastra: O-ring duro → gotea → baja el nivel.
  - conecta: 1, 4 · efectos: 0
- **4 · Caja de la bomba** · reutiliza · taller · COVER, CYLINDER HEAD SIDE 3 · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando, que
  - que: La pieza de aluminio que va pegada al costado de la culata y aloja el eje, el sello y los rodamientos; por la boca del o-ring chico (14) manda el refrigerante al motor.
  - sirve: Sostiene el eje alineado con el árbol de levas y guía el refrigerante del rotor (5) al motor.
  - porque: Sana se vuelve a usar con o-rings nuevos; rajada o con el asiento del sello gastado, nueva.
  - cuando: Cuando cambies el sello o los rodamientos.
  - fallas: edad: Los o-rings de su unión se endurecen.; maluso: Sacarla con palanca rompe el borde o las orejas.
  - sintomas: Fuga entre la caja y la culata.; Gota bajo la bomba.
  - arrastra: Caja rajada → fuga → el motor se recalienta.
  - conecta: 11, 14, 10, 12, 13, 2 · efectos: 0
- **5 · Eje con rotor** · reutiliza · taller · IMPELLER SHAFT ASSY · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando, que
  - que: El eje de acero con el rotor de aspas curvas en la punta; la otra punta encaja en el árbol de levas (fig. 4).
  - sirve: Gira con el árbol de levas, a la mitad de las rpm del motor, y empuja el refrigerante del centro hacia el borde y al cilindro.
  - porque: Con aspas comidas o el eje rayado donde trabaja el sello va nuevo; sano se vuelve a usar, siempre con sello nuevo.
  - cuando: Cuando cambies el sello o los rodamientos.
  - fallas: humedad: Agua sola, sin refrigerante, corroe las aspas; si es dura, deja sarro.; desgaste: El eje se gasta donde trabaja el sello.
  - sintomas: El motor se recalienta aunque el nivel esté bien.; Ruido o zumbido en la bomba.
  - arrastra: Aspas comidas → mueve poco refrigerante → el motor se recalienta.
  - conecta: 2, 7, 6, 4 · efectos: 0
- **6 · Seguro del eje** · cambia · taller · CIRCLIP · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El anillo de acero abierto que va en la ranura de la punta del eje (5), del lado de la culata, detrás de los rodamientos (7).
  - sirve: Traba el eje (5) contra los rodamientos (7) para que no se corra hacia el rotor.
  - porque: Va nuevo cada vez que saques el eje: al abrirlo pierde presión en la ranura. Se pone con pinza de seguros y bien metido en toda la ranura del eje.
  - cuando: Cuando saques el eje.
  - fallas: maluso: Se deforma si se saca o se pone sin la pinza adecuada.
  - sintomas: Ruido o juego del eje.
  - arrastra: Seguro fuera de su ranura → el eje se corre → daña el sello.
  - conecta: 5, 7 · efectos: 0
- **7 · Rodamientos del eje** · cambia · taller · BEARING · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Los dos rodamientos de bolas que sostienen el eje del rotor (5) dentro de la caja (4), entre el sello (2) y el seguro (6).
  - sirve: Dejan girar el eje suave y centrado.
  - porque: Ásperos o con juego van nuevos, los dos, a prensa y derechos, con sello nuevo.
  - cuando: Gíralos con la mano cuando saques la caja.
  - fallas: desgaste: Las bolas y las pistas se gastan con los kilómetros.; humedad: Si el sello pasa, el refrigerante los oxida.
  - sintomas: Zumbido que sube con las rpm.; Juego del rotor al moverlo con la mano.
  - arrastra: Rodamiento con juego → el eje se descentra → daña el sello → gotea.
  - conecta: 5, 6, 2 · efectos: 0
- **8 · Tornillos de la tapa** · reutiliza · facil · BOLT, FLANGE · 3 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Los tres tornillos con brida que sujetan la tapa (1) a la caja; el que lleva la arandela (9) es el de drenaje.
  - sirve: Aprietan la tapa contra su o-ring; el de la arandela deja vaciar el refrigerante.
  - porque: Sanos se vuelven a usar. Al armar: parejos, alternando entre ellos y al torque del manual de servicio.
  - cuando: El de drenaje, al cambiar el refrigerante; los tres, cuando abras la tapa.
  - fallas: maluso: Apretados de más se barre la rosca del aluminio.
  - sintomas: Gotea por la tapa o por el drenaje.
  - arrastra: Rosca barrida → la tapa no aprieta → gotea.
  - conecta: 1, 9, 3 · efectos: 0
- **9 · Arandela del drenaje** · cambia · facil · GASKET · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La arandela de sello que va bajo el tornillo (8) de drenaje.
  - sirve: Sella el tornillo de drenaje para que no gotee.
  - porque: Va nueva cada vez que abras el drenaje.
  - cuando: Cuando cambies el refrigerante.
  - fallas: edad: Se aplasta al apretar y ya no vuelve a sellar igual.
  - sintomas: Gota en el tornillo de drenaje.
  - arrastra: Arandela vieja → gotea → baja el nivel.
  - conecta: 8, 1 · efectos: 0
- **10 · Pasadores guía** · reutiliza · taller · PIN, DOWEL · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Los dos pasadores huecos que centran la caja (4) sobre la culata.
  - sirve: Alinean la caja para que el eje entre derecho en el árbol de levas.
  - porque: Sanos se vuelven a usar; si salen golpeados, nuevos. Que no falte ninguno al armar.
  - cuando: Cuando saques la caja.
  - fallas: maluso: Se pierden o se caen al motor al desarmar.
  - sintomas: Fuga en la unión de la caja.; La caja no asienta pareja.
  - arrastra: Pasador olvidado → caja torcida → el eje roza → daña el sello.
  - conecta: 4, 11 · efectos: 0
- **11 · O-ring grande de la caja** · cambia · taller · O-RING · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El anillo de caucho grande que sella la unión de la caja (4) con la culata, alrededor del eje.
  - sirve: No deja salir aceite por esa unión.
  - porque: Cada vez que saques la caja va nuevo, untado con aceite.
  - cuando: Cuando saques la caja.
  - fallas: edad: Se endurece con el calor del motor.; maluso: Se pellizca si se monta seco o torcido.
  - sintomas: Rezuma aceite entre la caja y la culata.
  - arrastra: O-ring duro → rezuma aceite → baja el nivel del aceite.
  - conecta: 4, 14 · efectos: 0
- **12 · Tornillo corto de la caja** · reutiliza · taller · BOLT, FLANGE DEEP RECESS · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El tornillo con brida de la oreja de arriba de la caja (4).
  - sirve: Aprieta la caja contra la culata.
  - porque: Sano se vuelve a usar. Al armar: al torque del manual de servicio y no lo cambies de hueco con los largos de la tapa.
  - cuando: Cuando saques la caja.
  - fallas: maluso: Apretado de más se barre la rosca de la culata.
  - sintomas: Fuga en la unión de la caja.
  - arrastra: Tornillo largo en el hueco corto → toca fondo → la caja queda floja.
  - conecta: 4, 13 · efectos: 0
- **13 · Tornillos largos de la tapa y la caja** · reutiliza · facil · BOLT, FLANGE DEEP RECESS · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Los dos tornillos con brida que cruzan las orejas de abajo de la tapa (1) y la caja (4) hasta la culata: sujetan las dos.
  - sirve: Aprietan la tapa y la caja contra la culata.
  - porque: Sanos se vuelven a usar. Al armar: parejos y al torque del manual de servicio.
  - cuando: Cuando abras la tapa o saques la caja.
  - fallas: maluso: Apretados de más se barre la rosca de la culata.
  - sintomas: Fuga en la unión de la caja.
  - arrastra: Tornillo flojo → la caja no asienta → fuga.
  - conecta: 4, 1, 12 · efectos: 0
- **14 · O-ring chico de la caja** · cambia · taller · O-RING · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando, que
  - que: El anillo de caucho chico de la salida de la caja (4) hacia el cilindro.
  - sirve: Sella el paso del refrigerante de la bomba al motor.
  - porque: Cada vez que saques la caja va nuevo.
  - cuando: Cuando saques la caja.
  - fallas: edad: Se endurece con el calor.; maluso: Se pellizca si se monta seco o torcido.
  - sintomas: Gota de refrigerante entre la caja y el motor.
  - arrastra: O-ring duro → gotea → baja el nivel.
  - conecta: 4, 11 · efectos: 0

## Cómo funciona
1. 1 · Motor apagado. La bomba no tiene motor propio: su eje (5) encaja en la punta del árbol de levas (fig. 4). Con el motor quieto, nada se mueve.
2. 2 · Ralentí. El árbol de levas gira a la mitad que el cigüeñal, y la bomba igual: el rotor (5) mueve poco refrigerante, lo justo para el motor en reposo.
3. 3 · Acelerando. Más rpm, más caudal; con el motor caliente y el termostato abierto, el refrigerante frío del radiador entra al centro del rotor (5), las aspas lo tiran hacia el borde y la caja (4) lo manda al cilindro.
4. 4 · El sello y los rodamientos. Los dos rodamientos (7) sostienen el eje y el sello (2) separa el refrigerante del lado del aceite. Sello sano = caja seca por fuera.
5. 5 · Cuando el sello pasa. El refrigerante gotea por la caja o se mezcla con el aceite (lechoso). Va sello (2) nuevo y se revisan los rodamientos (7). Usa refrigerante: el agua destilada es solo de emergencia y se cambia pronto.

## Si falla
- **Agua en vez de refrigerante**: Eje con rotor: Sin refrigerante, el agua corroe las aspas del rotor y deja sarro. → Sello de la bomba: El sarro raya las caras del sello. → Caja de la bomba: Gotea por la caja y baja el nivel: el motor se recalienta.
- **Sello que pasa**: Sello de la bomba: El sello gastado deja pasar refrigerante. → Rodamientos del eje: El agua llega a los rodamientos y los oxida. → Eje con rotor: El eje juega, zumba y la fuga crece.
- **Caja sacada a palanca**: Caja de la bomba: La palanca marca el borde de la caja. → O-ring grande de la caja: El o-ring no asienta y rezuma. → Pasadores guía: La palanca también golpea los pasadores: la caja no centra y ni el o-ring nuevo sella.

## Cuándo
- Refrigerante: cambiar: Cada 24.000 km o 24 meses (en el taller), con arandela de drenaje nueva. · Manual del propietario Yamaha NM-X 2022 B6Y4 (B6Y-F8199-S0), Yamaha Motor Argentina, cuadro general de mantenimiento (pág. 9-2 a 9-6; cada columna es 'X km o N meses'), fila 'Cambiar refrigerante' (marca en 24.000 km o 24 meses); consultado el 14-nov-2026 Seguro
- Nivel del depósito: Antes de cada uso, con el motor frío. · manual del propietario NMAX 155 (B6Y4, 2022: otra versión de la BBE4), págs. 9-15 y 9-16 Seguro
- Fugas en la bomba: Cada 6.000 km o 6 meses, con la revisión de mangueras, mira si hay gotas bajo la bomba y si el aceite sale lechoso. · Manual del propietario B6Y4 2022, pág. 9-6, fila 22 (revisar el sistema de refrigeración cada 6.000 km o 6 meses); mirar la bomba en esa revisión: práctica de taller Aproximado

## Fuentes y certezas
- Seguro: Números, nombres, cantidades y códigos: catálogo de partes Yamaha NMAX 155 (BBE4, Colombia), fig. 5 «Water pump».
- Seguro: Refrigerante cada 24.000 km o 24 meses y nivel antes de cada uso: manual del propietario NMAX 155 (B6Y4, 2022: otra versión de la BBE4), págs. 9-15 a 9-17 y cuadro de mantenimiento.
- Aprox.: Dibujo simplificado de lado (lado de la moto sin comprobar), con el eje hacia el lector: el eje, el sello, los rodamientos y el seguro solo se ven desarmados.
- Aprox.: Bomba movida por la punta del árbol de levas, orden del desarme, cuál tornillo es el de drenaje y dónde va el o-ring chico: plano y práctica de taller (no hay manual de servicio de la NMAX en la carpeta).
- Aprox.: Rpm de ralentí y de aceleración en «Cómo funciona»: aprox. Torques: sin dato (manual de servicio).
- Aprox.: Fallas, síntomas y decisiones: práctica de taller.

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `yamaha-nmax-155-2022-B6Y4-manual-propietario.pdf` (manual de propietario, sin torques de chasis ni motor; 112 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 71 (impresa 9-10, 2 piezas), 78 (impresa 9-17, 2 piezas), 79 (impresa 9-18, 2 piezas), 80 (impresa 9-19, 2 piezas), 93 (impresa 9-32, 2 piezas), 94 (impresa 9-33, 2 piezas)
  claves buscadas: arandela, bomba, chico, grande, pasadores, rodamientos, rotor, seguro, sello, tornillo, tornillos · para más: `buscar_manual.py nmax-bbe4 "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Torques de los tornillos de la tapa, de la caja y del drenaje: no hay manual de servicio de la NMAX.
- Cómo encaja el eje en el árbol de levas, hacia dónde sale el eje a prensa y si la caja tiene agujero testigo: confirmar con el manual de servicio.
- 3D: ninguno por ahora (el rotor sería candidato a `torno`).
