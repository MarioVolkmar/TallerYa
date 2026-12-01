<!-- json e32b01f9b42d -->
# Revisión rápida · nmax-fig23

Rueda trasera · Yamaha NMAX 155 · catálogo nmax-bbe4 fig. 23 · página `motor/nmax-fig23.html` · hermana `nmax-fig21` (lo heredado sin cambio ya se revisó allá y va resumido)

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 0 avisos.
- Medición: Bloqueantes: ninguno · Medible APRUEBA · Notas estimadas (criterios medibles): 6: 5 · 8: 4.7 · 9: 5.0 · 10: 5.0 · 11: 4.8 · 12: 4.8  → promedio 4.88

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 Rin trasero ×1 · 2 Rotor del sensor del ABS ×1 · 3 Tornillos del rotor ×3 · 4 Llanta trasera ×1 · 5 Válvula de la llanta ×1 · 6 Tuerca de la rueda ×1

## Grupos (nombre (id); tornillería aparte)
- **Rin y tuerca** [rueda]: Rin trasero (1) · Tuerca de la rueda (6)
- **Rotor del sensor del ABS** [rotor]: Rotor del sensor del ABS (2) · Tornillos del rotor (3, 3b, 3c)
- **Llanta y válvula** [llanta]: Llanta trasera (4), Válvula de la llanta (5)

## Desarme
1. Brazo fuera y tuerca. Gato central, escape frío y bloque bajo el motor. Quita escape (fig. 9) y tapa del brazo; frenando atrás, afloja la tuerca (6). Saca cáliper (manguera puesta), sensor del ABS, pie del amortiguador derecho, tuerca y brazo (fig. 17).
2. Rueda. Saca el rin (1) recto, sin ladearlo, de las estrías del eje, sin golpear el disco ni el rotor. Al armar: estrías limpias con grasa, tuerca nueva al torque del manual; brazo con su separador, amortiguador, sensor y cáliper; bombea el freno.
3. (heredado)
4. Llanta y válvula. En la desmontadora, saca la llanta (4) sin rayar el borde del rin (1); cambia la válvula (5) si está rajada. Al armar: la flecha de la llanta en el sentido de giro, balanceo y 36 psi en frío.

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **1 · Rin trasero** · cambia · taller · CAST WHEEL, REAR · 1 pieza · aprox.: sirve, sintomas, fallas, porque
  - que: La rueda de aluminio fundido de 13 pulgadas, para llanta sin cámara. Su cubo tiene estrías que encajan en el eje de la transmisión (fig. 13): no lleva rodamientos propios. En el cubo van el disco (fig. 24) y el rotor del sensor (2).
  - sirve: Recibe la fuerza del motor por las estrías y la lleva a la llanta (4).
  - porque: Se mide el descentramiento con un comparador (límite en el manual de servicio). Torcido, rajado o con las estrías gastadas va nuevo; si las del eje también están gastadas, el eje se cambia (fig. 13).
  - cuando: (heredado)
  - fallas: desgaste: Con la tuerca floja o las estrías secas, las estrías se gastan y toman juego.; (heredado)
  - sintomas: Golpe o juego al acelerar y soltar.; Vibra a cierta velocidad.; (heredado)
  - arrastra: Tuerca floja → estrías con juego → golpe al acelerar y rin que se gasta por dentro.
  - conecta: 4, 6, 2 · efectos: 0
- **2 · Rotor del sensor del ABS** · repara · media · ROTOR, SENSOR · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El anillo de acero con ventanas que va atornillado al cubo de la rueda trasera, del lado de la tuerca, con tres tornillos (3).
  - sirve: El sensor del ABS, fijo junto a la rueda, cuenta sus ventanas al pasar: así la unidad del ABS sabe a qué velocidad gira la rueda trasera.
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 3, 1 · efectos: 0
- **3 · Tornillos del rotor** · cambia · media · SCREW · 3 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: El rotor se mueve o suena.; Luz del ABS encendida.
  - arrastra: (heredado)
  - conecta: 2 · efectos: 0
- **4 · Llanta trasera** · cambia · taller · TIRE (130/70-13M/C 63P) · 1 pieza · aprox.: sirve, sintomas, fallas, porque
  - que: La llanta 130/70-13 M/C 63P, sin cámara (en el manual de la versión 2022: IRC SS-560R).
  - sirve: Lleva la fuerza del motor al piso, agarra al frenar y sella el aire contra el rin (1).
  - porque: (heredado)
  - cuando: Presión y dibujo antes de salir: 36 psi (250 kPa) en frío.
  - fallas: desgaste: Es la que más se gasta: empuja y frena; con el sol se cuartea.; (heredado)
  - sintomas: Pierde aire de a poco.; Dibujo gastado en el centro o cuarteado.; La cola se siente floja en las curvas.
  - arrastra: (heredado)
  - conecta: 1, 5 · efectos: 0
- **5 · Válvula de la llanta** · cambia · taller · VALVE, RIM · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 4, 1 · efectos: 0
- **6 · Tuerca de la rueda** · cambia · media · NUT, SELF-LOCKING · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La tuerca autoblocante grande (hecha para no aflojarse sola) que sujeta el rin (1) en la punta del eje de la transmisión.
  - sirve: Aprieta el cubo contra el tope del eje para que las estrías no tengan juego.
  - porque: Va nueva cada vez que se quita y se aprieta al torque del manual de servicio, con la rueda bloqueada (el cáliper está afuera).
  - cuando: (heredado)
  - fallas: maluso: Reusada ya no se traba y se puede aflojar.; vibracion: Sin el apriete se afloja y las estrías se golpean.
  - sintomas: Golpe al acelerar y soltar.; (heredado)
  - arrastra: Tuerca floja → estrías con juego → el cubo y el eje se gastan.
  - conecta: 1 · efectos: 0
- fichas con los textos principales heredados: 3, 5

## Cómo funciona
1. 1 · El eje sale de la caja. La correa y los engranajes de la transmisión (fig. 12 y 13) hacen girar el eje que sale por el centro de la rueda. Ese eje es el que mueve todo: la rueda no tiene motor propio.
2. 2 · Las estrías arrastran la rueda. El cubo del rin (1) tiene estrías que encajan en las del eje: los dos giran juntos. La tuerca (6) aprieta el cubo contra el tope para que no haya juego.
3. 3 · El brazo sostiene la punta. Por fuera de la tuerca, el rodamiento del brazo trasero (fig. 17) sostiene la punta del eje: así el eje no trabaja solo desde la caja.
4. 4 · El sensor del ABS. El rotor (2) va atornillado al cubo y gira con la rueda; el sensor, fijo, cuenta sus ventanas. Así el ABS sabe a qué velocidad gira la rueda trasera y afloja el freno si se va a bloquear.
5. 5 · La llanta lleva la carga. Atrás va la mayor parte del peso y toda la fuerza del motor: por eso la llanta (4) trasera pide 36 psi en frío, más que la de adelante, y es la que más se gasta.

## Si falla
- **Tuerca floja**: Tuerca de la rueda: La tuerca queda sin su apriete o se reusa una tuerca vieja que ya no se traba. → Rin trasero: Las estrías del cubo golpean contra las del eje en cada acelerada y se gastan. → Llanta trasera: La rueda toma juego: suena al acelerar y la cola se siente suelta al acelerar y al frenar.
- **Rotor del sensor golpeado**: Rotor del sensor del ABS: Un golpe tuerce el rotor. → Tornillos del rotor: El golpe también afloja sus tornillos y el rotor bambolea frente al sensor. → Rin trasero: El ABS lee mal la velocidad de la rueda: se prende su luz y frenas sin ABS.

## Cuándo
- Llanta trasera: Presión y dibujo antes de salir: 36 psi (250 kPa) en frío, con una o dos personas; nueva con el dibujo a 1,0 mm. · manual del propietario NMAX 155 (B6Y4, 2022: otra versión de la BBE4), «Neumáticos» (p. 9-20 y 9-21) Seguro
- Rin trasero: Que no esté descentrado ni dañado: cada 6.000 km o 6 meses. · manual del propietario NMAX 155 (B6Y4, 2022: otra versión de la BBE4), cuadro de mantenimiento (p. 9-5, fila 9 «Ruedas») Seguro

## Fuentes y certezas
- Seguro: Números, nombres, cantidades y códigos: catálogo de partes Yamaha NMAX 155 2024 (BBE4, Colombia), fig. 23 «Rear wheel».
- Seguro: Llanta 130/70-13 M/C 63P sin cámara, 36 psi (250 kPa) en frío con una o dos personas y dibujo mínimo 1,0 mm (p. 9-20 y 9-21); ruedas cada 6.000 km o 6 meses (p. 9-5); rotor del sensor de la rueda trasera (p. 6-12): manual del propietario NMAX 155 (B6Y4, 2022: otra versión de la BBE4).
- Aprox.: Dibujo simplificado desde el lado de la tuerca (el derecho, porque el eje sale de la caja de la izquierda); las piezas comunes se ven de frente.
- Aprox.: Orden del desarme (escape y brazo antes de la tuerca) y cómo se frena la rueda para aflojarla: práctica de taller y el plano de la fig. 17 (no hay manual de servicio de la NMAX en la carpeta).
- Aprox.: Torques de la tuerca y de los tornillos del rotor y límite del rin: sin dato (manual de servicio).
- Aprox.: Fallas, síntomas y decisiones: práctica de taller.

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `yamaha-nmax-155-2022-B6Y4-manual-propietario.pdf` (manual de propietario, sin torques de chasis ni motor; 112 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 44 (impresa 6-12, 3 piezas), 83 (impresa 9-22, 2 piezas), 89 (impresa 9-28, 3 piezas), 101 (impresa 10-1, 2 piezas), 102 (impresa 10-2, 2 piezas), 109 (impresa 13-1, 3 piezas)
  claves buscadas: llanta, rotor, rueda, tornillos, trasera, tuerca, válvula · para más: `buscar_manual.py nmax-bbe4 "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Torques de la tuerca de la rueda y de los tornillos del rotor y límite de descentramiento del rin: no hay manual de servicio de la NMAX.
- Orden del desarme sin manual de servicio (escape, cáliper, sensor y brazo antes de la tuerca). Defecto en otra lámina: el cáliper trasero va del lado derecho, en el brazo (fig. 17), y nmax-fig24 dice lado izquierdo: corregir nmax-fig24.
- La llanta no tiene tarea en garaje/intervalos/yamaha_nmax_155.json (se usa el manual del propietario).
- Catálogo: la fase pasó del doble (8 min) por buscar datos en el manual del propietario, que sirvió también para la fig. 21.
