<!-- json 968aa6138413 -->
# Revisión rápida · sport100-clutch

Clutch · TVS Sport 100 · catálogo tvs-sport100 fig. 6 · página `motor/sport100-clutch.html` · hermana `cb125f-clutch` (lo heredado sin cambio ya se revisó allá y va resumido)

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 1 avisos.
  - aviso: armado transparente: 10A·10A y 4·4 muy juntos (7.9 px de radio); solo se ven al tocar la pieza
- Medición: Bloqueantes: ninguno · Medible APRUEBA · Notas estimadas (criterios medibles): 6: 5 · 8: 5.0 · 9: 5.0 · 10: 5.0 · 11: 4.8 · 12: 4.8  → promedio 4.93

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 Empujador del clutch ×1 · 2A Tornillos de los resortes ×4 · 3 Balinera del presionador ×1 · 4 Presionador del clutch ×1 · 5 Tuerca del portadiscos ×1 · 6 Arandela de la tuerca ×1 · 7A Resortes del clutch ×4 · 8A Portadiscos del clutch ×1 · 10 Discos separadores ×4 · 10A Discos de fricción ×4 · 12A Placa de presión ×1 · 13A Buje de la campana ×1 · 14A Campana del clutch ×1 · 15 Arandela de seguridad ×1 · 16 Arandela del eje ×1

## Grupos (nombre (id); tornillería aparte)
- **Empujador y balinera** [mando]: Empujador del clutch (1), Balinera del presionador (3)
- **Resortes y presionador** [resortes]: Presionador del clutch (4), Resortes del clutch (7A) · Tornillos de los resortes (2A)
- **Portadiscos, discos y placa de presión** [discos]: Portadiscos del clutch (8A), Discos de fricción (10A), Discos separadores (10), Placa de presión (12A) · Tuerca y arandela del portadiscos (5, 6)
- **Campana del clutch** [campana]: Campana del clutch (14A), Buje de la campana (13A) · Arandelas detrás de la campana (15, 16)

## Desarme
1. Cable, tapa y empujador. Afloja el cable y suéltalo del brazo del clutch. Con el motor frío, drena el aceite y quita la tapa derecha (fig. 5). Saca el empujador (1). Al armar: empaque nuevo, 900 ml de 20W-50 y revisa el nivel.
2. Resortes y presionador. Afloja los tornillos (2A) en cruz, media vuelta cada uno, hasta soltar los resortes (7A). Saca el presionador (4) con su balinera (3). Al armar: en cruz y parejo (torque: manual de servicio).
3. Tuerca del portadiscos. Traba el portadiscos (8A) con una herramienta de sujeción y afloja la tuerca (5); saca la arandela (6). Al armar: arandela en su lugar y tuerca al torque del manual de servicio.
4. Portadiscos y discos. Saca el portadiscos (8A), los discos de fricción (10A), los separadores (10) y la placa de presión (12A). Van alternados, uno y uno; anota el orden al sacarlos. Al armar: discos remojados en aceite del motor.
5. Campana. Saca la campana (14A) con su buje (13A) y, detrás, las arandelas de seguridad (15) y del eje (16). Revisa las ventanas y los dientes: si las ventanas tienen escalones, los discos se traban.

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **1 · Empujador del clutch** · reutiliza · taller · Empujador Clutch Completo · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La pieza corta de acero (el catálogo la vende completa) que va entre el brazo del clutch, en la tapa, y la balinera (3).
  - sirve: Pasa el movimiento del cable al presionador (4).
  - porque: Si está recto y con la punta sana, se vuelve a poner.
  - cuando: Revísalo cada vez que quites la tapa derecha.
  - fallas: (heredado)
  - sintomas: (heredado)
  - arrastra: Empujador gastado → falta recorrido y el clutch arrastra.
  - conecta: 4, 3 · efectos: 0
- **3 · Balinera del presionador** · cambia · taller · Balinera 12X28X8 · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La balinera de 12 × 28 × 8 mm que va en el centro del presionador (4).
  - sirve: Deja que el presionador gire con el clutch mientras el empujador (1) lo empuja sin girar.
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado); Palanca áspera.
  - arrastra: Balinera trabada → el empujador (1) se gasta en la punta.
  - conecta: 4, 1 · efectos: 0
- **4 · Presionador del clutch** · reutiliza · taller · Presionador Clutch · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La placa de afuera con orejas: lleva la balinera (3) en el centro y los tornillos (2A) en las orejas.
  - sirve: Recibe el empuje del empujador (1) y aleja la placa de presión (12A) para soltar los discos.
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado)
  - arrastra: (heredado)
  - conecta: 3, 2A, 7A, 1 · efectos: 0
- **5 · Tuerca del portadiscos** · reutiliza · taller · Tuerca Clutch · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La tuerca que sujeta el portadiscos (8A) en el eje de la caja.
  - sirve: Impide que el portadiscos se salga del eje.
  - porque: (heredado)
  - cuando: Revísala cada vez que saques el portadiscos.
  - fallas: (heredado)
  - sintomas: (heredado)
  - arrastra: Tuerca floja → el portadiscos (8A) golpea y daña las estrías del eje.
  - conecta: 8A, 6 · efectos: 0
- **6 · Arandela de la tuerca** · reutiliza · taller · Arandela Clutch · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La arandela que va debajo de la tuerca (5).
  - sirve: Reparte el apriete de la tuerca sobre el portadiscos (8A).
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: Tuerca que se afloja.
  - arrastra: (heredado)
  - conecta: 5, 8A · efectos: 0
- **10 · Discos separadores** · reutiliza · taller · Set Disco Separador Clutch X3 · 4 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Los discos lisos de acero con estrías por dentro, entre los de fricción. El catálogo pide 4, aunque el nombre del juego dice «x3».
  - sirve: Hacen de cara de apoyo para los discos de fricción y giran con el portadiscos (8A).
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado)
  - arrastra: (heredado)
  - conecta: 8A, 10A · efectos: 0
- **15 · Arandela de seguridad** · cambia · taller · Arandela Seguridad · 1 pieza · aprox.: que, sirve
  - que: La arandela que va junto a la arandela del eje (16), detrás de la campana (14A) (posición del plano).
  - sirve: Fija la posición de la campana en el eje para que no se corra.
  - porque: Si está deformada o marcada, va nueva; es barata.
  - cuando: (heredado)
  - fallas: desgaste: Se gasta o se deforma y deja juego.
  - sintomas: Ruido metálico en el clutch y campana con juego.
  - arrastra: Arandela deformada → la campana (14A) se corre y roza.
  - conecta: 14A, 16 · efectos: 0
- **16 · Arandela del eje** · reutiliza · taller · Arandela Piñón · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La arandela plana que va en el eje de la caja, detrás de la campana (14A) (el catálogo la llama «arandela piñón»; posición del plano).
  - sirve: Hace de apoyo para que la campana no roce contra lo que tiene detrás.
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: desgaste: Se gasta y deja juego.
  - sintomas: (heredado)
  - arrastra: Arandela gastada → la campana (14A) queda con juego y roza.
  - conecta: 14A, 13A · efectos: 0
- **2A · Tornillos de los resortes** · reutiliza · taller · Tornillo M6X25 · 4 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Los tornillos M6 × 25 que sujetan el presionador (4) y comprimen los resortes (7A).
  - sirve: Aprietan el presionador contra las torres de la placa de presión (12A).
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado)
  - arrastra: Tornillo flojo → el presionador (4) se tuerce.
  - conecta: 4, 7A, 12A · efectos: 0
- **7A · Resortes del clutch** · cambia · taller · Resorte Clutch · 4 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Los resortes que van entre el presionador (4) y el portadiscos (8A); por dentro de cada uno pasa una torre de la placa de presión (12A).
  - sirve: (heredado)
  - porque: Si están más cortos que el límite del manual de servicio, van nuevos todos.
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: Patina con discos buenos.; Palanca muy blanda.
  - arrastra: (heredado)
  - conecta: 12A, 4, 2A, 8A · efectos: 0
- **8A · Portadiscos del clutch** · reutiliza · taller · Portadiscos Clutch · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado)
  - arrastra: (heredado)
  - conecta: 10, 12A, 5, 6, 7A · efectos: 0
- **10A · Discos de fricción** · cambia · taller · Set Discos Clutch X4 · 4 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Los discos con forro y orejas por fuera. El catálogo los vende en juego («set discos x4»); van alternados con los separadores (10).
  - sirve: Al apretarse contra los separadores (10) pasan la fuerza de la campana (14A) al portadiscos (8A).
  - porque: Gastados, o brillantes y duros (vitrificados), va nuevo el juego completo.
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 14A, 10 · efectos: 0
- **12A · Placa de presión** · reutiliza · taller · Presionador Discos Clutch · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La placa de adentro con torres: ahí roscan los tornillos (2A) que comprimen los resortes (7A).
  - sirve: Aprieta el paquete de discos contra el portadiscos (8A) con la fuerza de los resortes.
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado); Agarra disparejo.
  - arrastra: (heredado)
  - conecta: 8A, 7A, 2A, 10A · efectos: 0
- **13A · Buje de la campana** · cambia · taller · Buje Completo Manzana · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 14A, 16 · efectos: 0
- **14A · Campana del clutch** · reutiliza · taller · Manzana Clutch · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La canasta con la corona dentada atrás (el catálogo la llama «manzana clutch»): la mueve el piñón del cigüeñal y en sus ventanas entran las orejas de los discos de fricción (10A).
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 13A, 10A, 16, 15 · efectos: 0
- fichas con los textos principales heredados: 8A, 13A

## Cómo funciona
1. (heredado)
2. 2 · Aprietas la palanca. El cable gira el brazo del clutch en la tapa, el empujador empuja el presionador y la placa de presión se aleja: los discos se separan y el eje de la caja se queda quieto.
3. (heredado)
4. (heredado)
5. (heredado)

## Si falla
- **Cable sin juego libre**: Empujador del clutch: El cable queda tenso y el empujador sigue empujando el presionador. → Placa de presión: La placa de presión no aprieta del todo los discos. → Discos de fricción: Los discos patinan en subida y se queman. → Discos separadores: Los separadores se recalientan, se azulan y se tuercen.
- **Aceite viejo o equivocado**: Discos de fricción: Con aceite para carro (sin JASO MA) o muy viejo, los discos resbalan y se vitrifican. → Resortes del clutch: El calor de patinar cansa los resortes. → Placa de presión: La placa de presión se azula y aprieta disparejo: patina aunque cambies los discos.

## Cuándo
- Cambiar el aceite del motor (baña el clutch): Cada 5.000 km (el primero, a los 1.000 km). Aceite para moto 20W-50, 900 ml (JASO MA2, API SL). · Manual de usuario TVS Sport 100 ELS, Auteco (V3, 15-ago-2025), https://media.autecomobility.com/recursos/pdf/manuales/tvs/despues_agosto/Manual%20de%20Usuario%20TVS%20Sport%20100%20ELS.pdf, cronograma de mantenimiento periódico (p. 35); consultado el 29-nov-2026 Seguro
- Revisar el juego libre de la palanca: 10 - 15 mm en la punta de la palanca, con el motor frío; afloja la contratuerca, gira la tuerca de ajuste y vuelve a apretar la contratuerca. · Manual de usuario TVS Sport 100 ELS (Auteco, V3), p. 43. Seguro
- Revisar los discos del clutch: Cada 5.000 km (desde la segunda revisión); el cronograma los cambia si hace falta a los 20.000 km. · Manual de usuario TVS Sport 100 ELS (Auteco, V3), cronograma (p. 35). Seguro

## Fuentes y certezas
- Seguro: Números, nombres, códigos y cantidades de las 15 piezas: catálogo de partes TVS Sport 100 ELS/KLS (Auteco, nov. 2026), fig. 6 «Clutch» (p. 21), versión AHO.
- Seguro: Medida de la balinera (12 × 28 × 8 mm) y del tornillo (M6 × 25): descripción del catálogo, fig. 6.
- Seguro: Aceite SAE 20W-50 (JASO MA2, API SL), 900 ml al cambiarlo, cada 5.000 km; discos del clutch: revisar cada 5.000 km desde la segunda revisión y cambiar si hace falta a los 20.000 km; juego libre de la palanca 10 - 15 mm: Manual de usuario TVS Sport 100 ELS (Auteco, V3), pp. 35, 38, 42 y 43.
- Aprox.: Proporciones, vista y orden del dibujo: deducidos del plano del catálogo, en vista caballera con el eje de la caja hacia ti; el arte parte de otro clutch TallerYa del mismo tipo.
- Aprox.: Orden interno (placa de presión adentro, portadiscos y presionador afuera, buje dentro de la campana y arandelas detrás de ella): deducido del plano y de la práctica de taller.
- Aprox.: Torques, largo libre de los resortes y espesor de los discos: no están en el manual de usuario; van como «manual de servicio».

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `tvs-sport-100-els-colombia-manual-propietario.pdf` (manual de propietario, sin torques de chasis ni motor; 93 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 10 (impresa -, 2 piezas), 45 (impresa 15-20, 1 piezas), 46 (impresa 15-20, 1 piezas), 66 (impresa -, 1 piezas), 67 (impresa -, 1 piezas), 75 (impresa -, 1 piezas)
  claves buscadas: arandela, balinera, campana, clutch, discos, empujador, placa, portadiscos, presionador, resortes, sport, tornillos, tuerca · para más: `buscar_manual.py tvs-sport100 "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Juegos de discos: en la versión AHO la tabla pide 4 y 4 (la anterior, 3 y 3), aunque los nombres digan «x3» y «x4»; si el paquete empieza por uno de fricción o por un separador: manual de servicio.
- Función exacta de la arandela de seguridad (15) y posición de las arandelas 15 y 16: del plano; confirmar con el manual de servicio.
- Torques de los tornillos de los resortes y de la tuerca del portadiscos, largo libre de los resortes y espesor mínimo de los discos: manual de servicio.
- La tapa derecha del motor (fig. 5) y el brazo del clutch quedan para otra lámina.
