<!-- json c0239b2c002c -->
# Revisión rápida · cr4-freno

Freno delantero · AKT CR4 125 · catálogo akt-cr4 fig. F6 · página `motor/cr4-freno.html` · hermana `nkd-freno` (lo heredado sin cambio ya se revisó allá y va resumido)

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 1 avisos.
  - aviso: paso 1: aflojar el cable o soltar el mando va primero (primera frase del paso 1), antes de drenar o quitar tapas
- Medición: Bloqueantes: ninguno · Medible APRUEBA · Notas estimadas (criterios medibles): 6: 5 · 8: 5.0 · 9: 5.0 · 10: 5.0 · 11: 4.8 · 12: 4.8  → promedio 4.93

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 Freno Delantero Cto 125CR4 CBS ×1 · 2 Bomba del freno ×1 · 3 Manigueta del freno ×1 · 4 Interruptor del freno ×1 · 5 Manguera del freno ×1 · 6 Cáliper (completo) ×1 · 7 Pastillas de freno (juego) ×1 · 8 Cable del freno combinado (CBS) ×1

## Grupos (nombre (id); tornillería aparte)
- **Bomba y manigueta** [mando]: Bomba del freno (2), Manigueta del freno (3), Interruptor del freno (4)
- **Cable del pedal (CBS)** [cable]: Cable del freno combinado (CBS) (8)
- **Manguera** [manguera]: Manguera del freno (5)
- **Cáliper y pastillas** [caliper]: Cáliper (completo) (6), Pastillas de freno (juego) (7a), Pastillas de freno (juego) (7b)

## Desarme
1. Cable del pedal. Solo si cambias el cable o la bomba. Afloja la tuerca del pedal y suelta el cable de la palanca de abajo de la bomba (2); anota por dónde pasa. Al armar, déjalo con holgura: la rueda de adelante debe girar libre.
2. Cáliper. Saca los dos tornillos que lo sujetan a la barra y sácalo del disco con la manguera puesta: déjalo colgando sin estirarla. No aprietes la manigueta ni pises el pedal del freno trasero con el cáliper fuera: sacarías el pistón.
3. Pastillas. Saca el pasador y las dos pastillas. Se cambian siempre por pares; limpia el pistón antes de empujarlo para que entren las nuevas, y vigila que el depósito no rebose sobre la pintura.
4. Manguera. Solo si cambias la manguera, la bomba o el cáliper. Trapo sobre la pintura y saca el líquido del depósito con una jeringa. Afloja sus dos uniones (bomba y cáliper): las arandelas de cobre van nuevas. Al armar, purga el freno.
5. Interruptor del freno. Solo si cambias el interruptor o la bomba. Desconecta sus cables y saca el tornillo que lo sujeta a la bomba, debajo de la manigueta.
6. (heredado)
7. (heredado)

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **2 · Bomba del freno** · cambia · taller · Bomba Freno Delantero 125CR4/125TTR CBS · 1 pieza · también en el kit ref. 1 (Freno Delantero Cto 125CR4 CBS, 291410290-0001) · aprox.: que, sirve, sintomas, fallas, cuando
  - que: (heredado)
  - sirve: Cuando aprietas la manigueta (3) (o el cable (8) del pedal jala su palanca), su pistón empuja el líquido (liquido) por la manguera (5) hasta el cáliper (6).
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: (heredado); (heredado)
  - conecta: 3, 4, 5, 8, liquido · efectos: 0
- **3 · Manigueta del freno** · cambia · facil · Manigueta Freno 125CR4/125TTR CBS · 1 pieza · también en el kit ref. 1 (Freno Delantero Cto 125CR4 CBS, 291410290-0001) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: (heredado); (heredado)
  - conecta: 2, 4 · efectos: 0
- **4 · Interruptor del freno** · cambia · facil · Switch Freno Delantero 125CR4 · 1 pieza · también en el kit ref. 1 (Freno Delantero Cto 125CR4 CBS, 291410290-0001) · aprox.: sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 3, 2 · efectos: 0
- **5 · Manguera del freno** · cambia · taller · Manguera freno delantero 125CR4 · 1 pieza · también en el kit ref. 1 (Freno Delantero Cto 125CR4 CBS, 291410290-0001) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El tubo de caucho reforzado que va de la bomba (2) al cáliper (6). Cada punta lleva un ojo con su tornillo de unión hueco (no sale numerado en esta figura).
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 2, 6 · efectos: 0
- **6 · Cáliper (completo)** · repara · taller · Caliper Delantero Cto 125CR4/R3 · 1 pieza · también en el kit ref. 1 (Freno Delantero Cto 125CR4 CBS, 291410290-0001) · aprox.: sirve, sintomas, fallas, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado); (heredado)
  - arrastra: (heredado); (heredado)
  - conecta: 7, 5, disco, barra · efectos: 0
- **7 · Pastillas de freno (juego)** · cambia · taller · Jgo Pastillas Freno 125R/125CR4 · 1 pieza · también en el kit ref. 1 (Freno Delantero Cto 125CR4 CBS, 291410290-0001) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado); (heredado)
  - arrastra: (heredado); (heredado)
  - conecta: 6, disco · efectos: 0
- **8 · Cable del freno combinado (CBS)** · cambia · taller · Cable Freno Delantero 125CR4 CBS · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Un cable de acero con funda, de 125 cm, que va del pedal del freno trasero a la palanca de abajo de la bomba (2).
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: (heredado); (heredado)
  - conecta: 2 · efectos: 0
- **barra · Barra derecha de la suspensión** · repara · taller · Otra lámina (suspensión delantera) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 6 · efectos: 0
- **disco · Disco de freno** · cambia · taller · Lámina de la rueda delantera · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 7, 6 · efectos: 0
- **liquido · Líquido de frenos DOT 3 o DOT 4** · cambia · taller · Otra lámina · líquido del sistema · aprox.: sirve, sintomas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 2, 5, 6 · efectos: 0
- fichas con los textos principales heredados: 3, 4, 6, 7, barra, disco, liquido

## Cómo funciona
1. (heredado)
2. 2 · Aprietas la manigueta derecha. Es una palanca: con poco esfuerzo empuja un pistón pequeño dentro de la bomba. Si pisas el pedal, el cable (8) del freno combinado jala la palanca de abajo de la bomba y también frena un poco adelante.
3. 3 · La presión viaja por el líquido. El líquido no se comprime: la presión llega al cáliper al instante y su pistón, más grande que el de la bomba, multiplica tu fuerza.
4. (heredado)
5. (heredado)
6. (heredado)
7. (heredado)

## Si falla
- **Arandelas de cobre reutilizadas**: Manguera del freno: La unión de la manguera (tornillo hueco) queda sin sellar: sale líquido por la punta. → Bomba del freno: Entra aire al sistema y la bomba empuja burbujas. → Manigueta del freno: La manigueta se va al fondo y casi no frena.

## Cuándo
- Pastillas: revisar el desgaste: En cada servicio; cámbialas cuando la ranura de desgaste casi no se vea. · Práctica de taller; confirmar en el manual del propietario CR4. Práctica de taller
- Líquido de frenos: cambiar: Cada 2 años, ruede lo que ruede. · Práctica de taller (plazo usual de las marcas); confirmar en el manual del propietario CR4. Práctica de taller
- Manguera del freno: revisar y cambiar: Revísala en cada servicio; cámbiala cada 4 años. · Práctica de taller. Práctica de taller
- Cable del freno combinado: revisar el ajuste: Cada vez que ajustes el freno de atrás. · Práctica de taller; ajuste exacto en el manual de servicio AKT. Práctica de taller

## Fuentes y certezas
- Seguro: Números, nombres, códigos y cantidades: catálogo de partes AKT 125 CR4 CBS, fig. F-6 «Sistema freno CBS» (p. 19 del PDF).
- Seguro: Cable del CBS de 125 cm: nota del mismo catálogo.
- Aprox.: Vista desde el lado derecho: bomba arriba en el manubrio y cáliper abajo en la barra; proporciones a ojo.
- Aprox.: Cáliper, pastillas y disco adaptados de otras láminas de freno de TallerYa (cáliper flotante y bomba de manubrio).
- Aprox.: Contenido del kit ref. 1: por el plano (la llave abarca bomba, manigueta, interruptor, manguera, cáliper y pastillas; el cable va aparte).
- Aprox.: Orden del desarme, fallas, síntomas y plazos: práctica de taller.

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `manual-usuario-cr4.pdf`: sin texto con esas piezas (¿escaneado?)
  claves buscadas: barra, bomba, cable, cáliper, disco, freno, interruptor, líquido, manguera, manigueta, pastillas · para más: `buscar_manual.py akt-cr4 "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Torques de los tornillos de unión y del cáliper: sin dato; confirmar con el manual de servicio AKT.
- Tipo de líquido (DOT 3 o DOT 4) y plazos de cambio: el manual del propietario está escaneado; no hay tareas de freno en garaje/intervalos/akt_cr4_125.json.
- Kit ref. 1: según el plano trae bomba, manigueta, interruptor, manguera, cáliper y pastillas, no el cable; confirmar existencias con AKT.
- Ajuste del cable del CBS: confirmar en el manual de servicio.
- Sin 3D propio para bomba y cáliper.
