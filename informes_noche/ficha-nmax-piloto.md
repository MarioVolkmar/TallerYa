# Ficha mecánica piloto: Yamaha NMAX 155

Aproximada. Pares, límites, valores eléctricos y códigos vienen del manual de servicio de la versión BBD (Indonesia, 2022), no de la BBE que se vende en Colombia. Intervalos, presiones y aceites salen del propietario colombiano 2024. Confirmar ante cualquier diferencia física.

Páginas = página del PDF (entre paréntesis, la impresa). Sale de `garaje/fichas_manual/yamaha_nmax_155.json`.

## Propuesta: dónde guardarlas y cómo conectarlas

**Guardar:** un JSON por línea en `garaje/fichas_manual/<marca>_<linea>.json` (mismo slug que intervalos y fallas), en el repo: son datos redactados por TallerYa. Los PDF siguen solo en el equipo. Un cargador `garaje/fichas_manual.py` con validación y prueba, como `fallas.py`.

**Conectar, en este orden:**
1. **Fichas de piezas del despiece:** bloque «Datos de taller» (límite, par, fluido) en la ficha de la pieza. Cada dato lleva las piezas del catálogo a las que aplica (p. ej. `DISK, BRAKE` + delantero).
2. **«Si falla» / «Cómo revisarla»:** añadir la medida concreta («se cambia por debajo de 3,5 mm»).
3. **Diagnóstico guiado:** cada resultado muestra «Qué debe medir el taller», y eso viaja en la ficha que se le envía al taller. Los árboles de la ficha completan causas y pruebas.
4. **Intervalos:** no se tocan; mandan los de `garaje/intervalos/`, que salen del manual de Colombia.

**Quién ve qué (por decidir):** límites, fluidos y presiones para todos; pares de apriete solo para taller y mecánico, para no invitar a apretar sin torquímetro. Al público se le cita «manual de servicio Yamaha 2022 (Indonesia), aproximado».


## Torques (59)

| Sistema | Unión | N·m | Nota | Pág. | Fuente |
|---|---|---|---|---|---|
| motor | Tornillo A de drenaje de aceite (M12) | 20 | Empaque nuevo | 88 (10-15) | propietario |
| motor | Tornillo B / tapa del colador de aceite (M30) | 32 | El manual de servicio 2022 pide 20 N·m (p. 33). Usar el dato colombiano; O-ring bien asentado | 88 (10-15) | propietario |
| motor | Bujía | 13 |  | 86 (10-13) | propietario |
| motor | Tornillo de revisión de presión de aceite (M6) | 7 |  | 33 (2-10) | servicio |
| motor | Tuercas de culata (M8, x4) | 24 | Lubricadas (símbolo de aceite con molibdeno); apretar en cruz según el orden de la p. 34 | 33 (2-10) | servicio |
| motor | Tornillos laterales de culata (M6, x2) | 10 |  | 33 (2-10) | servicio |
| motor | Tapa de válvulas (M6, x4) | 10 |  | 33 (2-10) | servicio |
| motor | Contratuerca del ajustador de válvulas | 7 |  | 33 (2-10) | servicio |
| motor | Piñón del árbol de levas | 30 |  | 33 (2-10) | servicio |
| motor | Tensor de la cadenilla | 10 | Con sellante Yamaha bond 1215 | 33 (2-10) | servicio |
| motor | Tuerca del volante del arranque-generador | 70 |  | 33 (2-10) | servicio |
| motor | Tornillos del estator del arranque-generador | 10 | Con fijador de roscas (tipo Loctite) | 33 (2-10) | servicio |
| motor | Cárter (M6, x11) | 10 |  | 33 (2-10) | servicio |
| motor | Tuerca del soporte del motor | 52 |  | 35 (2-12) | servicio |
| motor | Tuercas de anclaje del motor delanteras | 50 |  | 35 (2-12) | servicio |
| motor | Tuercas de anclaje del motor traseras | 28 |  | 35 (2-12) | servicio |
| cvt | Tuerca de la polea primaria fija | 76 |  | 34 (2-11) | servicio |
| cvt | Tuerca de la campana del clutch | 45 |  | 34 (2-11) | servicio |
| cvt | Tuerca de la polea secundaria | 55 | Lado cónico de la tuerca hacia el portazapatas (p. 236) | 34 (2-11) | servicio |
| cvt | Tapa de la caja CVT (M6, x10) | 10 |  | 33 (2-10) | servicio |
| cvt | Tapa del filtro de la caja CVT | 7 |  | 34 (2-11) | servicio |
| transmision | Tornillo de drenaje de la transmisión final | 20 | Empaque nuevo | 90 (10-17) | propietario |
| transmision | Tapa de la caja de transmisión (M8, x6) | 20 |  | 33 (2-10) | servicio |
| escape | Tuercas del exhosto en la culata | 20 | Empaque nuevo si hay fuga | 33 (2-10) | servicio |
| escape | Tornillos de fijación del mofle (M10) | 53 |  | 33 (2-10) | servicio |
| combustible | Inyector | 10 |  | 33 (2-10) | servicio |
| combustible | Múltiple de admisión | 10 |  | 33 (2-10) | servicio |
| combustible | Tanque de gasolina | 9 |  | 36 (2-13) | servicio |
| refrigeracion | Sensor de temperatura del refrigerante | 15 |  | 33 (2-10) | servicio |
| refrigeracion | Drenaje de refrigerante en el cilindro | 10 | Arandela de cobre nueva | 92 (3-22) | servicio |
| refrigeracion | Drenaje de refrigerante en el radiador (M12) | 1 | Par muy bajo; O-ring nuevo | 92 (3-22) | servicio |
| refrigeracion | Tornillo de purga de aire | 10 |  | 92 (3-22) | servicio |
| refrigeracion | Bomba de agua | 10 |  | 33 (2-10) | servicio |
| refrigeracion | Termostato | 9 |  | 33 (2-10) | servicio |
| freno_del | Tornillos del cáliper delantero | 35 |  | 35 (2-12) | servicio |
| freno_del | Banjo de manguera en el cáliper delantero | 29 |  | 35 (2-12) | servicio |
| freno_del | Banjo de manguera en la bomba delantera | 29 |  | 35 (2-12) | servicio |
| freno_del | Abrazadera de la bomba delantera | 16 |  | 35 (2-12) | servicio |
| freno_del | Disco delantero | 23 | Con fijador de roscas (tipo Loctite) | 35 (2-12) | servicio |
| freno_del | Purgador de cáliper (ambos frenos) | 6 |  | 35 (2-12) | servicio |
| freno_del | Sensor de rueda delantera (ABS) | 7 |  | 35 (2-12) | servicio |
| freno_del | Aro sensor ABS delantero | 8 | Con fijador de roscas (tipo Loctite) | 35 (2-12) | servicio |
| freno_tras | Tornillos del cáliper trasero | 35 |  | 35 (2-12) | servicio |
| freno_tras | Banjo de manguera en el cáliper trasero | 29 |  | 153 (4-54) | servicio |
| freno_tras | Banjo de manguera en la bomba trasera | 29 |  | 35 (2-12) | servicio |
| freno_tras | Abrazadera de la bomba trasera | 16 |  | 35 (2-12) | servicio |
| freno_tras | Disco trasero | 23 | Con fijador de roscas (tipo Loctite) | 35 (2-12) | servicio |
| llanta_del | Tuerca del eje delantero | 26 |  | 35 (2-12) | servicio |
| llanta_tras | Tuerca del eje trasero | 125 |  | 35 (2-12) | servicio |
| suspension_del | Varilla amortiguadora de la barra | 23 | Con fijador de roscas (tipo Loctite) | 35 (2-12) | servicio |
| suspension_del | Prisioneros de las barras en la T inferior (M10, x4) | 53 |  | 35 (2-12) | servicio |
| suspension_tras | Amortiguador, tuerca M10 | 21 |  | 35 (2-12) | servicio |
| suspension_tras | Amortiguador, tornillo M8 | 21 | El manual se contradice: la tabla dice 21 N·m y el procedimiento (p. 188) dice 27 N·m. Confirmar antes de apretar | 35 (2-12) | servicio |
| suspension_tras | Tornillos del basculante | 57 | Apretar primero la tuerca del eje trasero y después estos | 188 (4-89) | servicio |
| direccion | Tuerca de anillo inferior, apriete inicial | 38 | Luego aflojar 1/4 de vuelta | 36 (2-13) | servicio |
| direccion | Tuerca de anillo inferior, apriete final | 17 |  | 36 (2-13) | servicio |
| direccion | Tuerca de anillo superior | 75 | Sujetando las dos de abajo, con la arandela de seguridad | 36 (2-13) | servicio |
| direccion | Tuerca del soporte del manubrio | 53 |  | 35 (2-12) | servicio |
| chasis | Tuerca de la pata lateral | 32 |  | 36 (2-13) | servicio |

## Holguras y valores (29)

| Qué | Valor | Unidad | Pág. |
|---|---|---|---|
| Válvula de admisión, en frío | 0,10–0,14 | mm | 26 (2-3) |
| Válvula de escape, en frío | 0,21–0,25 | mm | 26 (2-3) |
| Electrodos de bujía NGK CPR8EA-9 | 0,8–0,9 | mm | 86 (10-13) |
| Juego libre del acelerador | 3,0–5,0 | mm | 95 (10-22) |
| juego libre de las maniguetas de freno (en la punta) | 0 | mm | 99 (10-26) |
| Ralentí | 1500–1700 | rpm | 28 (2-5) |
| CO en ralentí, refrigerante a 85 °C | 0,0–1,0 | % | 28 (2-5) |
| Compresión (a 1050 rpm) | 1783–2296 | kPa (254–327 psi) | 194 (5-2) |
| Presión de gasolina en ralentí | 220–300 | kPa (32–44 psi) | 28 (2-5) |
| Presión de llanta delantera en frío (1 o 2 personas) | 150 (22) | kPa (psi) | 96 (10-23) |
| Presión de llanta trasera en frío (1 o 2 personas) | 250 (36) | kPa (psi) | 96 (10-23) |
| Distancia sensor ABS delantero al aro | 0,65–1,66 | mm | 127 (4-28) |
| Distancia aro sensor trasero al basculante (al cambiar rodamientos o aro) | 18,92–19,60 | mm | 188 (4-89) |
| Entrada del clutch | 2200–2600 | rpm | 27 (2-4) |
| Clutch a punto fijo (stall) | 4700–5300 | rpm | 27 (2-4) |
| Voltaje de carga regulado | 14,3–14,7 | V | 31 (2-8) |
| Resistencia del estator (entre fases) | 0,048–0,072 | Ω | 31 (2-8) |
| Bobina de encendido, primario | 2,16–2,64 | Ω | 31 (2-8) |
| Bobina de encendido, secundario | 8,64–12,96 | kΩ | 31 (2-8) |
| Capuchón de bujía | 3,75–6,25 | kΩ | 31 (2-8) |
| Chispa mínima con probador | 6,0 | mm | 325 (8-40) |
| Inyector | 12,2 | Ω | 27 (2-4) |
| Solenoide VVA a 20 °C | 1,8–2,2 | Ω | 327 (8-42) |
| Sensor de temperatura del refrigerante a 20 °C / 100 °C | 2513–2777 / 210–221 | Ω | 27 (2-4) |
| Sensor de temperatura del aire a 0 °C | 5700–6300 | Ω | 27 (2-4) |
| Flotador de gasolina, lleno / vacío | 10–14 / 267–273 | Ω | 31 (2-8) |
| Batería de la llave inteligente (CR2032) | 2,7–3,2 | V | 328 (8-43) |
| Termostato: empieza a abrir / abre del todo | 74–78 / 90 | °C | 25 (2-2) |
| Tapa del radiador, presión de apertura | 108–137 | kPa | 25 (2-2) |

## Fluidos (8)

| Qué | Especificación | Cantidad | Pág. |
|---|---|---|---|
| Aceite de motor | SAE 10W-40, API SG o superior, JASO MA o MB | 0,90 L en cambio; 1,00 L con motor desarmado (dato de servicio, p. 25) | 123 (12-1) |
| Aceite de transmisión final | SAE 10W-30 API SE o superior, o de engranajes SAE 85W GL-3 (Colombia). Servicio 2022: aceite de motor 10W-40 SG | 0,10 L; 0,11 L desarmada (p. 25) | 123 (12-1) |
| Refrigerante | Anticongelante de etilenglicol para motores de aluminio, mezcla 1:1 con agua (mezcla: p. 92 del de servicio) | Radiador y conductos 0,46 L; depósito 0,13 L | 123 (12-1) |
| Líquido de frenos (delantero y trasero) | DOT 4 | Hasta el nivel | 100 (10-27) |
| Aceite de barras | Yamaha Suspension Oil G10 | 89 cm³ por barra; nivel 77 mm | 30 (2-7) |
| Gasolina | Sin plomo, 90 RON; admite E10 | Tanque 7,1 L (reserva 1,7 L) | 123 (12-1) |
| Aceite del filtro de la caja CVT | Aceite para filtros de espuma (Colombia). El de servicio indica aceite de motor (p. 80) | Húmedo, sin gotear | 95 (10-22) |
| Grasa de la polea secundaria | Shell Dolium R; que no toque la correa ni la cara interna de la polea | Poca | 235 (5-43) |

## Límites de desgaste (30)

| Sistema | Pieza | Nuevo | Límite | Pág. |
|---|---|---|---|---|
| cvt | Correa: ancho mínimo |  | 21,6 mm | 27 (2-4) |
| cvt | Rodillos (pesas): diámetro mínimo |  | 19,5 mm | 27 (2-4) |
| cvt | Zapatas del clutch: espesor mínimo (se cambian con sus resortes, en juego) |  | 2,1 mm | 27 (2-4) |
| cvt | Campana del clutch: diámetro interior máximo |  | 125,5 mm | 27 (2-4) |
| cvt | Resorte de la polea secundaria: largo libre mínimo |  | 104,7 mm | 27 (2-4) |
| freno_del | Disco: espesor mínimo |  | 3,5 mm | 29 (2-6) |
| freno_del | Disco: alabeo máximo |  | 0,15 mm | 29 (2-6) |
| freno_del | Pastillas: espesor mínimo |  | 0,8 mm | 29 (2-6) |
| freno_tras | Disco: espesor mínimo |  | 4,0 mm | 30 (2-7) |
| freno_tras | Disco: alabeo máximo |  | 0,15 mm | 30 (2-7) |
| freno_tras | Pastillas: espesor mínimo |  | 0,8 mm | 30 (2-7) |
| ruedas | Labrado mínimo |  | 1,0 mm | 97 (10-24) |
| ruedas | Rin: descentramiento radial y lateral máximo |  | 1,0 mm | 29 (2-6) |
| ruedas | Eje: torcedura máxima |  | 0,25 mm | 29 (2-6) |
| suspension_del | Resorte de barra: largo libre mínimo |  | 235,6 mm | 30 (2-7) |
| suspension_del | Barra interna: torcedura máxima |  | 0,2 mm | 30 (2-7) |
| motor | Culata: alabeo máximo |  | 0,05 mm | 26 (2-3) |
| motor | Leva de admisión: altura mínima (baja / alta) |  | 32,111 / 32,487 mm | 26 (2-3) |
| motor | Leva de escape: altura mínima |  | 29,320 mm | 26 (2-3) |
| motor | Balancín: diámetro interior máximo |  | 10,015 mm | 26 (2-3) |
| motor | Eje de balancín: diámetro mínimo |  | 9,935 mm | 26 (2-3) |
| motor | Vástago de válvula mínimo (adm / esc) |  | 4,945 / 4,930 mm | 26 (2-3) |
| motor | Holgura vástago-guía máxima (adm / esc) |  | 0,080 / 0,100 mm | 26 (2-3) |
| motor | Ancho de asiento de válvula máximo (adm / esc) |  | 1,3 / 1,7 mm | 26 (2-3) |
| motor | Resorte de válvula: largo libre mínimo |  | 32,10 mm | 26 (2-3) |
| motor | Cilindro: diámetro máximo | 58,000–58,010 mm | 58,060 mm | 26 (2-3) |
| motor | Holgura pistón-cilindro |  | 0,015–0,048 mm (montaje) | 26 (2-3) |
| motor | Anillo superior / segundo: luz entre puntas máxima |  | 0,50 / 0,85 mm | 27 (2-4) |
| motor | Anillos: holgura lateral máxima |  | 0,115 mm | 27 (2-4) |
| motor | Cigüeñal: descentramiento máximo |  | 0,030 mm | 27 (2-4) |

## Árbol de fallas (13)

| Síntoma | Urgencia | Causas → cómo comprobar | Pág. |
|---|---|---|---|
| No prende el motor (revisión básica) | pronto | Sin gasolina → Ver nivel del tanque<br>Batería descargada o bornes flojos → El arranque gira lento: revisar bornes y cargar<br>Bujía mojada, sucia o mal calibrada → Sacarla, secar, calibrar a 0,8–0,9 mm o cambiar<br>Falta de compresión → Medir compresión si hay gasolina, batería y chispa | 114 (10-41) |
| El arranque no gira | pronto | Fusible quemado (principal, encendido, inyección, señales) → Continuidad de cada fusible<br>Batería baja o bornes sucios → Voltaje; limpiar y cargar (cargar si <12,4 V)<br>Arranque-generador dañado → Resistencia entre fases 0,048–0,072 Ω<br>Relé principal o relé de carga/arranque → Probar con 12 V y multímetro<br>Suiche principal, pata lateral, botón de arranque o sensores de freno → Continuidad de cada interruptor<br>Cableado o módulo SGCU → Continuidad del ramal; descartado todo, arranque-generador o SGCU | 293-294 (8-8 a 8-9) |
| Sin chispa o chispa intermitente | pronto | Fusible principal o de encendido → Continuidad<br>Batería → Voltaje y bornes<br>Bujía → Estado y calibración<br>Capuchón de bujía → Resistencia 3,75–6,25 kΩ; probador de chispa mínimo 6 mm<br>Bobina → Primario 2,16–2,64 Ω; secundario 8,64–12,96 kΩ<br>Suiche principal o sensor de pata lateral → Continuidad<br>Cableado o SGCU → Revisar al final | 288-289 (8-3 a 8-4) |
| La batería no carga | pronto | Fusible principal o de encendido → Continuidad<br>Batería defectuosa → Voltaje y prueba de carga<br>Estator del arranque-generador → 0,048–0,072 Ω; cargando debe dar 14,3–14,7 V<br>Relé principal o de carga/arranque → Probar relés<br>Suiche principal o cableado → Continuidad | 304-305 (8-19 a 8-20) |
| No funciona la bomba de gasolina | pronto | ⚠ Gasolina a presión: sin chispas ni llama cerca. Mejor en el taller.<br>Fusible principal, encendido o inyección → Continuidad<br>Batería o suiche principal → Voltaje y continuidad<br>Bomba de gasolina → Presión en ralentí 220–300 kPa<br>Cableado o SGCU → Continuidad | 318 (8-33) |
| Baja potencia o compresión baja | pronto | Válvulas sin holgura o desajustadas → Medir en frío antes de la compresión<br>Anillos gastados → Con una cucharadita de aceite en el cilindro la compresión sube<br>Válvulas, empaque de culata o pistón → Si con aceite no cambia<br>Carbón (compresión por encima del rango) → Revisar culata, válvulas y cabeza del pistón | 194-195 (5-2 a 5-3) |
| Recalentamiento | parar | ⚠ No la ruedes y no abras la tapa del radiador en caliente: el refrigerante sale a presión y quema.<br>Nivel bajo de refrigerante → Con motor frío revisar depósito y radiador<br>Fuga del sistema → Mangueras, radiador, termostato y bomba de agua; prueba de fugas a 137 kPa (p. 25)<br>Sigue caliente con nivel correcto y sin fugas → Diagnóstico en taller: termostato, ventilador, bomba de agua | 115 (10-42) |
| Ralentí alto o inestable | pronto | Cuerpo de aceleración o ISC sucio → Valor aprendido ISC 02 con el diagnosticador (código 67): limpiar<br>Entrada de aire o problema de admisión → Valor 00 o 01: revisar admisión, múltiple y mangueras<br>Guayas de acelerador mal ajustadas → Juego libre 3–5 mm | 77 (3-7) |
| No encienden las luces (farola, stop, posición o tablero) | pronto | Bombillo o portabombillo (donde aplique) → Inspeccionar<br>Fusible principal, encendido o farola → Continuidad<br>Batería o suiche principal → Voltaje y continuidad<br>Suiche de cambio de luces → Continuidad; se cambia el mando izquierdo | 308-309 (8-23 a 8-24) |
| No pita, no prende el stop o no titilan las direccionales | pronto | Fusible de señales, principal o ABS → Continuidad<br>Interruptor de pito o direccionales → Continuidad; se cambia el mando izquierdo<br>Interruptor de stop delantero o trasero → Continuidad<br>Bombillo de direccional → Revisar bombillo y base | 312-314 (8-27 a 8-29) |
| No marca velocidad, ni avisos de aceite/correa o consumo | pronto | Sensor de rueda delantera → Revisar sensor y aro<br>Cableado SGCU-tablero → Continuidad | 315 (8-30) |
| Se enciende el testigo ABS | pronto | ⚠ El freno normal sigue, pero sin antibloqueo: frena con cuidado y llévala al taller.<br>Sensor o aro de rueda sucio o mal montado → Leer códigos con el diagnosticador Yamaha y limpiar/revisar<br>Fusibles ABS → Motor 30 A, solenoide 15 A, control 2 A<br>Unidad hidráulica o cableado → Según el código; al terminar borrar códigos y hacer prueba final | 352-354 (9-19 a 9-21) |
| La llave inteligente no enciende la moto | seguir | Pila de la llave → CR2032, 2,7–3,2 V<br>Fusibles principal, respaldo, encendido o llave → Continuidad<br>Batería de la moto → Voltaje<br>Interferencia o llave no registrada → Mover la moto y probar otra llave registrada<br>Suiche principal o su solenoide → Continuidad | 358-359 (9-25 a 9-26) |

## Códigos de autodiagnóstico (30)

| Código | Parte | Qué revisar | Pág. |
|---|---|---|---|
| P0030 | Calefactor del sensor de oxígeno | Acople, cableado, sensor O2, SGCU | 373 (9-40) |
| P00D1 / P2195 | Sensor de oxígeno sin señal o abierto | Montaje, acople, cableado, sensor | 373 (9-40), 381 (9-48) |
| P0132 | Sensor de oxígeno en corto a positivo | Montaje, acople, cableado, sensor | 377 (9-44) |
| P0106 | Sensor de presión de admisión tapado o flojo | Cuerpo de aceleración bien instalado, orificio del sensor | 374 (9-41) |
| P0107 / P0108 | Sensor de presión de admisión (bajo / alto voltaje) | Acople, cableado, sensor | 374 (9-41) |
| P0112 / P0113 | Sensor de temperatura del aire | Acople, cableado, montaje, sensor | 375 (9-42) |
| P0117 / P0118 | Sensor de temperatura del refrigerante | Acople, cableado, sensor | 376 (9-43) |
| P0122 / P0123 | Sensor de posición del acelerador | Acople, cableado, montaje, sensor | 377 (9-44) |
| P0201 | Inyector (la moto no prende o se apaga) | Acople, cableado, inyector 12,2 Ω | 378 (9-45) |
| P0335 | Sensor de posición del cigüeñal (no prende) | Acople, cableado, sensor, rotor | 378 (9-45) |
| P0351 | Primario de la bobina | Acople, cableado, bobina | 378 (9-45) |
| P0500 | Sensor de rueda delantera | Cableado sensor-ABS-SGCU, sensor | 379 (9-46) |
| P0507 | Ralentí alto, ISC pegado abierto | Entradas de aire, guayas, mariposa, ISC, sensor de rueda | 379 (9-46) |
| P0511 | Válvula ISC no opera | Acople, cableado, motor paso a paso | 379 (9-46) |
| P0560 / P0563 | Voltaje de carga bajo / alto | Batería, regulador y su cableado | 380 (9-47) |
| P0601 / P062F | Memoria del SGCU | Cambiar SGCU si persiste | 380 (9-47) |
| P1602 | Alimentación de respaldo del SGCU | Cables de batería, suiche principal-SGCU | 381 (9-48) |
| P2158 | Sensor de rueda trasera (sin control de tracción) | Cableado sensor-ABS-SGCU, sensor | 381 (9-48) |
| P2645 | Solenoide VVA (pierde torque arriba) | Acople, cableado, solenoide 1,8–2,2 Ω | 382 (9-49) |
| Er-1 a Er-4 | Comunicación SGCU-tablero | Cableado, acople, tablero, SGCU | 382 (9-49)-383 (9-50) |
| ABS 11/25, 13/26, 15, 17/45, 43, 63 | Sensor de rueda delantera | Suciedad, montaje de rueda y aro, sensor, cableado | 384 (9-51)-388 (9-55) |
| ABS 12, 14/27, 16, 18/46, 44, 64 | Sensor de rueda trasera | Suciedad, montaje de rueda y aro, sensor, cableado | 384 (9-51)-388 (9-55) |
| ABS 24 | Señal de luz de stop | Stop, interruptores de freno, cableado | 386 (9-53) |
| ABS 31, 33, 53, 54 | Alimentación de la unidad ABS | Fusibles ABS, batería, carga, acople, cableado | 386 (9-53)-388 (9-55) |
| ABS 21, 32, 34, 55, 56 | Falla interna de la unidad hidráulica | Cambiar unidad ABS tras confirmar | 385 (9-52)-388 (9-55) |
| ABS 41, 42/47 | Rueda que no responde al ABS | Freno pegado, giro libre de la rueda, montaje del sensor | 387 (9-54) |
| ABS 51, 52 | Sobrevoltaje | Batería, bornes y sistema de carga | 387 (9-54) |
| Evento 240 / 241 | Corrección de mezcla al límite (puede ser normal) | Cableado O2, presión de gasolina, inyector | 392 (9-59) |
| Evento 242 / 243 | ISC al límite (ralentí bajo / alto) | Cuerpo de aceleración sucio, guayas, bujía, batería | 393 (9-60) |
| Evento 244 / 245 | Arranque difícil / apagones | Gasolina, bujía, batería, guayas, inyección | 393 (9-60) |

## Revisiones periódicas (41)

| Qué | Acción | km | Meses | Pág. |
|---|---|---|---|---|
| Aceite de motor | Cambiar cuando titile OIL: a 1.000, 3.000 y luego cada 4.000 km | 4000 |  | 79 (10-6), 48 |
| Nivel de aceite de motor y fugas | Revisar | 4000 | 12 | 79 (10-6) |
| Colador de aceite | Limpiar (1.000 km y revisión anual) |  | 12 | 80 (10-7) |
| Aceite de transmisión final | Cambiar (primero a 1.000 km) | 12000 |  | 80 (10-7) |
| Caja de transmisión final | Revisar fugas | 4000 |  | 80 (10-7) |
| Bujía | Limpiar y calibrar | 4000 |  | 76 (10-3) |
| Bujía | Cambiar | 8000 |  | 76 (10-3) |
| Válvulas | Revisar holgura y ajustar en frío | 8000 |  | 76 (10-3) |
| Mangueras de gasolina | Revisar grietas y daños | 4000 | 12 | 76 (10-3) |
| Filtro de gasolina | Revisar y cambiar si hace falta | 12000 |  | 76 (10-3) |
| Ralentí | Revisar | 4000 | 12 | 77 (10-4) |
| Exhosto | Revisar fugas, apretar, cambiar empaques | 4000 | 12 | 77 (10-4) |
| Diagnóstico | Leer códigos y prueba dinámica | 4000 | 12 | 77 (10-4) |
| Filtro de aire | Cambiar (papel aceitado, no soplar); antes si hay polvo o agua | 16000 |  | 77 (10-4) |
| Manguera de purga del filtro de aire | Limpiar | 4000 |  | 77 (10-4) |
| Filtro de la caja CVT | Limpiar, cambiar si está dañado | 4000 |  | 77 (10-4) |
| Batería | Medir voltaje; cargar si <12,4 V (el manual pide revisar cada 3 meses, p. 82) | 4000 | 3 | 77 (10-4) |
| Freno delantero | Funcionamiento, nivel, fugas y pastillas | 4000 | 12 | 77 (10-4) |
| Freno trasero | Funcionamiento, nivel, fugas y pastillas | 4000 | 12 | 78 (10-5) |
| Mangueras de freno | Revisar | 4000 | 12 | 78 (10-5) |
| Mangueras de freno | Cambiar |  | 48 | 78 (10-5) |
| Líquido de frenos y cauchos de bombas y cálipers | Cambiar |  | 24 | 81 (10-8) |
| Rines | Revisar descentramiento y daños | 4000 |  | 78 (10-5) |
| Llantas | Labrado, daños y presión | 4000 | 12 | 78 (10-5) |
| Rodamientos de rueda | Revisar juego | 4000 |  | 78 (10-5) |
| Dirección | Revisar juego o dureza | 4000 |  | 79 (10-6) |
| Dirección | Engrasar rodamientos | 24000 |  | 79 (10-6) |
| Tornillería de chasis | Revisar apriete | 4000 | 12 | 79 (10-6) |
| Ejes de las maniguetas | Lubricar con silicona | 4000 | 12 | 79 (10-6) |
| Patas central y lateral y sensor | Revisar y lubricar | 4000 | 12 | 79 (10-6) |
| Horquilla | Funcionamiento y fugas | 4000 |  | 79 (10-6) |
| Amortiguadores | Funcionamiento y fugas | 4000 |  | 79 (10-6) |
| Sistema de refrigeración | Nivel y fugas | 4000 | 12 | 80 (10-7) |
| Refrigerante | Cambiar |  | 36 | 80 (10-7) |
| Correa CVT | Revisar desgaste (primero a 8.000 km, luego cada 4.000) | 4000 |  | 81 (10-8) |
| Correa CVT | Cambiar (testigo V-BELT) | 25000 |  | 80 (10-7) |
| Polea secundaria | Lubricar | 12000 |  | 80 (10-7) |
| Interruptores de freno | Revisar | 4000 | 12 | 80 (10-7) |
| Guayas y partes móviles | Lubricar | 4000 | 12 | 80 (10-7) |
| Puño y guaya del acelerador | Juego libre y lubricación | 4000 | 12 | 80 (10-7) |
| Luces, testigos e interruptores | Revisar y graduar farola | 4000 | 12 | 80 (10-7) |

## Diferencias entre manuales

- Aceite de motor (testigo OIL): Colombia 1.000, 3.000 y luego cada 4.000 km; servicio 1.000, 6.000 y luego cada 6.000 km (p. 12).
- Tabla general: Colombia cada 4.000 km; servicio Indonesia cada 6.000 km.
- Válvulas: 8.000 km (Colombia) frente a 6.000 km (servicio).
- Bujía: cambio a 8.000 km (Colombia) frente a 12.000 km (servicio).
- Filtro de aire: 16.000 km frente a 18.000 km.
- Tapa del colador de aceite: 32 N·m (Colombia) frente a 20 N·m (servicio).
- Transmisión final: 10W-30 SE o 85W GL-3 (Colombia) frente a 10W-40 SG (servicio).
- Aceite del filtro CVT: aceite para filtro de espuma frente a aceite de motor.
- Batería: YTZ6V 12 V 5 Ah (Colombia) frente a YTZ7V 6 Ah (servicio).
- Llantas originales: IRC SS-570F/SS-560R (Colombia) frente a Dunlop Scoot Smart L (servicio).
- Carga máxima: 166 kg (Colombia) frente a 167 kg (servicio).
- Servicio se contradice en el tornillo M8 del amortiguador trasero: 21 N·m (p. 35) frente a 27 N·m (p. 188).
- El manual de servicio trae Stop & Start; el propietario colombiano no lo menciona, así que sus dos árboles de falla se quitaron.
