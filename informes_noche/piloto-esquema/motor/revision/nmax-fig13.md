<!-- json 99d7b53c1d7f -->
# Revisión rápida · nmax-fig13

Transmisión final · Yamaha NMAX 155 · catálogo nmax-bbe4 fig. 13 · página `motor/nmax-fig13.html`

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 5 avisos.
  - aviso: armado transparente: 12·12 y 10·10 muy juntos (0.0 px de radio); solo se ven al tocar la pieza
  - aviso: regresión: el paso 3 decía «N·m» y ya no (ponlo de vuelta o muévelo a la ficha a propósito)
  - aviso: cadena «Retén de entrada vencido» (1): «los engranajes», pero el catálogo trae 1
  - aviso: funciona[0]: «los engranajes», pero el catálogo trae 1
  - aviso: funciona[4]: «los engranajes», pero el catálogo trae 1
- Medición: Bloqueantes: ninguno · Medible APRUEBA · Notas estimadas (criterios medibles): 6: 5 · 8: 4.7 · 9: 5.0 · 10: 5.0 · 11: 4.8 · 12: 4.8  → promedio 4.88

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 Eje intermedio ×1 · 2 Rodamientos del eje intermedio ×2 · 3 Eje de la rueda ×1 · 4 Engranaje de la rueda ×1 · 5 Seguro del engranaje ×1 · 6 Rodamiento interior del eje de la rueda ×1 · 7 Rodamiento exterior del eje de la rueda ×1 · 8 Retén del eje de la rueda ×1 · 9 Eje de entrada ×1 · 10 Rodamiento grande del eje de entrada ×1 · 11 Retén del eje de entrada ×1 · 12 Rodamiento chico del eje de entrada ×1

## Grupos (nombre (id); tornillería aparte)
- **Eje intermedio** [intermedio]: Eje intermedio (1), Rodamientos del eje intermedio (2)
- **Eje de la rueda** [rueda]: Eje de la rueda (3), Engranaje de la rueda (4), Rodamiento interior del eje de la rueda (6), Rodamiento exterior del eje de la rueda (7), Retén del eje de la rueda (8) · Seguro del engranaje (5)
- **Eje de entrada** [entrada]: Eje de entrada (9), Rodamiento grande del eje de entrada (10), Retén del eje de entrada (11), Rodamiento chico del eje de entrada (12)

## Desarme
1. Eje intermedio (taller). Con aceite drenado, rueda (fig. 23) y tapa (lado de la rueda) fuera: saca el eje intermedio (1). Gira sus rodamientos (2) (caja y tapa): ásperos, con extractor. Al armar: empaque nuevo, drenaje con junta nueva a 20 N·m y 0,10 L.
2. Eje de la rueda (taller). Quita el seguro (5) y saca el engranaje (4); retira el eje (3) por el lado de la tapa. El retén (8) sale primero; luego el rodamiento exterior (7) y el interior (6), con extractor. Al armar: retén nuevo y seguro nuevo, bien en su ranura.
3. Eje de entrada (taller). Con el embrague fuera (fig. 12), saca el eje de entrada (9); el retén (11), el rodamiento grande (10) y el chico (12) del fondo salen con extractor. Al armar: retén nuevo engrasado.

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **1 · Eje intermedio** · cambia · taller · MAIN AXLE COMP. (12T/56T) · 1 pieza · aprox.: sirve, sintomas, fallas, porque
  - que: El eje con un engranaje grande de 56 dientes y un piñón de 12, todo de una sola pieza.
  - sirve: Baja las vueltas dos veces: recibe el giro del eje de entrada (9) con el grande y lo pasa con el piñón al engranaje de la rueda (4).
  - porque: Con dientes picados o despostillados va nuevo: no se repara. Mira también el engranaje con el que trabaja.
  - cuando: Aceite de la caja a los 1.000 km y luego cada 12.000 km o 1 año (10W-40, 0,10 L; manual B6Y4 2022, otra versión).
  - fallas: desgaste: Los dientes se gastan si el aceite está viejo o falta.; maluso: Arrancar fuerte con la moto cargada golpea los dientes.
  - sintomas: Zumbido o aullido que sube con la velocidad.; Golpeteo al acelerar o soltar el acelerador.
  - arrastra: Aceite viejo → dientes picados → zumbido → se rompe un diente.
  - conecta: 2, 9, 4 · efectos: 0
- **2 · Rodamientos del eje intermedio** · cambia · taller · BEARING · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Los dos rodamientos de bolas que sostienen el eje intermedio (1), uno en la caja y otro en la tapa.
  - sirve: Lo dejan girar suave y alineado con los otros ejes.
  - porque: Ásperos o con juego van nuevos, a presión y derechos.
  - cuando: Gíralos con la mano cuando abras la caja.
  - fallas: desgaste: Las bolas y las pistas se gastan con los kilómetros.; humedad: Agua en el aceite los oxida.
  - sintomas: Zumbido que sube con la velocidad.
  - arrastra: Rodamiento gastado → el eje se ladea → los dientes trabajan mal → ruido y desgaste.
  - conecta: 1 · efectos: 0
- **3 · Eje de la rueda** · cambia · taller · AXLE, DRIVE · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El eje largo de acero con estrías que sale de la caja hacia la rueda trasera.
  - sirve: Recibe el giro del engranaje (4) y lo lleva al cubo de la rueda por sus estrías (fig. 23).
  - porque: Con estrías gastadas o rosca dañada va nuevo, con retén nuevo.
  - cuando: Míralo cada vez que saques la rueda trasera.
  - fallas: desgaste: Las estrías se gastan si la tuerca de la rueda queda floja.; maluso: Golpearlo al sacar la rueda daña la rosca.
  - sintomas: Juego de la rueda trasera hacia los lados.; Gotea aceite por el retén del eje.
  - arrastra: Tuerca floja → estrías gastadas → la rueda juega → se daña el retén y gotea.
  - conecta: 4, 5, 6, 7, 8 · efectos: 0
- **4 · Engranaje de la rueda** · cambia · taller · GEAR, 1ST WHEEL (35T) · 1 pieza · aprox.: sirve, sintomas, fallas, porque
  - que: El engranaje grande de 35 dientes que va en el eje de la rueda (3), sujeto con su seguro (5).
  - sirve: Recibe el giro del piñón del eje intermedio (1) y mueve el eje de la rueda con más fuerza y menos vueltas.
  - porque: Con dientes picados va nuevo, y se revisa el piñón del eje intermedio.
  - cuando: Aceite de la caja a los 1.000 km y luego cada 12.000 km o 1 año (10W-40, 0,10 L; manual B6Y4 2022, otra versión).
  - fallas: desgaste: Los dientes se gastan con aceite viejo o poco aceite.; maluso: Arranques bruscos con carga golpean los dientes.
  - sintomas: Zumbido o aullido que sube con la velocidad.; Golpeteo al acelerar o soltar el acelerador.
  - arrastra: Poco aceite → dientes calientes → se pican → zumbido.
  - conecta: 3, 5, 1 · efectos: 0
- **5 · Seguro del engranaje** · cambia · taller · CIRCLIP · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El anillo de acero abierto que va en una ranura del eje de la rueda (3).
  - sirve: Sostiene el engranaje (4) en su sitio para que no se corra sobre el eje.
  - porque: Va nuevo cada vez que lo saques: deformado no agarra.
  - cuando: Cuando saques el engranaje.
  - fallas: maluso: Se deforma si se saca sin la pinza adecuada.
  - sintomas: Golpeteo en la caja.
  - arrastra: Seguro flojo → el engranaje se corre → dientes mal apoyados → se rompen.
  - conecta: 4, 3 · efectos: 0
- **6 · Rodamiento interior del eje de la rueda** · cambia · taller · BEARING · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El rodamiento de bolas del eje de la rueda (3) del lado del cárter, hacia el embrague.
  - sirve: Sostiene la punta de adentro del eje.
  - porque: Áspero o con juego va nuevo, a presión y derecho.
  - cuando: Gíralo con la mano cuando abras la caja.
  - fallas: desgaste: Se gasta con los kilómetros.; humedad: Agua en el aceite lo oxida.
  - sintomas: Zumbido que sube con la velocidad.
  - arrastra: Rodamiento gastado → el eje se ladea → ruido y desgaste de dientes.
  - conecta: 3, 7 · efectos: 0
- **7 · Rodamiento exterior del eje de la rueda** · cambia · taller · BEARING · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El rodamiento de bolas del eje de la rueda (3) en la tapa de la caja, del lado de la rueda, junto a su retén (8).
  - sirve: Sostiene el eje donde carga el peso de la rueda.
  - porque: Áspero o con juego va nuevo, con retén nuevo.
  - cuando: Con la rueda fuera, mueve el eje: no debe tener juego ni sonar áspero.
  - fallas: desgaste: Es el que más carga: se gasta primero.; humedad: Si el retén pasa, entra agua y lo oxida.
  - sintomas: Zumbido que sube con la velocidad.; Juego de la rueda trasera.
  - arrastra: Retén vencido → entra agua → rodamiento oxidado → juego de la rueda.
  - conecta: 3, 8, 6 · efectos: 0
- **8 · Retén del eje de la rueda** · cambia · taller · OIL SEAL · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El retén de caucho donde el eje de la rueda (3) sale de la caja.
  - sirve: No deja salir el aceite de la caja ni entrar agua o polvo.
  - porque: Si gotea va nuevo: no se repara. Para cambiar solo el retén basta sacar la rueda: no hay que abrir la caja. Va nuevo cada vez que saques el eje; con grasa en el labio.
  - cuando: Míralo cada vez que saques la rueda trasera.
  - fallas: edad: El labio se endurece con el calor.; maluso: Un eje con juego o rayado lo daña.
  - sintomas: Mancha de aceite en el lado de la rueda trasera.; Baja el aceite de la caja.
  - arrastra: Retén que gotea → aceite al freno y la llanta trasera → frena menos y patina.
  - conecta: 3, 7 · efectos: 0
- **9 · Eje de entrada** · cambia · taller · GEAR, PRIMARY DRIVE (16T) · 1 pieza · aprox.: sirve, sintomas, fallas, porque, que
  - que: El eje con el piñón de 16 dientes tallado en él; su punta con estrías recibe el embrague (fig. 12).
  - sirve: Lleva el giro del embrague a la caja y mueve el engranaje grande del eje intermedio (1).
  - porque: Con dientes o estrías gastados va nuevo, con retén nuevo.
  - cuando: Aceite de la caja a los 1.000 km y luego cada 12.000 km o 1 año (10W-40, 0,10 L; manual B6Y4 2022, otra versión).
  - fallas: desgaste: El piñón se gasta con aceite viejo.; maluso: Golpes al sacar el embrague dañan las estrías.
  - sintomas: Zumbido o aullido que sube con la velocidad.; Golpeteo al acelerar o soltar el acelerador.; Gotea aceite en la caja de la correa.
  - arrastra: Retén vencido → aceite a la caja de la correa → la correa patina.
  - conecta: 10, 11, 12, 1 · efectos: 0
- **10 · Rodamiento grande del eje de entrada** · cambia · taller · BEARING · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El rodamiento de bolas del eje de entrada (9) del lado del embrague.
  - sirve: Sostiene el eje donde trabaja el embrague.
  - porque: Áspero o con juego va nuevo, a presión y derecho.
  - cuando: Gíralo con la mano cuando abras la caja.
  - fallas: desgaste: Se gasta con los kilómetros.; humedad: Agua en el aceite lo oxida.
  - sintomas: Zumbido que sube con la velocidad de la moto.
  - arrastra: Rodamiento gastado → el eje vibra → daña el retén → gotea aceite a la correa.
  - conecta: 9, 11 · efectos: 0
- **11 · Retén del eje de entrada** · cambia · taller · OIL SEAL · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El retén de caucho donde el eje de entrada (9) pasa de la caja al lado de la correa.
  - sirve: No deja pasar el aceite de la caja a la correa.
  - porque: Si gotea va nuevo, con grasa en el labio; se cambia con el embrague fuera, sin abrir la caja de engranajes. Limpia la correa y las poleas si les llegó aceite.
  - cuando: Míralo cuando abras la caja de la correa (fig. 12).
  - fallas: edad: El labio se endurece con el calor de la correa.; maluso: Un eje con juego lo daña.
  - sintomas: Aceite en la caja de la correa.; La correa patina o huele a quemado.; Baja el aceite de la caja.
  - arrastra: Retén vencido → aceite en la correa → patina → la moto no hala.
  - conecta: 9, 10 · efectos: 0
- **12 · Rodamiento chico del eje de entrada** · cambia · taller · BEARING · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El rodamiento de bolas de la punta de adentro del eje de entrada (9).
  - sirve: Sostiene la punta del eje en el fondo de la caja.
  - porque: Áspero o con juego va nuevo, a presión y derecho.
  - cuando: Gíralo con la mano cuando abras la caja.
  - fallas: desgaste: Se gasta con los kilómetros.; humedad: Agua en el aceite lo oxida.
  - sintomas: Zumbido que sube con la velocidad.
  - arrastra: Rodamiento gastado → el piñón trabaja ladeado → ruido y desgaste.
  - conecta: 9 · efectos: 0

## Cómo funciona
1. 1 · Parada. Con el embrague suelto (fig. 12) el eje de entrada (9) no recibe fuerza del motor; si empujas la moto, la rueda arrastra los engranajes: los engranajes van siempre engranados, no hay cambios.
2. 2 · Primera reducción. El embrague pega y mueve el eje de entrada (9). Su piñón de 16 dientes mueve el engranaje de 56 del eje intermedio (1): 3,5 veces menos vueltas y más fuerza.
3. 3 · Segunda reducción. El piñón de 12 del eje intermedio (1) mueve el engranaje (4) de 35 del eje de la rueda (3): otras 2,9 veces menos. En total, unas 10,2 vueltas de entrada por una de la rueda.
4. 4 · A la rueda. El eje de la rueda (3) sale por su retén (8) y mueve el cubo por las estrías (fig. 23). A más rpm del embrague, más velocidad: la relación nunca cambia.
5. 5 · El aceite. Solo 0,10 L bañan los engranajes y los retenes no lo dejan salir. Cámbialo a los 1.000 km y luego cada 12.000 km o 1 año.

## Si falla
- **Aceite de la caja viejo**: Engranaje de la rueda: El aceite viejo ya no protege los dientes y se pican. → Eje intermedio: El piñón del eje intermedio se pica igual. → Rodamientos del eje intermedio: El piñón picado carga de golpe sus rodamientos: se gastan y zumban más con la velocidad.
- **Retén de entrada vencido**: Retén del eje de entrada: El retén deja pasar aceite al lado de la correa. → Eje de entrada: El piñón del eje de entrada se queda con poco aceite y se gasta. → Eje intermedio: Con poco aceite los engranajes se gastan y zumban.
- **Tuerca de la rueda floja**: Eje de la rueda: Las estrías del eje se gastan y la rueda juega. → Rodamiento exterior del eje de la rueda: El rodamiento exterior carga de lado y se gasta. → Retén del eje de la rueda: El retén ya no sella: gotea aceite hacia el freno.

## Cuándo
- Aceite de la caja: cambiar: A los 1.000 km y luego cada 12.000 km o 1 año. 10W-40 SG o superior, 0,10 L. Perno de drenaje con junta nueva: 20 N·m. · Manual del propietario Yamaha NM-X 2022 B6Y4 (B6Y-F8199-S0), Yamaha Motor Argentina, cuadro general de mantenimiento (pág. 9-2 a 9-6; cada columna es 'X km o N meses'), fila 'Aceite de la transmisión final: cambiar'; consultado el 14-nov-2026 Seguro
- Retenes: Cada vez que saques la rueda trasera o el embrague, mira si hay aceite. · Práctica de taller; no hay manual de servicio de la NMAX en la carpeta Aproximado

## Fuentes y certezas
- Seguro: Números, nombres, cantidades, códigos y dientes de los engranajes: catálogo de partes Yamaha NMAX 155 (BBE4, Colombia), fig. 13 «Transmission».
- Seguro: Aceite de la transmisión final a los 1.000 km y luego cada 12.000 km o 1 año, 10W-40, 0,10 L: manual del propietario NMAX 155 (B6Y4, 2022: otra versión de la BBE4), cuadro de mantenimiento y especificaciones.
- Seguro: Perno de drenaje de la caja con junta nueva, 20 N·m; aceite SG o superior: manual del propietario NMAX 155 (B6Y4, 2022: otra versión de la BBE4), págs. 9-15 y especificaciones.
- Aprox.: Dibujo simplificado desde el lado de la rueda con la tapa de la caja quitada (la tapa va del lado de la rueda, como en las scooters Yamaha); rodamientos y retenes solo se ven desarmados.
- Aprox.: Lado de cada rodamiento y retén y orden del desarme: plano y práctica de taller (no hay manual de servicio de la NMAX en la carpeta).
- Aprox.: Rpm y km/h de «Cómo funciona»: aprox., calculados con los dientes y una llanta 130/70-13 de unos 1,6 m de vuelta.
- Aprox.: Fallas, síntomas y decisiones: práctica de taller.

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `yamaha-nmax-155-2022-B6Y4-manual-propietario.pdf` (manual de propietario, sin torques de chasis ni motor; 112 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 55 (impresa 7-1, 3 piezas), 76 (impresa 9-15, 4 piezas), 83 (impresa 9-22, 2 piezas), 102 (impresa 10-2, 2 piezas), 105 (impresa 11-1, 2 piezas), 109 (impresa 13-1, 3 piezas)
  claves buscadas: engranaje, entrada, final, intermedio, retén, rodamiento, rodamientos, rueda, seguro, transmisión · para más: `buscar_manual.py nmax-bbe4 "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Torques de la tapa de la caja y límites de desgaste de dientes y rodamientos: manual de servicio (el perno de drenaje, 20 N·m, sí está en el del propietario).
- Cómo sale el eje de la rueda (prensa) y en qué mitad queda cada rodamiento; tapa de la caja del lado de la rueda: confirmar con el manual de servicio o una foto.
- 3D: los engranajes serían candidatos a `torno` con dientes; por ahora ninguno.
