<!-- json 0ee6ce49688a -->
# Revisión rápida · crypton-valvulas

Válvulas y balancines · catálogo crypton-bf24 fig. 3 · página `motor/crypton-valvulas.html` · hermana `nmax-fig3` (lo heredado sin cambio ya se revisó allá y va resumido)

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 5 avisos.
  - aviso: pasos[0]: «fig./lámina 4» está igual en la hermana (nmax-fig3, otro catálogo): verifícala en el catálogo de esta moto
  - aviso: pasos[1]: «fig./lámina 4» está igual en la hermana (nmax-fig3, otro catálogo): verifícala en el catálogo de esta moto
  - aviso: cabeza.aviso: «fig./lámina 4» está igual en la hermana (nmax-fig3, otro catálogo): verifícala en el catálogo de esta moto
  - aviso: textoArmado: «fig./lámina 4» está igual en la hermana (nmax-fig3, otro catálogo): verifícala en el catálogo de esta moto
  - aviso: arte: «fig./lámina 4» está igual en la hermana (nmax-fig3, otro catálogo): verifícala en el catálogo de esta moto
- Medición: Bloqueantes: ninguno · Medible APRUEBA · Notas estimadas (criterios medibles): 6: 5 · 8: 5.0 · 9: 5.0 · 10: 5.0 · 11: 4.8 · 12: 4.8  → promedio 4.93

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 Válvula de admisión ×1 · 2 Válvula de escape ×1 · 3 Retén de válvula ×2 · 4 Resorte de válvula ×2 · 5 Seguros de válvula ×4 · 6 Platillo del resorte ×2 · 7 Asiento del resorte ×2 · 8 Balancines ×2 · 9 Tuerca del tornillo de ajuste ×2 · 10 Tornillo de ajuste ×2 · 11 Collares del balancín ×2 · 12 Ejes de los balancines ×2

## Grupos (nombre (id); tornillería aparte)
- **Balancines y ejes** [balancines]: Balancines (8), Tornillo de ajuste (10), Tuerca del tornillo de ajuste (9), Ejes de los balancines (12), Collares del balancín (11)
- **Válvulas y resortes** [valvulas]: Válvula de admisión (1), Válvula de escape (2), Retén de válvula (3), Resorte de válvula (4), Seguros de válvula (5), Platillo del resorte (6), Asiento del resorte (7)

## Desarme
1. Ejes (taller). Con la culata fuera (fig. 1), en el banco: quita la placa del árbol (fig. 4) y saca los ejes (12) con un perno enroscado en su punta, con sus collares (11). Al armar: ejes metidos del todo en la culata.
2. Balancines (taller). Saca los dos balancines (8) y márcalos: el de admisión y el de escape vuelven a su sitio. Después sale el árbol (fig. 4). Al armar: balancines, ejes y collares con aceite de disulfuro de molibdeno; al final, holgura en frío.
3. Válvulas (taller). Antes, prueba de sellado con solvente. Con el compresor 90890-04019 y su accesorio 90890-04108 saca seguros (5), platillo (6), resorte (4), retén (3), asiento del resorte (7) y válvulas. Guarda cada juego con su válvula. Al armar: retén nuevo.

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **1 · Válvula de admisión** · cambia · taller · VALVULA DE ADMISION · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: La válvula de la izquierda, la de admisión: un vástago largo con una cabeza en forma de hongo que tapa el paso de la mezcla.
  - sirve: Abre para que entre la mezcla de aire y gasolina al cilindro y cierra para que la compresión no se escape.
  - porque: Va nueva si la cara está quemada, el borde de la cabeza (margen) baja de 0,50 mm o el vástago está torcido más de 0,01 mm; si el juego con la guía pasa de 0,080 mm, lo que se cambia es la guía. Válvula nueva lleva guía nueva. Cara marcada: se rectifica y se pule contra el asiento; si el asiento está picado o pasa de 1,6 mm de ancho, va culata nueva (manual, p. 4-22 a 4-25).
  - cuando: La holgura de válvulas va a los 5.000 km y luego cada 4.000 km, en frío y en taller.
  - fallas: desgaste: Con los km se gasta la cara que asienta.; maluso: Sin holgura no cierra del todo y se quema.
  - sintomas: Cuesta prender en frío.; Pierde fuerza.; Petardeo por el filtro de aire.
  - arrastra: Válvula que no asienta → se pierde compresión → cuesta prender.
  - conecta: 3, 4, 8 · efectos: 0
- **2 · Válvula de escape** · cambia · taller · VALVULA DE ESCAPE · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: La válvula de la derecha, la de escape: igual a la de admisión pero de otro material, porque aguanta más calor.
  - sirve: Abre para que salgan los gases quemados al escape y cierra en la compresión.
  - porque: Va nueva si la cara está quemada, el borde de la cabeza (margen) baja de 0,50 mm o el vástago está torcido más de 0,01 mm; si el juego con la guía pasa de 0,100 mm, lo que se cambia es la guía. Válvula nueva lleva guía nueva, y tras cambiar la guía se rectifica el asiento (manual, p. 4-22 y 4-23). No se cruza con la de admisión.
  - cuando: La holgura de válvulas va a los 5.000 km y luego cada 4.000 km, en frío y en taller.
  - fallas: desgaste: El calor la va quemando en el borde.; maluso: Sin holgura queda abierta y se quema rápido.
  - sintomas: Pierde compresión: cuesta prender.; Petardeo por el escape.; Pierde fuerza en subidas.
  - arrastra: Holgura cerrada → la válvula no cierra → se quema el borde → baja la compresión.
  - conecta: 3, 4, 8 · efectos: 0
- **3 · Retén de válvula** · cambia · taller · SELLO DE ACEITE VALVULA · 2 piezas · aprox.: sirve, sintomas, fallas, cuando
  - que: Los dos retenes de caucho que van encima de la guía, abrazando el vástago de cada válvula.
  - sirve: (heredado)
  - porque: El manual los pide nuevos cada vez que se saque o se cambie una válvula (p. 4-23), con el vástago untado de aceite de disulfuro de molibdeno (manual, p. 4-27).
  - cuando: Nuevos cada vez que se saquen las válvulas.
  - fallas: desgaste: Con el calor se endurecen y dejan pasar aceite.
  - sintomas: (heredado); Gasta aceite.; Bujía con hollín aceitoso.
  - arrastra: Retén duro → baja aceite → carbón en la válvula y humo azul.
  - conecta: 1, 2 · efectos: 0
- **4 · Resorte de válvula** · cambia · taller · RESORTE VALVULA INTERNA · 2 piezas · aprox.: sirve, sintomas, fallas, cuando
  - que: Los dos resortes de alambre, uno por válvula, entre el asiento de abajo y el platillo de arriba.
  - sirve: Cierran la válvula con fuerza cada vez que la leva deja de empujar.
  - porque: Si el largo libre baja de 32,10 mm o la inclinación pasa de 1,5 mm, va nuevo (manual, p. 4-26). Se monta con las espiras más separadas hacia arriba (manual, p. 4-27).
  - cuando: Mídelos cada vez que se saquen las válvulas.
  - fallas: desgaste: Con los km se acortan y pierden fuerza.; maluso: Pasar de vueltas el motor los castiga.
  - sintomas: Pierde fuerza arriba (la válvula «flota» a altas rpm).; Ruido metálico en la culata.
  - arrastra: Resorte cansado → la válvula no cierra a tiempo → pierde fuerza arriba.
  - conecta: 6, 7, 1, 2 · efectos: 0
- **5 · Seguros de válvula** · reutiliza · taller · SEGURO DE VALVULA · 4 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Los cuatro seguros pequeños, dos por válvula, en forma de media luna, que encajan en la ranura de la punta del vástago.
  - sirve: Trancan el platillo (6) en el vástago para que el resorte quede comprimido.
  - porque: Si no están gastados, se vuelven a poner; al armar, golpea suave la punta del vástago con un mazo de goma para asentarlos (práctica de taller).
  - cuando: Revísalos cada vez que se saquen las válvulas.
  - fallas: maluso: Mal asentados al armar, saltan con el motor andando.
  - sintomas: Si uno se sale, la válvula cae al cilindro: golpe fuerte y el motor se para.
  - arrastra: Seguro mal puesto → la válvula cae → el pistón la golpea → motor dañado.
  - conecta: 6, 1, 2 · efectos: 0
- **6 · Platillo del resorte** · reutiliza · taller · RETEN RESORTE DE VALVULA · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Los dos platillos de arriba, uno por válvula, con un agujero cónico en el centro.
  - sirve: Sostienen la punta del resorte (4) y lo trancan en el vástago con los seguros (5).
  - porque: Si no está rajado ni marcado, se vuelve a poner.
  - cuando: Revísalos cada vez que se saquen las válvulas.
  - fallas: desgaste: Con los km se marca donde asientan los seguros.
  - sintomas: Ruido metálico si está rajado.
  - arrastra: Platillo rajado → saltan los seguros → la válvula cae.
  - conecta: 4, 5 · efectos: 0
- **7 · Asiento del resorte** · reutiliza · taller · ASIENTO RESORTE DE VALVULA2 · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Las dos arandelas de acero de abajo, una por válvula, apoyadas en la culata alrededor de la guía.
  - sirve: Sirven de base al resorte (4) para que no se coma el aluminio de la culata.
  - porque: Si está plana y sin marcas, se vuelve a poner.
  - cuando: Revísalos cada vez que se saquen las válvulas.
  - fallas: desgaste: Con los km se marcan donde apoya el resorte.
  - sintomas: Marcas en la culata alrededor de la guía.
  - arrastra: Asiento gastado → el resorte apoya torcido → la válvula no cierra parejo.
  - conecta: 4 · efectos: 0
- **8 · Balancines** · cambia · taller · BRAZO DE BALANCIN DE VALVULA · 2 piezas · aprox.: sirve, sintomas, fallas, cuando
  - que: Los dos brazos de acero que van encima de las válvulas, uno de admisión y otro de escape: la misma pieza, pero no se cruzan al armar. En el extremo que toca la leva llevan un rodillo.
  - sirve: La leva levanta el rodillo del balancín, el balancín gira en su eje (12) y con el tornillo de ajuste (10) empuja la válvula hacia abajo.
  - porque: Si la holgura con el eje pasa de 0,080 mm o el rodillo que toca la leva está picado o con juego, va nuevo, y revisa la leva que lo gastó (manual, p. 4-18).
  - cuando: La holgura de válvulas va a los 5.000 km y luego cada 4.000 km, en frío y en taller.
  - fallas: desgaste: Con aceite viejo se gasta el agujero del eje y el rodillo que toca la leva.
  - sintomas: Tic-tic en la culata que no se quita al ajustar la holgura.; Holgura que se descuadra rápido.
  - arrastra: Balancín gastado → la holgura cambia → tic-tic y la válvula abre poco.
  - conecta: 12, 10, 11 · efectos: 0
- **9 · Tuerca del tornillo de ajuste** · reutiliza · taller · TUERCA · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La tuerca pequeña que va enroscada en el tornillo de ajuste (10), encima del balancín.
  - sirve: Fija el tornillo de ajuste cuando la holgura ya quedó bien.
  - porque: Si la rosca está sana, se vuelve a poner, al torque del manual de servicio.
  - cuando: La holgura de válvulas va a los 5.000 km y luego cada 4.000 km, en frío y en taller.
  - fallas: maluso: Floja, el tornillo se gira y la holgura se pierde.
  - sintomas: Tic-tic que aparece poco después de ajustar.
  - arrastra: Tuerca floja → el tornillo se gira → la holgura cambia.
  - conecta: 10, 8 · efectos: 0
- **10 · Tornillo de ajuste** · reutiliza · taller · TORNILLO DE AJUSTE DE VALVULA · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El tornillo con punta redonda que atraviesa el extremo del balancín (8) y toca la punta del vástago.
  - sirve: Con él se ajusta la holgura de válvulas: el pequeño espacio entre su punta y la válvula, en frío.
  - porque: Con la punta sana se reutiliza; aplanada o picada, va nuevo. La holgura se ajusta en frío con galga, al valor del manual de servicio.
  - cuando: La holgura de válvulas va a los 5.000 km y luego cada 4.000 km, en frío y en taller.
  - fallas: desgaste: La punta se aplana con los km.; maluso: Ajustado en caliente, la holgura queda mal.
  - sintomas: Tic-tic en la culata (holgura grande).; Cuesta prender y la válvula se quema (holgura cerrada).
  - arrastra: Sin holgura → la válvula no cierra → se quema.
  - conecta: 8, 9, 1, 2 · efectos: 0
- **11 · Collares del balancín** · reutiliza · taller · COLLAR 1 · 2 piezas · aprox.: sirve, sintomas, fallas, cuando
  - que: Los dos casquillos cortos que van en los ejes (12), junto a los balancines.
  - sirve: Centran el balancín en su eje para que no se corra de lado.
  - porque: Si no están gastados se vuelven a poner, con aceite de disulfuro de molibdeno (manual, p. 4-19).
  - cuando: Revísalos cada vez que se saquen los balancines.
  - fallas: desgaste: Con aceite viejo se gastan.
  - sintomas: Tic-tic en la culata.; Desgaste de lado en el balancín.
  - arrastra: Collar gastado → el balancín se corre → empuja torcida la válvula.
  - conecta: 12, 8 · efectos: 0
- **12 · Ejes de los balancines** · cambia · taller · ARBOL DE BALANCIN · 2 piezas · aprox.: sirve, sintomas, fallas, cuando
  - que: Los dos ejes de acero metidos en la culata, uno por balancín.
  - sirve: Son el pivote en el que gira cada balancín (8).
  - porque: Si miden menos de 9,936 mm o están rayados, van nuevos (manual, p. 4-18). Se sacan con un perno enroscado en su punta (práctica de taller).
  - cuando: Mídelos cada vez que se saquen los balancines.
  - fallas: desgaste: Con aceite viejo o poco aceite se gastan.
  - sintomas: Tic-tic en la culata.; Holgura que se descuadra rápido.
  - arrastra: Eje gastado → el balancín baila → tic-tic y holgura que cambia.
  - conecta: 8, 11 · efectos: 0

## Cómo funciona
1. (heredado)
2. 2 · Abre. El árbol de levas gira a la mitad del cigüeñal. La leva levanta el extremo del balancín (8), que gira en su eje (12) y empuja la válvula: entra la mezcla y el resorte se comprime.
3. 3 · Máximo. En la punta de la leva la válvula está del todo abierta. Luego la leva baja y el resorte (4) cierra la válvula; los seguros (5) y el platillo (6) lo sostienen.
4. 4 · Sin holgura. Si la holgura se cierra, el tornillo sigue apoyado y la válvula no asienta del todo: se escapa la compresión, cuesta prender y la de escape se quema.
5. 5 · Demasiada holgura. Con mucho espacio el tornillo golpea la válvula: suena tic-tic y abre menos. Se revisa en frío con una galga (lámina calibrada) a los 5.000 km y luego cada 4.000, en el taller.

## Si falla
- **Holgura sin revisar**: Tornillo de ajuste: La holgura se cierra con los km. → Balancines: El balancín queda apoyado sobre la válvula. → Válvula de escape: La de escape no asienta, se quema y cuesta prender.
- **Aceite viejo**: Ejes de los balancines: Los ejes de los balancines se gastan. → Balancines: El balancín baila en su eje. → Tornillo de ajuste: La holgura cambia y suena tic-tic.
- **Retén de válvula duro**: Retén de válvula: El retén deja bajar aceite por el vástago. → Válvula de admisión: El aceite se quema: humo azul y carbón en la cabeza de la válvula. → Válvula de escape: El aceite quemado también deja carbón en la de escape: no asienta y pierde compresión.

## Cuándo
- Holgura de válvulas: A los 5.000 km y luego cada 4.000 km, en frío y en taller. · Manual del propietario Yamaha Crypton FI (T115FL-5, códigos BF2), copia entregada por el usuario, cuadro de mantenimiento (cap. 7; columnas 1.000 km o 1 mes, 3.000 o 4, 5.000 o 7, 7.000 o 10, 9.000 o 13; después se repite el ciclo cada 2.000 km), fila 3 'Válvulas: comprobar y ajustar la holgura' (a los 5.000 y 9.000 km); consultado el 14-nov-2026 Seguro
- Retenes de válvula: Nuevos cada vez que saques las válvulas. · manual de taller Crypton FI 115, «Válvulas y muelles de válvulas» (p. 4-20 a 4-27): retén con aceite de disulfuro de molibdeno al armar (p. 4-27); el manual los pide nuevos siempre que se saque o se cambie una válvula (p. 4-23) Seguro

## Fuentes y certezas
- Seguro: Números, nombres, cantidades y códigos: catálogo de partes Yamaha Crypton FI 115 (BF24), fig. 3.
- Seguro: Holgura balancín-eje, medida del eje, lubricación de balancines, ejes y collares: manual de taller Crypton FI 115, «Árbol de levas» (balancines y ejes, p. 4-18 y 4-19).
- Seguro: Prueba de sellado, compresor y accesorio, orden de desarme, juego vástago-guía, ancho del asiento, resorte (largo libre, inclinación, paso mayor arriba), retén y vástago con aceite de disulfuro de molibdeno: manual de taller Crypton FI 115, «Válvulas y muelles de válvulas» (p. 4-20 a 4-27).
- Seguro: Holgura de válvulas a los 5.000 km y cada 4.000: manual del propietario Crypton FI (T115FL-5), cuadro, fila 3.
- Aprox.: Dibujo: culata vista de lado y en corte, adaptado de otra lámina del piloto, con una válvula por lado y sin VVA. Proporciones aproximadas.
- Aprox.: Función de los collares 11: deducida del plano y de la p. 4-19 (casquillos de los balancines).
- Aprox.: «Cómo funciona»: esquema de una válvula; levante en mm solo para mostrar la idea.
- Aprox.: Fallas, síntomas y «¿se repara o se cambia?»: práctica de taller.

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `manual-propietario-crypton-fi.pdf` (manual de propietario, sin torques de chasis ni motor; 97 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 52 (impresa 7-15, 2 piezas), 64 (impresa 7-27, 2 piezas), 65 (impresa 7-28, 2 piezas), 78 (impresa 9-1, 3 piezas), 82 (impresa 8-3, 2 piezas), 92 (impresa 13-8, 3 piezas)
- `manual-taller-crypton-fi-115.pdf` (manual de servicio; 199 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 2 (impresa 4-19, 4 piezas), 3 (impresa 4-20, 4 piezas), 4 (impresa 4-21, 5 piezas), 10 (impresa 4-27, 4 piezas), 123 (impresa 6-44, 3 piezas), 191 (impresa -, 4 piezas)
- `manual-usuario-crypton-fi.pdf` (manual de propietario, sin torques de chasis ni motor; 101 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 25 (impresa 3-5, 3 piezas), 41 (impresa 6-3, 2 piezas), 52 (impresa 6-14, 2 piezas), 69 (impresa 6-31, 2 piezas), 70 (impresa 6-32, 2 piezas), 85 (impresa 10-2, 3 piezas)
  claves buscadas: asiento, balancines, collares, platillo, resorte, retén, seguros, tornillo, tuerca, válvula, válvulas · para más: `buscar_manual.py crypton-bf24 "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Valor de la holgura de válvulas y torque de la tuerca del tornillo de ajuste: el manual de taller disponible no trae el capítulo 3 ni la culata (van «manual de servicio»).
- Sin 3D: la válvula y el balancín se entienden bien en el dibujo.
