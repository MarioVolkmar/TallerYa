<!-- json f2ed3519e662 -->
# Revisión rápida · nmax-fig17

Brazo trasero y amortiguadores · Yamaha NMAX 155 · catálogo nmax-bbe4 fig. 17 · página `motor/nmax-fig17.html`

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 1 avisos.
  - aviso: armado transparente: 16·16b y 17·17c muy juntos (0.5 px de radio); solo se ven al tocar la pieza
- Medición: Bloqueantes: ninguno · Medible APRUEBA · Notas estimadas (criterios medibles): 6: 5 · 8: 4.7 · 9: 5.0 · 10: 5.0 · 11: 4.8 · 12: 4.8  → promedio 4.88

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 Brazo trasero ×1 · 2 Caucho del amortiguador ×1 · 3 Retenes del brazo ×2 · 4 Rodamiento del brazo ×1 · 5 Collar de afuera ×1 · 6 Tapa del brazo ×1 · 7 Tornillos de la tapa ×3 · 8 Soporte de la manguera en la tapa ×1 · 9 Collar de adentro ×1 · 10 Pernos del brazo ×2 · 11 Soporte de la manguera en el brazo ×1 · 12 Tornillo del soporte ×1 · 13 Abrazadera de la manguera ×1 · 14 Amortiguadores ×2 · 15 Pernos de abajo ×2 · 16 Pernos de arriba ×2 · 17 Arandelas ×4 · 18 Tuercas ×2

## Grupos (nombre (id); tornillería aparte)
- **Soportes de la manguera** [soportes]: Soporte de la manguera en el brazo (11), Abrazadera de la manguera (13) · Tornillo del soporte (12)
- **Amortiguadores** [amort]: Amortiguadores (14), Amortiguadores (14b) · Pernos de abajo (15, 15b) · Pernos de arriba (16, 16b) · Arandelas (17a, 17b, 17c, 17d) · Tuercas (18, 18b)
- **Brazo, rodamiento y retenes** [brazo]: Brazo trasero (1), Tapa del brazo (6), Soporte de la manguera en la tapa (8), Collar de adentro (9), Rodamiento del brazo (4), Retenes del brazo (3), Retenes del brazo (3b), Collar de afuera (5), Caucho del amortiguador (2) · Tornillos de la tapa (7, 7b, 7c) · Pernos del brazo (10, 10b)

## Desarme
1. Moto calzada y soportes. Gato central y un bloque firme bajo el motor: al soltar los amortiguadores, motor y rueda bajan. Quita el escape (fig. 9) y suelta la abrazadera (13) y el soporte (11) de la manguera.
2. Amortiguador derecho. Quita el perno de abajo (15) y el de arriba (16) con su tuerca (18) y arandelas (17); sale el amortiguador (14). Al armar: pernos al torque del manual.
3. El otro amortiguador. Solo si los cambias (van en par): perno de abajo, al motor, y perno de arriba con tuerca y arandelas. Al armar: la misma precarga en los dos.
4. Brazo. Quita los tornillos (7) y la tapa (6) y, frenando atrás, afloja la tuerca del eje (fig. 23). Cuelga el cáliper (fig. 24) sin estirar la manguera, quita tuerca y pernos (10) y saca el brazo (1) y el collar (9). Al armar: collar puesto y tuerca nueva, frenando.
5. Rodamiento y caucho. Solo si suena o tiene juego: saca el collar (5) y los dos retenes (3) y saca el rodamiento (4) con extractor. Cambia el caucho (2) si está rajado. Al armar: rodamiento y retenes nuevos, con grasa.

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **1 · Brazo trasero** · cambia · taller · ARM, REAR 1 · 1 pieza · aprox.: sirve, sintomas, fallas, porque
  - que: La pieza de aluminio fundido que va atornillada al motor con dos pernos (10) y llega hasta la punta del eje de la rueda, al otro lado de la caja de la transmisión.
  - sirve: Sostiene la punta del eje con su rodamiento (4), recibe el amortiguador (14) de su lado y lleva la manguera del freno trasero.
  - porque: Rajado o torcido va nuevo: el aluminio fundido no se suelda ni se endereza. Lo que se cambia aparte son el rodamiento, los retenes y los collares.
  - cuando: Revisa sus pernos con las fijaciones del chasis cada 6.000 km o 6 meses.
  - fallas: golpe: Una caída o un hueco fuerte lo raja o lo tuerce.; vibracion: Con los pernos flojos, los asientos del motor se gastan.
  - sintomas: Golpe o zumbido atrás que sube con la velocidad.; La rueda trasera tiene juego de lado.; El brazo muestra una raja después de un golpe.
  - arrastra: Pernos flojos → el brazo trabaja suelto → la rueda se desalinea y el rodamiento se daña.
  - conecta: 10, 4, 14 · efectos: 0
- **2 · Caucho del amortiguador** · cambia · media · DAMPER · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El buje de caucho que va en el ojo del brazo donde se atornilla el amortiguador (14) de ese lado.
  - sirve: Absorbe la vibración entre el amortiguador y el brazo y deja que el ojo gire un poco.
  - porque: Rajado o con juego va nuevo; es barato y se cambia con el amortiguador fuera.
  - cuando: Míralo cada vez que quites el amortiguador.
  - fallas: desgaste: Con los años el caucho se endurece, se raja o se ovaliza.
  - sintomas: Golpeteo atrás en los huecos.; El amortiguador se mueve en su perno.
  - arrastra: Caucho rajado → el amortiguador golpea en su perno → ruido y perno gastado.
  - conecta: 14, 15 · efectos: 0
- **3 · Retenes del brazo** · cambia · taller · OIL SEAL · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Los dos retenes de caucho, uno a cada lado del rodamiento (4) del brazo.
  - sirve: Guardan la grasa del rodamiento y no dejan entrar agua ni barro.
  - porque: Van nuevos cada vez que se sacan, porque al sacarlos se doblan.
  - cuando: Cámbialos junto con el rodamiento.
  - fallas: desgaste: El labio se endurece y se raja con los años.; maluso: El chorro a presión en la tapa le mete agua.
  - sintomas: Grasa café alrededor de la tapa.; El rodamiento del brazo suena pronto.
  - arrastra: Retén rajado → entra agua → rodamiento oxidado.
  - conecta: 4, 5, 9 · efectos: 0
- **4 · Rodamiento del brazo** · cambia · taller · BEARING · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El rodamiento de bolas que va en la punta del brazo trasero (1), entre los dos retenes (3).
  - sirve: Sostiene la punta del eje de la rueda, que gira: así el eje no trabaja solo desde la caja de la transmisión.
  - porque: No se repara: va nuevo con retenes nuevos, empujado por la pista de afuera.
  - cuando: Revisa que gire suave junto con los de las ruedas, cada 6.000 km o 6 meses.
  - fallas: desgaste: Con los km se gastan las bolas y las pistas.; humedad: Agua que pasa los retenes lo oxida.
  - sintomas: Zumbido atrás que sube con la velocidad.; La rueda trasera tiene juego de lado.; Gira áspero con el brazo fuera.
  - arrastra: Rodamiento gastado → juego en la punta del eje → la rueda trasera se mueve de lado.
  - conecta: 3, 5, 1 · efectos: 0
- **5 · Collar de afuera** · repara · media · COLLAR · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El buje de acero que va por fuera del rodamiento (4), debajo de la tapa (6).
  - sirve: Da la superficie lisa donde roza el labio del retén (3) de afuera y centra la punta del eje.
  - porque: Se limpia y se engrasa; rayado o picado va nuevo.
  - cuando: Límpialo cuando cambies el rodamiento.
  - fallas: humedad: Se oxida y raya el labio del retén.
  - sintomas: Retén que se gasta rápido.
  - arrastra: Collar oxidado → raya el retén → entra agua al rodamiento.
  - conecta: 3, 4 · efectos: 0
- **6 · Tapa del brazo** · cambia · media · CAP · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La tapa de aluminio que cierra la punta del brazo trasero (1), sujeta con tres tornillos (7).
  - sirve: Protege el rodamiento (4), la punta del eje y su tuerca del agua y del barro.
  - porque: Rajada va nueva; si solo está floja, basta con apretar sus tornillos.
  - cuando: Revísala cuando laves la moto.
  - fallas: golpe: Un golpe la raja.; vibracion: Con los tornillos flojos se suelta.
  - sintomas: Barro o agua dentro de la punta del brazo.; Tapa floja o que suena.
  - arrastra: Tapa rajada → entra agua → rodamiento oxidado.
  - conecta: 7, 8, 1 · efectos: 0
- **7 · Tornillos de la tapa** · cambia · media · BOLT, FLANGE DEEP RECESS · 3 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Los tres tornillos de la tapa (6); uno también sujeta el soporte de la manguera en la tapa (8).
  - sirve: Mantienen la tapa cerrada y el soporte firme.
  - porque: Barridos van nuevos; se aprietan al torque del manual de servicio.
  - cuando: Revísalos cuando quites la tapa.
  - fallas: vibracion: Se aflojan sin el apriete.; maluso: Se barren con una punta que no es la del tornillo.
  - sintomas: Tapa floja.; La manguera del freno se mueve en la punta del brazo.
  - arrastra: Tornillo flojo → la tapa y el soporte se sueltan → la manguera roza.
  - conecta: 6, 8 · efectos: 0
- **8 · Soporte de la manguera en la tapa** · repara · media · HOLDER, BRAKE HOSE 6 · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La platina que va bajo uno de los tornillos (7) de la tapa (6) y guía la manguera del freno trasero.
  - sirve: Mantiene la manguera lejos de la rueda y del escape.
  - porque: Se endereza con cuidado si está poco doblado; rajado va nuevo. La manguera no se suelta del freno: no hace falta purgar.
  - cuando: Míralo cuando quites el brazo.
  - fallas: golpe: Se dobla al montar o desmontar la rueda.
  - sintomas: La manguera roza la llanta o el escape.; Soporte doblado.
  - arrastra: Soporte doblado → la manguera roza → se gasta y bota líquido de freno.
  - conecta: 7, 6 · efectos: 0
- **9 · Collar de adentro** · repara · media · COLLAR · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El buje de acero que va entre la rueda y el rodamiento (4) del brazo, del lado de adentro.
  - sirve: Separa la rueda del brazo a la medida y da apoyo al retén (3) de adentro.
  - porque: Se limpia y se engrasa; rayado va nuevo. No lo olvides al armar.
  - cuando: Míralo cada vez que quites el brazo.
  - fallas: humedad: Se oxida y raya el retén.; maluso: Se pierde al sacar el brazo si no se mira.
  - sintomas: La rueda queda corrida.; Retén de adentro gastado.
  - arrastra: Collar olvidado → el brazo aprieta mal la rueda → rodamiento y estrías sufren.
  - conecta: 3, 1 · efectos: 0
- **10 · Pernos del brazo** · cambia · taller · BOLT, FLANGE DEEP RECESS · 2 piezas · aprox.: sirve, sintomas, fallas, porque
  - que: Los dos pernos con brida que fijan el brazo trasero (1) al motor.
  - sirve: Unen el brazo y el motor en un solo bloque.
  - porque: Se aprietan al torque del manual de servicio; con la rosca dañada van nuevos.
  - cuando: Revísalos con las fijaciones del chasis cada 6.000 km o 6 meses.
  - fallas: vibracion: Sin el apriete se aflojan.; maluso: Con llave de impacto se barre la rosca del motor.
  - sintomas: Golpe atrás al acelerar o frenar.; Rueda trasera desalineada.
  - arrastra: Perno flojo → el brazo se mueve → el rodamiento y la rueda sufren.
  - conecta: 1 · efectos: 0
- **11 · Soporte de la manguera en el brazo** · repara · media · HOLDER, BRAKE HOSE · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La platina que va adelante en el brazo trasero (1), con un tornillo (12), y guía la manguera del freno.
  - sirve: Sujeta la manguera para que no cuelgue ni roce.
  - porque: Se endereza si está poco doblado; rajado va nuevo.
  - cuando: Míralo cuando quites el brazo.
  - fallas: golpe: Se dobla al trabajar en el brazo.
  - sintomas: La manguera cuelga o roza.; Soporte doblado.
  - arrastra: Soporte suelto → la manguera roza → se gasta.
  - conecta: 12, 13 · efectos: 0
- **12 · Tornillo del soporte** · cambia · media · BOLT, FLANGE DEEP RECESS · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El tornillo que sujeta el soporte de la manguera en el brazo (11).
  - sirve: Mantiene el soporte firme.
  - porque: Barrido va nuevo; se aprieta firme, sin pasarse en el aluminio.
  - cuando: Revísalo cuando quites el brazo.
  - fallas: vibracion: Se afloja sin el apriete.
  - sintomas: Soporte flojo.
  - arrastra: Tornillo flojo → el soporte se mueve → la manguera roza.
  - conecta: 11 · efectos: 0
- **13 · Abrazadera de la manguera** · cambia · media · CLAMP · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La grapa que sujeta la manguera del freno al brazo trasero (1).
  - sirve: Mantiene la manguera en su camino a lo largo del brazo.
  - porque: Rota va nueva; es barata.
  - cuando: Mírala cuando laves la moto.
  - fallas: desgaste: Se rompe con el sol y el calor.
  - sintomas: Manguera suelta a mitad del brazo.
  - arrastra: Grapa rota → la manguera se mueve → roza con la rueda.
  - conecta: 11, 1 · efectos: 0
- **14 · Amortiguadores** · cambia · media · SHOCK ABSORBER ASSY, REAR · 2 piezas · aprox.: sirve, sintomas, fallas
  - que: Los dos amortiguadores traseros, uno a cada lado: el derecho va al brazo trasero (1) y el izquierdo, al motor. Cada uno trae resorte, depósito de aceite y aro de precarga.
  - sirve: Sostienen el motor y la rueda desde el chasis: el resorte aguanta el peso y el aceite frena el rebote.
  - porque: No se desarman en el taller común: van nuevos, y en par aunque solo falle uno. La precarga se ajusta igual en los dos: posición 1 estándar, 2 dura.
  - cuando: Revisa su funcionamiento y que no boten aceite cada 6.000 km o 6 meses.
  - fallas: desgaste: Con los km el aceite pierde fuerza y el retén interno bota aceite.; golpe: Un golpe dobla el vástago.
  - sintomas: La moto rebota varias veces después de un hueco.; Aceite en el cuerpo del amortiguador.; Golpe seco atrás o la cola muy baja con pasajero.
  - arrastra: Amortiguador sin aceite → la moto rebota → la llanta pierde agarre en los huecos.
  - conecta: 15, 16, 2 · efectos: 0
- **15 · Pernos de abajo** · cambia · media · BOLT, FLANGE · 2 piezas · aprox.: sirve, sintomas, fallas, porque
  - que: Los dos pernos con brida de la parte de abajo de los amortiguadores (14): uno al brazo trasero (1) (por el caucho (2)) y otro al motor.
  - sirve: Sujetan la punta de abajo de cada amortiguador.
  - porque: Gastados o con la rosca dañada van nuevos; se aprietan al torque del manual de servicio.
  - cuando: Revísalos con las fijaciones del chasis cada 6.000 km o 6 meses.
  - fallas: vibracion: Se aflojan sin el apriete.
  - sintomas: Golpeteo atrás.; Amortiguador flojo abajo.
  - arrastra: Perno flojo → el amortiguador golpea → el ojo y el caucho se gastan.
  - conecta: 14, 2 · efectos: 0
- **16 · Pernos de arriba** · cambia · media · BOLT, FLANGE · 2 piezas · aprox.: sirve, sintomas, fallas, porque
  - que: Los dos pernos largos de arriba que unen cada amortiguador (14) al chasis, con su tuerca (18).
  - sirve: Sujetan la punta de arriba de cada amortiguador.
  - porque: Torcidos o con la rosca dañada van nuevos; tuerca al torque del manual de servicio.
  - cuando: Revísalos con las fijaciones del chasis cada 6.000 km o 6 meses.
  - fallas: vibracion: Se aflojan si la tuerca no tiene el apriete.
  - sintomas: Golpeteo atrás.; Amortiguador flojo arriba.
  - arrastra: Perno flojo → golpe arriba → el ojo del amortiguador se ovaliza.
  - conecta: 14, 18, 17 · efectos: 0
- **17 · Arandelas** · cambia · media · WASHER, PLATE · 4 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Las cuatro arandelas planas de los pernos de arriba (16), una a cada lado del ojo del amortiguador (14).
  - sirve: Reparten el apriete y protegen el ojo del amortiguador.
  - porque: Se vuelven a usar si están planas; marcadas van nuevas.
  - cuando: Revísalas cuando quites los amortiguadores.
  - fallas: desgaste: Se marcan con los aprietes.
  - sintomas: Marcas en el ojo del amortiguador.
  - arrastra: Arandela olvidada → el ojo se marca → el amortiguador queda flojo.
  - conecta: 16, 18 · efectos: 0
- **18 · Tuercas** · cambia · media · NUT, HEXAGON · 2 piezas · aprox.: sirve, sintomas, fallas, porque
  - que: Las dos tuercas de los pernos de arriba (16).
  - sirve: Aprietan cada perno de arriba contra el chasis.
  - porque: Con la rosca dañada van nuevas; al torque del manual de servicio.
  - cuando: Revísalas con las fijaciones del chasis cada 6.000 km o 6 meses.
  - fallas: vibracion: Se aflojan sin el apriete.
  - sintomas: Perno de arriba flojo.
  - arrastra: Tuerca floja → perno flojo → golpe arriba.
  - conecta: 16 · efectos: 0

## Cómo funciona
1. 1 · Un solo bloque. El motor y el brazo trasero (1) van unidos y giran juntos sobre el soporte del motor. Los dos amortiguadores (14) los sostienen desde el chasis.
2. 2 · El hueco. La rueda sube, el bloque gira sobre el soporte y los amortiguadores se acortan: el resorte se comprime y aguanta el golpe.
3. 3 · Dos lados, un ajuste. Uno va al brazo y el otro al motor. Por eso trabajan en par y la precarga va igual en los dos: posición 1 estándar o 2 dura (con pasajero o carga).
4. 4 · El rebote. El resorte empuja la rueda de vuelta al piso y el aceite del amortiguador frena el regreso: sin aceite, la moto rebota como un resorte suelto.
5. 5 · La punta del eje. El rodamiento (4) del brazo sostiene la punta del eje de la rueda, que gira. Si se gasta, la rueda trasera toma juego de lado.

## Si falla
- **Amortiguador sin aceite**: Amortiguadores: El retén interno bota el aceite y el amortiguador ya no frena el rebote. → Caucho del amortiguador: El ojo golpea en cada hueco y el caucho se raja. → Pernos de abajo: Con el caucho roto, el perno de abajo trabaja con juego, se gasta y la cola golpetea.
- **Rodamiento del brazo gastado**: Retenes del brazo: Uno de los retenes se raja y deja entrar agua. → Rodamiento del brazo: El rodamiento se oxida, suena y toma juego. → Brazo trasero: La punta del eje se mueve en el brazo: la rueda trasera se siente floja en las curvas.
- **Pernos del brazo flojos**: Pernos del brazo: Los pernos pierden el apriete. → Brazo trasero: El brazo se mueve contra el motor y desalinea la rueda. → Rodamiento del brazo: El rodamiento trabaja torcido y se daña.

## Cuándo
- Amortiguadores: Que funcionen bien y no boten aceite: cada 6.000 km o 6 meses (no en el de 1.000). · manual del propietario NMAX 155 (B6Y4, 2022: otra versión de la BBE4), cuadro de mantenimiento (p. 9-6, fila 19 «Conjuntos amortiguadores») Seguro
- Pernos del brazo y de los amortiguadores: Que estén apretados: cada 6.000 km o 6 meses. · manual del propietario NMAX 155 (B6Y4, 2022: otra versión de la BBE4), cuadro de mantenimiento (p. 9-5, fila 13 «Fijaciones del bastidor») Seguro
- Rodamiento del brazo: Que gire suave, junto con los de las ruedas: cada 6.000 km o 6 meses. · manual del propietario NMAX 155 (B6Y4, 2022: otra versión de la BBE4), cuadro de mantenimiento (p. 9-5, fila 11 «Cojinetes de rueda»); que incluya el del brazo es lectura de TallerYa Aproximado

## Fuentes y certezas
- Seguro: Números, nombres, cantidades y códigos: catálogo de partes Yamaha NMAX 155 2024 (BBE4, Colombia), fig. 17 «Rear arm & suspension».
- Seguro: Precarga de los amortiguadores (aro con posición 1 estándar y 2 dura, los dos por igual: p. 6-19 y 6-20) y revisión de amortiguadores, fijaciones y cojinetes cada 6.000 km o 6 meses (p. 9-5 y 9-6): manual del propietario NMAX 155 (B6Y4, 2022: otra versión de la BBE4).
- Aprox.: Dibujo simplificado como en el plano; el amortiguador del lado del motor va detrás. Lo que va dentro del brazo (rodamiento, retenes, collares y caucho) solo se ve desarmado.
- Aprox.: Orden del desarme, que la tuerca del eje (fig. 23) se afloje frenando y el cáliper se suelte antes del brazo y que el amortiguador de este lado vaya al brazo y el otro al motor: práctica de taller y el plano (no hay manual de servicio de la NMAX en la carpeta).
- Aprox.: Torques: sin dato (manual de servicio). «Cómo funciona»: recorrido en %, sin cifra del manual.
- Aprox.: Fallas, síntomas y decisiones: práctica de taller.

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `yamaha-nmax-155-2022-B6Y4-manual-propietario.pdf` (manual de propietario, sin torques de chasis ni motor; 112 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 57 (impresa 7-3, 4 piezas), 70 (impresa 9-9, 3 piezas), 79 (impresa 9-18, 2 piezas), 80 (impresa 9-19, 2 piezas), 93 (impresa 9-32, 3 piezas), 94 (impresa 9-33, 2 piezas)
  claves buscadas: abrazadera, amortiguadores, arandelas, brazo, caucho, collar, pernos, retenes, rodamiento, soporte, tornillo, tornillos, tuercas · para más: `buscar_manual.py nmax-bbe4 "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Torques del brazo, de la tapa y de los amortiguadores: no hay manual de servicio de la NMAX.
- Defecto en otra lámina: el cáliper trasero va del lado derecho, en el brazo (soportes de la manguera de la fig. 17), y nmax-fig24 dice lado izquierdo: corregir nmax-fig24. Bajo la tapa va la tuerca autoblocante del eje (fig. 23, ref. 6); sin manual de servicio falta confirmar su torque y el orden exacto del collar (5).
- El 3D del brazo y del amortiguador no se hizo (formas difíciles de revolución con piezas propias).
