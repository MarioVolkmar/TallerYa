<!-- json 09f031be9b18 -->
# Revisión rápida · ns200-clutch

Clutch · Pulsar NS 200 · catálogo ns200 fig. 17 · página `motor/ns200-clutch.html` · hermana `apache-clutch` (lo heredado sin cambio ya se revisó allá y va resumido)

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 1 avisos.
  - aviso: armado transparente: 6·6 y 10·10 muy juntos (7.9 px de radio); solo se ven al tocar la pieza
- Medición: Bloqueantes: ninguno · Medible APRUEBA · Notas estimadas (criterios medibles): 6: 5 · 8: 5.0 · 9: 4.3 · 10: 5.0 · 11: 4.7 · 12: 4.8  → promedio 4.8

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 Clutch Completo ×1 · 2 Buje de la campana ×1 · 3 Campana con corona ×1 · 4 Arandela de la corona ×1 · 5 Placa de presión ×1 · 6 Discos de fricción ×4 · 6A Discos de fricción (tipo B) ×2 · 7 Discos separadores ×5 · 8 Manzana del clutch ×1 · 9 Resortes del clutch ×4 · 10 Placa de los resortes ×1 · 11 Tornillos de los resortes ×4 · 12 Arandela de la tuerca ×1 · 13 Tuerca de la manzana ×1 · 14 Balinera de la placa de los resortes ×1 · 15 Piñón primario ×1

## Grupos (nombre (id); tornillería aparte)
- **Resortes, placa y balinera** [resortes]: Placa de los resortes (10), Resortes del clutch (9), Balinera de la placa de los resortes (14) · Tornillos de los resortes (11)
- **Manzana, discos y placa de presión** [discos]: Manzana del clutch (8), Discos de fricción (6), Discos de fricción (tipo B) (6A), Discos separadores (7), Placa de presión (5) · Tuerca y arandela de la manzana (13, 12)
- **Campana del clutch** [campana]: Campana con corona (3), Buje de la campana (2) · Arandela de la corona (4)
- **Piñón primario (cigüeñal)** [pinon]: Piñón primario (15)

## Desarme
1. Tapa y resortes. Suelta el cable del brazo; en frío, drena el aceite y quita la tapa. Afloja los cuatro tornillos (11) en cruz, media vuelta cada uno, y saca la placa (10) con su balinera (14) y luego los resortes (9). Al armar: en cruz y parejo.
2. (heredado)
3. Manzana y discos. Fotografía el orden y saca la manzana (8), los discos de fricción (6) (en las puntas van los dos del otro tipo (6A)), los separadores (7) y la placa de presión (5). Al armar: discos remojados en aceite del motor.
4. Campana. Saca la arandela (4) del fondo y luego la campana (3) con su buje (2). Revisa las ventanas y los dientes de la corona: si las ventanas tienen escalones, los discos se traban.
5. Piñón primario. Va en el cigüeñal y mueve la corona de la campana. Para sacarlo hay que trabar el cigüeñal: trabajo de taller. Se cambia junto con la corona: el catálogo los vende como kit (ref. 3).

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **2 · Buje de la campana** · cambia · taller · Buje Corona Clutch · 1 pieza · aprox.: porque, cuando
  - que: El buje que va en el eje de la caja, dentro de la campana (3). Hay dos versiones, sin y con buje bimetálico (de dos metales): si pones el kit corona-piñón con buje bimetálico, cambia también este buje por el suyo (nota del catálogo).
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 3 · efectos: 0
- **3 · Campana con corona** · reutiliza · taller · Kit Corona y Piñon primario · 1 pieza · también en el kit ref. 1 (Clutch completo, DT551400 sin buje bimetálico o DT551409 con él) · aprox.: porque, cuando
  - que: La canasta donde entran las orejas de los discos de fricción (6) (también los del otro tipo (6A)), con la corona dentada atrás. El catálogo la vende en kit con el piñón primario (15) (ref. 3) y también viene en el clutch completo (ref. 1).
  - sirve: (heredado)
  - porque: Si las ventanas no tienen escalones, se vuelve a poner; con escalones hondos, va nueva: se vende en kit con el piñón primario (ref. 3).
  - cuando: (heredado)
  - fallas: (heredado); golpe: Dientes de la corona picados por aceite viejo o por soltar el clutch de golpe.
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 2, 6, 6A · efectos: 0
- **4 · Arandela de la corona** · reutiliza · taller · Arandela Corona Clutch · 1 pieza · también en el kit ref. 1 (Clutch completo, DT551400 sin buje bimetálico o DT551409 con él) · aprox.: porque, cuando
  - que: La arandela que va en el eje de la caja, delante de la campana (3), entre ella y la placa de presión (5), como la dibuja el plano.
  - sirve: Hace de tope entre la campana y la placa de presión, que giran a distinta velocidad con la palanca apretada.
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado)
  - arrastra: — falta
  - conecta: 3 · efectos: 0
- **5 · Placa de presión** · reutiliza · taller · Porta Resortes Clutch · 1 pieza · también en el kit ref. 1 (Clutch completo, DT551400 sin buje bimetálico o DT551409 con él) · aprox.: porque, cuando
  - que: La placa de adentro, con cuatro torres que pasan por la manzana (8) y por dentro de los resortes (9); en ellas enroscan los tornillos (11).
  - sirve: Aprieta los discos contra la manzana con la fuerza de los resortes; al apretar la palanca se aleja y los suelta.
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); desgaste: La cara que toca los discos se marca o queda dispareja.
  - sintomas: (heredado); Agarra disparejo.; Ruido o vibración al soltar la palanca.
  - arrastra: (heredado)
  - conecta: 8, 9, 11, 6 · efectos: 0
- **6 · Discos de fricción** · cambia · taller · Disco Clutch · 4 piezas · también en el kit ref. 1 (Clutch completo, DT551400 sin buje bimetálico o DT551409 con él) · aprox.: porque, cuando
  - que: Los discos con forro y orejas por fuera. Van cuatro de este tipo y, en las dos puntas, los del otro tipo (6A).
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Revísalos cuando el clutch patine con el juego libre bien ajustado; espesor mínimo: manual de servicio.
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 3, 6A, 7 · efectos: 0
- **7 · Discos separadores** · reutiliza · taller · Disco Separador Clutch · 5 piezas · también en el kit ref. 1 (Clutch completo, DT551400 sin buje bimetálico o DT551409 con él) · aprox.: porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado)
  - arrastra: (heredado)
  - conecta: 8, 6, 6A · efectos: 0
- **8 · Manzana del clutch** · reutiliza · taller · Corona Interna Clutch · 1 pieza · también en el kit ref. 1 (Clutch completo, DT551400 sin buje bimetálico o DT551409 con él) · aprox.: porque, cuando
  - que: El cubo con estrías por fuera y por dentro: por fuera engranan los separadores (7) y por dentro el eje de la caja.
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado)
  - arrastra: (heredado)
  - conecta: 7, 5, 13, 12 · efectos: 0
- **9 · Resortes del clutch** · cambia · taller · Resorte Clutch · 4 piezas · también en el kit ref. 1 (Clutch completo, DT551400 sin buje bimetálico o DT551409 con él) · aprox.: porque, cuando
  - que: Los cuatro resortes que van entre la placa de los resortes (10) y la manzana (8); por dentro de cada uno pasa una torre de la placa de presión (5).
  - sirve: (heredado)
  - porque: Si están más cortos que el límite del manual de servicio, van nuevos los cuatro.
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: Patina con discos buenos.; Palanca muy blanda.
  - arrastra: (heredado)
  - conecta: 5, 10, 11 · efectos: 0
- **10 · Placa de los resortes** · reutiliza · taller · Porta Resortes Clutch · 1 pieza · también en el kit ref. 1 (Clutch completo, DT551400 sin buje bimetálico o DT551409 con él) · aprox.: porque, cuando
  - que: La placa de afuera con cuatro orejas: lleva la balinera (14) en el centro y los cuatro tornillos (11).
  - sirve: Recibe el empuje de la varilla del clutch (otra figura) y aleja la placa de presión (5) para soltar los discos.
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado)
  - arrastra: (heredado)
  - conecta: 14, 11, 9 · efectos: 0
- **11 · Tornillos de los resortes** · reutiliza · basico · Tornillo 6x22 · 4 piezas · también en el kit ref. 1 (Clutch completo, DT551400 sin buje bimetálico o DT551409 con él) · aprox.: porque, cuando
  - que: Los cuatro tornillos (6 × 22 en el catálogo) que sujetan la placa de los resortes (10) y comprimen los resortes (9).
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado)
  - arrastra: (heredado)
  - conecta: 10, 9, 5 · efectos: 0
- **12 · Arandela de la tuerca** · reutiliza · taller · Arandela Piñon Primario · 1 pieza · aprox.: porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: Tuerca que se afloja.
  - arrastra: (heredado)
  - conecta: 13, 8 · efectos: 0
- **13 · Tuerca de la manzana** · reutiliza · taller · Tuerca Clutch · 1 pieza · aprox.: porque, cuando
  - que: La tuerca que sujeta la manzana (8) en el eje de la caja.
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado)
  - arrastra: (heredado)
  - conecta: 8, 12 · efectos: 0
- **14 · Balinera de la placa de los resortes** · cambia · taller · Rodamiento Bolas · 1 pieza · aprox.: porque, cuando
  - que: La balinera de bolas que va en el centro de la placa de los resortes (10).
  - sirve: Deja que la placa gire con el clutch mientras la varilla la empuja sin girar.
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado); Palanca áspera.
  - arrastra: Balinera trabada → la punta de la varilla se gasta y el clutch suena al apretar la palanca.
  - conecta: 10 · efectos: 0
- **15 · Piñón primario** · cambia · taller · Piñon Primario · 1 pieza · aprox.: cuando
  - que: El piñón pequeño en la punta derecha del cigüeñal: engrana con la corona de la campana (3) y le pasa el giro del motor.
  - sirve: Mueve la campana, que gira más despacio que el cigüeñal (reducción primaria).
  - porque: Se cambia junto con la corona: el catálogo los vende en kit (ref. 3).
  - cuando: Revísalo cuando abras el clutch: dientes sin picaduras ni brillo dispar.
  - fallas: desgaste: Dientes gastados o picados por aceite viejo o con limalla.; juego: Juego entre piñón y corona por desgaste de los dos.
  - sintomas: Zumbido o chillido que sube con las rpm, aun en neutro.; Golpeteo al acelerar y soltar.
  - arrastra: Piñón gastado → gasta los dientes de la corona de la campana (3) y zumba con las rpm.
  - conecta: 3 · efectos: 0
- **6A · Discos de fricción (tipo B)** · cambia · taller · Disco Clutch · 2 piezas · también en el kit ref. 1 (Clutch completo, DT551400 sin buje bimetálico o DT551409 con él) · aprox.: porque, cuando
  - que: El otro tipo de disco de fricción (código distinto); van dos, uno en cada punta del paquete, como los dibuja el plano.
  - sirve: Trabaja igual que los discos de fricción (6) del otro tipo; en las dos puntas agarra por un lado contra un separador (7) y por el otro contra la placa de presión (5) o la manzana (8).
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado)
  - arrastra: (heredado)
  - conecta: 6, 7, 5, 8 · efectos: 0
- fichas con los textos principales heredados: 7, 12

## Cómo funciona
1. (heredado)
2. 2 · Aprietas la palanca. El cable gira el brazo del clutch en la tapa, la varilla empuja la placa de los resortes y la placa de presión se aleja: los discos se separan y el eje de la caja se queda quieto.
3. (heredado)
4. (heredado)
5. 5 · Palanca suelta y aceleras. Los cuatro resortes aprietan los discos y todo gira junto. Si los discos están gastados o los resortes cansados, el motor sube de vueltas y la moto no avanza igual: el clutch patina.

## Si falla
- **Cable sin juego libre**: Placa de los resortes: El cable queda tenso: la varilla empuja la placa de los resortes todo el tiempo. → Placa de presión: La placa de presión no aprieta del todo. → Discos de fricción: Los discos patinan, se calientan y se queman. → Discos separadores: Los separadores se azulan y se tuercen.

## Cuándo
- Cambiar aceite del motor: Cada 5.000 km. Baña el clutch: SAE 20W-50 JASO MA2 corriente (el manual: primer cambio en el 1.er servicio y luego cada 10.000 km con el aceite de la marca; 5.000 es criterio de taller). Filtro cada 10.000 km. · Manual del propietario Pulsar NS200 BS VI (Doc. 71120193, feb-2023), versión india, cuadro de mantenimiento y sección de aceite; consultado el 14-nov-2026 Aproximado

## Fuentes y certezas
- Seguro: Números, nombres, códigos y cantidades: catálogo de partes Pulsar NS 200 FI (Auteco, 2020), fig. 17 «Clutch» (p. 20). Hay dos versiones del clutch completo y del kit corona-piñón (sin y con buje bimetálico); se dibuja una sola.
- Seguro: Aceite SAE 20W-50 JASO MA2, API SN (alterno 10W-50 sintético): Owner's Manual Pulsar NS 200 BS VI (versión india, no la colombiana), p. 31 del PDF; ajuste del juego libre del cable en cada servicio: cuadro de mantenimiento (p. 44 del PDF).
- Aprox.: Dibujo propio de TallerYa, adaptado de otro clutch del piloto con la misma disposición (placa de presión adentro, manzana afuera y resortes con su placa): proporciones aproximadas.
- Aprox.: Contenido del clutch completo (ref. 1): por el recuadro del plano y las fotos de las dos versiones.
- Aprox.: Cambio de aceite a los 5.000 km con aceite corriente: el manual indio da 10.000 km solo con el aceite de su garantía.
- Aprox.: Torques, juego de la palanca, espesor de los discos y largo de los resortes: manual de servicio.

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `bajaj-pulsar-ns200-manual-propietario.pdf` (manual de propietario, sin torques de chasis ni motor; 56 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 14 (impresa -, 1 piezas), 44 (impresa -, 1 piezas), 46 (impresa -, 1 piezas), 50 (impresa -, 1 piezas), 51 (impresa -, 1 piezas), 52 (impresa -, 1 piezas)
  claves buscadas: arandela, balinera, campana, clutch, discos, manzana, piñón, placa, pulsar, resortes, tornillos, tuerca · para más: `buscar_manual.py ns200 "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Juego libre de la palanca, torques de la tuerca de la manzana y de los tornillos, espesor de discos y largo de resortes: manual de servicio (no está en la carpeta).
- Contenido exacto del clutch completo (ref. 1) en cada versión (sin y con buje bimetálico).
- El piñón primario va dibujado como contexto de posición: su tuerca y su arandela del cigüeñal no están en esta figura.
