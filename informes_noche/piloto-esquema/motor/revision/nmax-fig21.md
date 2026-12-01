<!-- json 90417646d554 -->
# Revisión rápida · nmax-fig21

Rueda delantera · Yamaha NMAX 155 · catálogo nmax-bbe4 fig. 21 · página `motor/nmax-fig21.html` · hermana `crypton-rueda-delantera` (lo heredado sin cambio ya se revisó allá y va resumido)

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 2 avisos.
  - aviso: armado transparente: 4·4 y 3·3 muy juntos (1.1 px de radio); solo se ven al tocar la pieza
  - aviso: v2.grupos[rodamientos]: la píldora del grupo apunta a piezas que no se ven armadas (¿kit sin cuerpo? va en «kits», sin grupo)
- Medición: Bloqueantes: ninguno · Medible APRUEBA · Notas estimadas (criterios medibles): 6: 5 · 8: 4.7 · 9: 5.0 · 10: 5.0 · 11: 4.8 · 12: 4.8  → promedio 4.88

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 Rin delantero ×1 · 2 Separador de los rodamientos ×1 · 3 Retenes de la rueda ×2 · 4 Rodamientos de la rueda ×2 · 5 Rotor del sensor del ABS ×1 · 6 Tornillos del rotor ×3 · 7 Llanta delantera ×1 · 8 Válvula de la llanta ×1 · 9 Collares del eje ×2 · 10 Eje de la rueda ×1 · 11 Tuerca del eje ×1 · 12 Arandela del eje ×1

## Grupos (nombre (id); tornillería aparte)
- **Eje y collares** [eje]: Eje de la rueda (10), Collares del eje (9), Collares del eje (9b) · Tuerca del eje (11) · Arandela del eje (12)
- **Rotor del sensor del ABS** [rotor]: Rotor del sensor del ABS (5) · Tornillos del rotor (6, 6b, 6c)
- **Rodamientos y retenes** [rodamientos]: Retenes de la rueda (3), Retenes de la rueda (3b), Rodamientos de la rueda (4), Rodamientos de la rueda (4b), Separador de los rodamientos (2)
- **Rin, llanta y válvula** [rueda]: Rin delantero (1), Llanta delantera (7), Válvula de la llanta (8)

## Desarme
1. Rueda en el aire y tuerca. Moto en el gato central y un bloque firme bajo el chasis. Suelta el sensor del ABS y el cáliper (fig. 22) sin colgarlo de la manguera. Quita la tuerca (11) y la arandela (12).
2. Eje y rueda. Sostén la rueda y saca el eje (10); salen los dos collares (9). No aprietes la manigueta sin el disco. Al armar: eje con grasa, hunde la horquilla, tuerca nueva al torque del manual; monta cáliper y sensor y bombea la manigueta antes de rodar.
3. Rotor del sensor. Solo si está torcido o lo cambias: quita los tres tornillos (6) y el rotor (5). Al armar: limpio, plano y con los tornillos en cruz al torque del manual; torcido, el ABS marca falla.
4. Rodamientos. Solo si suenan o tienen juego: saca los retenes (3), bota uno de los rodamientos (4) desde el otro lado, saca el separador (2) y luego el otro. Al armar: nuevos, empujados por la pista de afuera.
5. Llanta y válvula. En la desmontadora, saca la llanta (7) sin rayar el borde del rin (1); cambia la válvula (8) si está rajada. Al armar: flecha de giro hacia adelante, balanceo y 22 psi en frío.

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **1 · Rin delantero** · cambia · taller · CAST WHEEL, FRONT · 1 pieza · aprox.: sirve, sintomas, fallas, porque
  - que: La rueda de aluminio fundido de 13 pulgadas, para llanta sin cámara: en el centro lleva el cubo con los rodamientos (4); a un lado va el disco del freno (fig. 22) y en el cubo, el rotor del sensor (5).
  - sirve: Sostiene la llanta (7) y sella el aire con ella. Gira sobre los rodamientos alrededor del eje (10).
  - porque: Se mide el descentramiento radial y de lado con un comparador; el límite está en el manual de servicio. Si pasa, o si está rajado, va nuevo: un rin de aluminio no se endereza a martillo.
  - cuando: Revisa que no esté torcido ni golpeado cada 6.000 km o 6 meses y después de un hueco fuerte.
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 7, 4, 5 · efectos: 0
- **2 · Separador de los rodamientos** · repara · taller · COLLAR · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El tubo de acero que va por dentro del cubo, entre los rodamientos (4).
  - sirve: Recibe el apriete de la tuerca (11) para que las pistas de adentro no se junten y los rodamientos no se frenen.
  - porque: Se limpia y vuelve a su sitio; va nuevo solo si está torcido o picado.
  - cuando: Míralo cuando cambies los rodamientos.
  - fallas: maluso: Si se arma corrido o se olvida, la tuerca aprieta los rodamientos de lado.; humedad: Se oxida si entra agua al cubo.
  - sintomas: (heredado); Rueda que gira dura con la tuerca apretada.
  - arrastra: Separador olvidado → rodamientos apretados → se calientan y se dañan.
  - conecta: 4, 11 · efectos: 0
- **3 · Retenes de la rueda** · cambia · taller · OIL SEAL · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Los dos retenes de caucho, uno a cada lado del cubo, por fuera de los rodamientos (4).
  - sirve: Atajan el agua y el barro; su labio roza el collar (9) de su lado.
  - porque: No se reparan: van nuevos cada vez que se sacan, porque al sacarlos se doblan.
  - cuando: Cámbialos junto con los rodamientos.
  - fallas: desgaste: El labio se endurece y se raja con los años.; maluso: El chorro a presión en el centro de la rueda le pasa agua.
  - sintomas: Óxido o grasa café saliendo por el centro de la rueda.; Rodamientos que suenan pronto.
  - arrastra: Retén rajado → entra agua → rodamiento oxidado.
  - conecta: 4, 9 · efectos: 0
- **4 · Rodamientos de la rueda** · cambia · taller · BEARING · 2 piezas · aprox.: sirve, sintomas, fallas, porque
  - que: (heredado)
  - sirve: (heredado)
  - porque: No se reparan: van los dos nuevos y con retenes nuevos. Se instalan empujando solo por la pista de afuera, con el cubo limpio.
  - cuando: Revisa que giren suave cada 6.000 km o 6 meses; cámbialos si suenan o tienen juego.
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado); Rueda que gira dura.
  - arrastra: (heredado)
  - conecta: 2, 3, 1 · efectos: 0
- **5 · Rotor del sensor del ABS** · repara · media · ROTOR, SENSOR · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El anillo de acero con ventanas que va atornillado al cubo de la rueda con tres tornillos (6).
  - sirve: El sensor del ABS, fijo junto a la rueda, cuenta sus ventanas al pasar: así la unidad del ABS sabe a qué velocidad gira la rueda delantera.
  - porque: Se limpia; si está torcido, rajado o le falta una ventana, va nuevo: no se endereza. La luz del ABS también puede ser el sensor o su cable (otra lámina).
  - cuando: Míralo cada vez que laves la moto o saques la rueda; si se prende la luz del ABS, revísalo primero.
  - fallas: golpe: Un golpe o una rueda mal montada lo tuerce y roza el sensor.; suciedad: Barro o limalla pegada en las ventanas falsea la lectura.
  - sintomas: Se enciende la luz del ABS.; El ABS actúa sin necesidad o no actúa.
  - arrastra: Rotor torcido → el sensor lee mal → luz del ABS encendida y frenada sin ABS.
  - conecta: 6, 1 · efectos: 0
- **6 · Tornillos del rotor** · cambia · media · SCREW · 3 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Los tres tornillos pequeños que sujetan el rotor del sensor (5) al cubo.
  - sirve: Lo mantienen plano y centrado frente al sensor.
  - porque: Si la cabeza está barrida, van nuevos; se aprietan en cruz al torque del manual de servicio.
  - cuando: Revísalos cuando saques la rueda.
  - fallas: vibracion: Se aflojan si se arman sin el apriete.; maluso: Se barren con una punta que no es la del tornillo.
  - sintomas: El rotor se mueve o suena.; Luz del ABS encendida.
  - arrastra: Tornillo flojo → rotor torcido → el ABS lee mal.
  - conecta: 5 · efectos: 0
- **7 · Llanta delantera** · cambia · taller · TIRE (110/70-13M/C 48P) · 1 pieza · aprox.: sirve, sintomas, fallas, porque
  - que: La llanta 110/70-13 M/C 48P, sin cámara (en el manual de la versión 2022: IRC SS-570F).
  - sirve: Agarra el piso, amortigua los huecos y sella el aire contra el rin (1).
  - porque: Un pinchazo pequeño en la banda se repara por dentro; en el costado no. Con el dibujo a 1,0 mm va nueva, y adelante y atrás deben ser de la misma marca y diseño.
  - cuando: Presión y dibujo antes de salir: 22 psi (150 kPa) en frío.
  - fallas: desgaste: Con los km se gasta el dibujo; con el sol se cuartea.; maluso: Rodar con poca presión la calienta y la gasta de lado.
  - sintomas: Pierde aire de a poco.; Dibujo gastado o cuarteado.; Vibra o jala a un lado.
  - arrastra: Poca presión → la llanta se calienta y se gasta de lado → agarra menos al frenar.
  - conecta: 1, 8 · efectos: 0
- **8 · Válvula de la llanta** · cambia · taller · VALVE, RIM · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La válvula de caucho que va en el rin (1), por donde se infla la llanta (7) sin cámara.
  - sirve: Deja entrar el aire y lo retiene; la tapa la protege del polvo.
  - porque: Si fuga el gusanillo (el núcleo de adentro), se cambia solo el gusanillo; si el caucho está rajado, va nueva y hay que bajar la llanta del rin.
  - cuando: Cámbiala cada vez que cambies la llanta.
  - fallas: desgaste: El caucho se raja con el sol y los años.; suciedad: Sin tapa, el polvo deja el gusanillo abierto.
  - sintomas: La llanta pierde aire sin hueco a la vista.; Burbujas en la válvula con agua y jabón.
  - arrastra: Válvula rajada → la llanta pierde aire → rueda con poca presión.
  - conecta: 7, 1 · efectos: 0
- **9 · Collares del eje** · repara · media · COLLAR · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Los dos bujes de acero que van entre el cubo y cada barra de la horquilla, por donde pasa el eje (10).
  - sirve: Centran la rueda entre las barras y dan la superficie lisa donde roza el labio de cada retén (3).
  - porque: Se limpian y se engrasan; si están rayados o picados, van nuevos. Cada uno va en su lado: márcalos al sacarlos.
  - cuando: Límpialos cada vez que saques la rueda.
  - fallas: humedad: Se oxidan y rayan el labio del retén.; maluso: Si se cambian de lado, la rueda queda corrida.
  - sintomas: El disco roza las pastillas de un lado.; El retén se gasta rápido.
  - arrastra: Collar oxidado → raya el retén → entra agua al rodamiento.
  - conecta: 10, 3 · efectos: 0
- **10 · Eje de la rueda** · cambia · media · AXLE, WHEEL · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La varilla de acero que atraviesa las dos barras de la horquilla y el centro de la rueda.
  - sirve: (heredado)
  - porque: Se mide la flexión sobre bloques en V; el límite está en el manual de servicio. Si pasa, va nuevo: no se endereza. Al armar, con grasa.
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); La horquilla no baja pareja.
  - arrastra: (heredado)
  - conecta: 9, 11, 12 · efectos: 0
- **11 · Tuerca del eje** · cambia · media · NUT, SELF-LOCKING · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La tuerca autoblocante (con un anillo que la frena) del extremo del eje (10).
  - sirve: Aprieta todo el paquete del eje entre las barras de la horquilla.
  - porque: Va nueva cada vez que se quita. Se aprieta al torque del manual de servicio después de hundir la horquilla varias veces, para que el eje quede centrado.
  - cuando: Nueva cada vez que saques la rueda.
  - fallas: maluso: Reusada pierde el freno y se puede aflojar.; vibracion: Sin el apriete se afloja con los huecos.
  - sintomas: Rueda con juego de lado.; La tuerca gira sin esfuerzo al aflojarla.
  - arrastra: (heredado)
  - conecta: 10, 12 · efectos: 0
- **12 · Arandela del eje** · cambia · media · WASHER, PLATE · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La arandela plana entre la tuerca (11) y la barra de la horquilla.
  - sirve: Reparte el apriete y protege la barra.
  - porque: Se vuelve a usar si está plana; si está marcada o doblada, va nueva.
  - cuando: Revísala cuando saques la rueda.
  - fallas: desgaste: Se marca y se deforma con los aprietes.
  - sintomas: Marcas en la barra.; Tuerca que se afloja.
  - arrastra: Arandela doblada → apriete disparejo → la tuerca se afloja.
  - conecta: 11 · efectos: 0

## Cómo funciona
1. 1 · El eje no gira. La tuerca (11) aprieta, entre las dos barras de la horquilla, el eje (10), los collares (9), la pista de adentro de cada rodamiento (4) y el separador (2): todo eso queda quieto.
2. (heredado)
3. (heredado)
4. 4 · El sensor del ABS. El rotor (5) va atornillado al cubo y gira con la rueda; el sensor, fijo, cuenta sus ventanas. Así el ABS sabe a qué velocidad gira la rueda y afloja el freno si se va a bloquear.
5. 5 · Los retenes atajan el agua. El retén (3) de cada lado gira con el cubo y su labio roza el collar (9): no deja entrar agua ni barro al rodamiento. El chorro a presión en el centro de la rueda le mete agua.

## Si falla
- **Rotor del sensor golpeado**: Rotor del sensor del ABS: Un golpe tuerce el rotor o se le pega barro. → Tornillos del rotor: El golpe también afloja sus tornillos y el rotor bambolea frente al sensor. → Rin delantero: El ABS lee mal la velocidad de la rueda: se prende su luz y frenas sin ABS.
- **Llanta con poca presión**: Válvula de la llanta: La válvula se raja con el sol y pierde aire de a poco. → Llanta delantera: La llanta trabaja aplastada: se calienta, se gasta de lado y agarra menos. → Rin delantero: En un hueco, el borde del rin pega contra el piso y se tuerce.

## Cuándo
- Llanta delantera: Presión y dibujo antes de salir: 22 psi (150 kPa) en frío, con una o dos personas; nueva con el dibujo a 1,0 mm. · manual del propietario NMAX 155 (B6Y4, 2022: otra versión de la BBE4), «Neumáticos» (p. 9-20 y 9-21) Seguro
- Rin delantero: Que no esté descentrado ni dañado: cada 6.000 km o 6 meses. · manual del propietario NMAX 155 (B6Y4, 2022: otra versión de la BBE4), cuadro de mantenimiento (p. 9-5, fila 9 «Ruedas») Seguro
- Rodamientos de la rueda: Que giren suave: cada 6.000 km o 6 meses (no en el de 1.000). · manual del propietario NMAX 155 (B6Y4, 2022: otra versión de la BBE4), cuadro de mantenimiento (p. 9-5, fila 11 «Cojinetes de rueda») Seguro

## Fuentes y certezas
- Seguro: Números, nombres, cantidades y códigos: catálogo de partes Yamaha NMAX 155 2024 (BBE4, Colombia), fig. 21 «Front wheel».
- Seguro: Llanta 110/70-13 M/C 48P sin cámara (IRC SS-570F), 22 psi (150 kPa) en frío con una o dos personas y dibujo mínimo 1,0 mm (p. 9-20 y 9-21); ruedas y cojinetes cada 6.000 km o 6 meses (p. 9-5); rotor del sensor de la rueda (p. 6-12): manual del propietario NMAX 155 (B6Y4, 2022: otra versión de la BBE4).
- Aprox.: Dibujo simplificado; las piezas comunes se ven de frente. El segundo collar, el retén y el rodamiento de ese lado, la arandela y la tuerca van detrás.
- Aprox.: Orden del desarme y si el cáliper sale antes: práctica de taller (no hay manual de servicio de la NMAX en la carpeta).
- Aprox.: Torques del eje y de los tornillos del rotor y límites del rin y del eje: sin dato (manual de servicio).
- Aprox.: Fallas, síntomas y decisiones: práctica de taller.

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `yamaha-nmax-155-2022-B6Y4-manual-propietario.pdf` (manual de propietario, sin torques de chasis ni motor; 112 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 12 (impresa 1-5, 3 piezas), 44 (impresa 6-12, 3 piezas), 89 (impresa 9-28, 3 piezas), 102 (impresa 10-2, 2 piezas), 105 (impresa 11-1, 2 piezas), 109 (impresa 13-1, 3 piezas)
  claves buscadas: arandela, collares, delantera, llanta, retenes, rodamientos, rotor, rueda, separador, tornillos, tuerca, válvula · para más: `buscar_manual.py nmax-bbe4 "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Torques de la tuerca del eje y de los tornillos del rotor; límites de descentramiento del rin y de flexión del eje: no hay manual de servicio de la NMAX.
- Confirmar en el manual de servicio si la rueda sale con el cáliper puesto (aquí se suelta por precaución).
- La llanta no tiene tarea en garaje/intervalos/yamaha_nmax_155.json (se usa el manual del propietario).
