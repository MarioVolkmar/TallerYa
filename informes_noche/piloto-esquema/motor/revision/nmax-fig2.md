<!-- json 9740039a0396 -->
# Revisión rápida · nmax-fig2

Cigüeñal y pistón · Yamaha NMAX 155 · catálogo nmax-bbe4 fig. 2 · página `motor/nmax-fig2.html` · hermana `crypton-ciguenal` (lo heredado sin cambio ya se revisó allá y va resumido)

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 2 avisos.
  - aviso: pasos[0]: «fig./lámina 1» está igual en la hermana (crypton-ciguenal, otro catálogo): verifícala en el catálogo de esta moto
  - aviso: ficha 6.que: «fig./lámina 1» está igual en la hermana (crypton-ciguenal, otro catálogo): verifícala en el catálogo de esta moto
- Medición: Bloqueantes: ninguno · Medible APRUEBA · Notas estimadas (criterios medibles): 6: 5 · 8: 5.0 · 9: 5.0 · 10: 5.0 · 11: 4.8 · 12: 4.8  → promedio 4.93

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 Cigüeñal ×1 · 2 Muñón del cigüeñal ×1 · 3 Rodamiento de la biela ×1 · 4 Biela ×1 · 5 Chaveta del alternador ×1 · 6 Pistón ×1 · 7 Pasador del pistón ×1 · 8 Seguros del pasador ×2 · 9 Juego de anillos ×1

## Grupos (nombre (id); tornillería aparte)
- **Pistón, pasador y anillos** [piston]: Pistón (6), Pasador del pistón (7), Juego de anillos (9) · Seguros del pasador (8)
- **Cigüeñal y biela** [ciguenal]: Cigüeñal (1), Biela (4), Muñón del cigüeñal (2), Rodamiento de la biela (3) · Chaveta del alternador (5)

## Desarme
1. Pasador (taller). Con la culata y el cilindro fuera (fig. 1), tapa la boca del cárter con un trapo limpio. Saca un seguro (8) y empuja el pasador (7) con el dedo; si se pega, usa el extractor. Sin martillo.
2. Pistón y anillos. Saca el pistón (6) y abre los anillos (9) con los dedos, sin rayarlo. Al armar: marcas de los anillos hacia arriba, marca del pistón según el manual de servicio, todo con aceite y seguros nuevos.
3. Cigüeñal (taller). Sin la polea de la CVT (fig. 12), el rotor del alternador (fig. 30), la chaveta (5) ni la cadena de distribución (fig. 4), y con el cárter abierto (fig. 10), saca el cigüeñal (1), sin golpes. Al armar: con aceite e instalador.
4. Por dentro. La biela (4) gira en el rodamiento de agujas (3) sobre el muñón (2), metido a presión entre las dos mitades del cigüeñal (1). Con juego fuera del límite (manual de servicio): biela, rodamiento y muñón a prensa, o el conjunto.

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **1 · Cigüeñal** · cambia · taller · CRANKSHAFT ASSY · 1 pieza · aprox.: sirve, sintomas, fallas, porque
  - que: El eje de acero con dos contrapesas que convierte el sube y baja del pistón (6) en giro; viene armado con la biela (4), el muñón (2) y su rodamiento (3).
  - sirve: Recibe el empuje de la biela y lo pasa a la CVT por un lado y al alternador por el otro.
  - porque: Descentrado o con la biela floja se cambia completo o se repara con prensa en un taller de motores (biela, rodamiento y muñón juntos). Juegos y cabeceo: manual de servicio.
  - cuando: Lo cuida el aceite: a los 1.000 km y luego cada 6.000 km (el aviso OIL del tablero), SAE 10W-40, 0,90 L.
  - fallas: desgaste: Con aceite vencido o poco aceite se gastan el rodamiento de la biela y los apoyos.; maluso: Un golpe o una caída sobre el lado del alternador lo descentra.
  - sintomas: (heredado); Vibración nueva que antes no tenía.; Ruido metálico al acelerar en vacío.
  - arrastra: Cigüeñal descentrado → vibra y golpea → se dañan los apoyos del cárter y el sello del lado de la CVT.
  - conecta: 4, 2, 3, 5 · efectos: 0
- **2 · Muñón del cigüeñal** · cambia · taller · PIN, CRANK 1 · 1 pieza · aprox.: sirve, sintomas, fallas, porque
  - que: El pasador grueso que une las dos mitades del cigüeñal (1), metido a presión; sobre él gira la biela (4) con su rodamiento (3).
  - sirve: Hace de eje para la cabeza de la biela.
  - porque: Marcado va nuevo, junto con la biela y el rodamiento: se cambia con prensa y se vuelve a centrar el cigüeñal, o se cambia el cigüeñal completo.
  - cuando: Lo cuida el aceite: a los 1.000 km y luego cada 6.000 km (el aviso OIL del tablero), SAE 10W-40, 0,90 L.
  - fallas: desgaste: Con aceite vencido se marca donde trabaja el rodamiento.
  - sintomas: (heredado)
  - arrastra: Muñón marcado → la biela toma juego → golpea.
  - conecta: 1, 3, 4 · efectos: 0
- **3 · Rodamiento de la biela** · cambia · taller · BEARING · 1 pieza · aprox.: sirve, sintomas, fallas, porque
  - que: El rodamiento de agujas entre el ojo grande de la biela (4) y el muñón (2).
  - sirve: Deja girar la biela sobre el muñón con poco roce.
  - porque: Con juego va nuevo, siempre con la biela y el muñón: se gastan juntos.
  - cuando: Lo cuida el aceite: a los 1.000 km y luego cada 6.000 km (el aviso OIL del tablero), SAE 10W-40, 0,90 L.
  - fallas: desgaste: Con aceite sucio las agujas se gastan y la biela toma juego.
  - sintomas: Golpeteo grave desde abajo que sube con las rpm.; Limaduras brillantes en el aceite.
  - arrastra: Agujas gastadas → la biela golpea → se puede romper y dañar el cárter.
  - conecta: 4, 2, 1 · efectos: 0
- **4 · Biela** · cambia · taller · ROD, CONNECTING · 1 pieza · aprox.: sirve, sintomas, fallas, porque
  - que: La barra de acero que va del muñón (2) del cigüeñal al pasador (7) del pistón: ojo grande abajo, ojo chico arriba.
  - sirve: Convierte el sube y baja del pistón (6) en el giro del cigüeñal (1).
  - porque: Con juego o doblada va nueva con su rodamiento y su muñón, a prensa, o el cigüeñal completo. Juego de la biela: manual de servicio.
  - cuando: Lo cuida el aceite: a los 1.000 km y luego cada 6.000 km (el aviso OIL del tablero), SAE 10W-40, 0,90 L.
  - fallas: desgaste: El ojo grande toma juego con aceite vencido.; maluso: Pasarse de vueltas o quedarse sin aceite la dobla o la parte.
  - sintomas: (heredado); Ruido seco al soltar el acelerador.
  - arrastra: Biela con juego → golpea → si se parte, rompe el cilindro y el cárter.
  - conecta: 2, 3, 7, 1 · efectos: 0
- **5 · Chaveta del alternador** · cambia · taller · KEY, WOODRUFF · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La cuña de media luna que va en la ranura del eje del cigüeñal (1), del lado del alternador.
  - sirve: Pone el rotor del alternador (fig. 30) en su posición exacta sobre el cigüeñal.
  - porque: Cortada o marcada va nueva: es barata. Al armar: bien sentada en su ranura antes de meter el rotor.
  - cuando: Cuando saques el rotor del alternador.
  - fallas: maluso: Si la tuerca del rotor queda floja, la chaveta se corta y el rotor se corre.
  - sintomas: Pierde fuerza o petardea: la chispa salta a destiempo.; Motor que prende mal o con explosiones raras.
  - arrastra: Chaveta cortada → el rotor se corre → la chispa salta a destiempo.
  - conecta: 1 · efectos: 0
- **6 · Pistón** · cambia · taller · PISTON (STD) · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El pistón de aluminio que sube y baja dentro del cilindro (fig. 1), con tres ranuras para los anillos (9) y una marca en la cabeza que indica hacia dónde va.
  - sirve: (heredado)
  - porque: Gastado o rayado va nuevo con anillos nuevos. El catálogo solo trae medida normal: si el cilindro está rayado o fuera de medida, no se rectifica; va cilindro nuevo (manual de servicio).
  - cuando: Revísalo cuando bajes el cilindro.
  - fallas: (heredado); maluso: Si el motor se recalienta (refrigerante bajo), se pega o se raya.
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 9, 7, 8, 4 · efectos: 0
- **7 · Pasador del pistón** · cambia · taller · PIN, PISTON · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El tubo de acero que atraviesa el pistón (6) y el ojo chico de la biela (4).
  - sirve: Une el pistón a la biela y le deja bascular.
  - porque: Marcado o con juego va nuevo; se saca con el dedo o con extractor, nunca a martillo.
  - cuando: Revísalo cuando saques el pistón.
  - fallas: desgaste: Con aceite vencido se marca y toma juego.
  - sintomas: Golpeteo agudo arriba del motor.
  - arrastra: Pasador con juego → golpetea → gasta la biela y el pistón.
  - conecta: 6, 4, 8 · efectos: 0
- **8 · Seguros del pasador** · cambia · taller · CIRCLIP · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Los dos anillos de acero que traban el pasador (7) en sus ranuras del pistón (6).
  - sirve: Evitan que el pasador se corra y raye el cilindro.
  - porque: Siempre nuevos: un seguro suelto raya el cilindro. Al armar: bien metidos en su ranura y con la abertura lejos de la muesca.
  - cuando: Nuevos cada vez que saques el pasador.
  - fallas: maluso: Reutilizados pierden tensión y se salen.
  - sintomas: Rayas verticales en el cilindro.
  - arrastra: Seguro reutilizado → se sale → el pasador raya el cilindro.
  - conecta: 7, 6 · efectos: 0
- **9 · Juego de anillos** · cambia · taller · PISTON RING SET (STD) · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Los anillos del pistón (6): dos de compresión arriba y uno de aceite abajo; vienen en juego.
  - sirve: Sellan la compresión y raspan el aceite de la pared del cilindro.
  - porque: Gastados van nuevos en juego. Al armar: marcas hacia arriba, aberturas repartidas y todo con aceite. Abertura y holgura: manual de servicio.
  - cuando: Cámbialos si sale humo azul o baja la compresión.
  - fallas: desgaste: Se gastan y pierden tensión con los km.; maluso: Si el motor se recalienta, se pegan en su ranura.
  - sintomas: (heredado); Pierde fuerza y le cuesta prender.; Gases que salen por la manguera del respiradero.
  - arrastra: Anillos gastados → pasa compresión al cárter y aceite a la cámara → humo azul y poca fuerza.
  - conecta: 6, 7, 1 · efectos: 0

## Cómo funciona
1. 1 · Admisión. El pistón (6) baja desde arriba y chupa el aire con la gasolina que pone el inyector, por la válvula de admisión. El cigüeñal da media vuelta: 180°.
2. (heredado)
3. (heredado)
4. (heredado)
5. 5 · Equilibrio. Las contrapesas del cigüeñal (1) equilibran el peso del pistón y la biela: por eso el motor vibra menos. Lo sostienen sus apoyos en el cárter (fig. 10).
6. 6 · Anillos gastados. En la explosión los gases pasan por los anillos (9) al cárter y el motor pierde fuerza; como ya no raspan la pared, sube aceite a la cámara y sale humo azul. Toca cambiar anillos y revisar el cilindro.

## Si falla
- **Aceite vencido**: Rodamiento de la biela: Las agujas trabajan con aceite sucio y se gastan. → Biela: La biela toma juego y golpea. → Muñón del cigüeñal: El muñón se marca: toca cambiar a prensa biela, rodamiento y muñón, que se gastan juntos, o el cigüeñal completo.
- **Seguro reutilizado**: Seguros del pasador: Pierde tensión y se sale de su ranura. → Pasador del pistón: El pasador se corre hacia un lado. → Pistón: Raya el cilindro: como no hay sobremedidas, va cilindro nuevo con pistón y anillos.

## Cuándo
- Aceite del motor (cuida biela, rodamiento y pistón): A los 1.000 km y luego cada 6.000 km (aviso OIL del tablero). SAE 10W-40, 0,90 L. · Plan de la NMAX en TallerYa = manual del propietario NMAX 155 (B6Y4, 2022: otra versión de la BBE4), cuadro de mantenimiento y especificaciones Seguro

## Fuentes y certezas
- Seguro: Números, nombres, cantidades y códigos; pistón y anillos solo de medida normal: catálogo de partes Yamaha NMAX 155 (BBE4, Colombia), fig. 2 «Crankshaft & piston».
- Seguro: Aceite a los 1.000 km y luego cada 6.000 km, SAE 10W-40, 0,90 L: manual del propietario NMAX 155 (B6Y4, 2022: otra versión de la BBE4), cuadro de mantenimiento y especificaciones.
- Aprox.: Dibujo: vista con el eje del cigüeñal hacia el lector, proporciones aproximadas.
- Aprox.: Orden del desarme, extractor del pasador, separador del cárter y que el cilindro no se rectifica: práctica de taller (no hay manual de servicio de la NMAX en la carpeta).
- Aprox.: «Cómo funciona»: esquema de un motor de cuatro tiempos; ángulos redondos para mostrar la idea.
- Aprox.: Fallas, síntomas y «¿se repara o se cambia?»: práctica de taller.

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `yamaha-nmax-155-2022-B6Y4-manual-propietario.pdf` (manual de propietario, sin torques de chasis ni motor; 112 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 68 (impresa 9-7, 1 piezas), 72 (impresa 9-11, 1 piezas), 80 (impresa 9-19, 1 piezas), 83 (impresa 9-22, 1 piezas), 89 (impresa 9-28, 1 piezas), 109 (impresa 13-1, 1 piezas)
  claves buscadas: biela, chaveta, juego, muñón, pasador, pistón, rodamiento, seguros · para más: `buscar_manual.py nmax-bbe4 "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Juego de la biela, cabeceo del cigüeñal, juego pistón-cilindro y abertura de anillos: no hay manual de servicio de la NMAX.
- Hacia dónde va la marca del pistón y si el cilindro es de pared tratada: confirmar con el manual de servicio.
- Cigüeñal y pistón sin tarea en garaje/intervalos (no tienen cambio por km; «Cuándo» solo trae el aceite).
