<!-- json ead1a1bd1acb -->
# Revisión rápida · sport100-carburador

Carburador · TVS Sport 100 · catálogo tvs-sport100 fig. 15 · página `motor/sport100-carburador.html` · hermana `boxer-carburador` (lo heredado sin cambio ya se revisó allá y va resumido)

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 2 avisos.
  - aviso: armado transparente: 7·7 y 8·8 muy juntos (0.6 px de radio); solo se ven al tocar la pieza
  - aviso: v2.grupos[cuerpo]: «Desarmar» no mueve 1A
- Medición: Bloqueantes: ninguno · Medible APRUEBA · Notas estimadas (criterios medibles): 6: 5 · 8: 5.0 · 9: 5.0 · 10: 5.0 · 11: 4.8 · 12: 4.8  → promedio 4.93

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1A Cuerpo del carburador ×1 · 2 Tapón de la tapa ×2 · 3 Tapa del carburador ×1 · 4A Resorte de la cortina ×1 · 5 Soporte de la aguja ×1 · 6 Resorte de la aguja ×1 · 7 Arandela plástica de la aguja ×1 · 8 Pin de la aguja ×1 · 9A Aguja de la cortina ×1 · 10 Arandelas de los tornillos de ajuste ×2 · 11 Conexión del cable del choke ×1 · 12 O-ring de la conexión del choke ×1 · 13A Resorte del choke ×1 · 14 Válvula del choke ×1 · 15 Cortina ×1 · 16 O-rings de los tornillos de ajuste ×2 · 17 Resortes de los tornillos de ajuste ×2 · 18 Aguja del aire ×1 · 19 Tornillo del ralentí ×1 · 20A Pulverizador ×1 · 21 Manguera del respiradero ×1 · 22 O-ring del tornillo de drenaje ×1 · 23 O-ring del carburador ×1 · 24 Boquerel de mínima ×1 · 25A Base del chiclé de alta ×1 · 26A Chiclé de alta ×1 · 27 Tornillo de drenaje ×1 · 28 Pasador de la flota ×1 · 29A Aguja de la flota ×1 · 30 Flota ×1 · 31 Empaque de la taza ×1 · 32 Taza del carburador ×1 · 33 Tornillos de la taza ×2 · 34A Abrazaderas de la manguera de drenaje ×2 · 35 Manguera de drenaje ×1

## Grupos (nombre (id); tornillería aparte)
- **Tapa, cortina y aguja** [tapa]: Tapa del carburador (3), Tapón de la tapa (2), Resorte de la cortina (4A), Cortina (15), Aguja de la cortina (9A), Soporte de la aguja (5), Resorte de la aguja (6), Arandela plástica de la aguja (7), Pin de la aguja (8)
- **Choke de cable** [choke]: Conexión del cable del choke (11), O-ring de la conexión del choke (12), Resorte del choke (13A), Válvula del choke (14)
- **Cuerpo, chiclés y mangueras** [cuerpo]: Cuerpo del carburador (1A), O-ring del carburador (23), Manguera del respiradero (21), Pulverizador (20A), Base del chiclé de alta (25A), Chiclé de alta (26A), Boquerel de mínima (24)
- **Taza, flota y drenaje** [taza]: Taza del carburador (32), Empaque de la taza (31), Manguera de drenaje (35), Flota (30), Aguja de la flota (29A), Pasador de la flota (28) · Tornillos y drenaje de la taza (33, 27, 22) · Abrazaderas de la manguera de drenaje (34A)
- **Tornillos de ajuste** [ajuste]: Aguja del aire (18), Tornillo del ralentí (19) · Resortes, o-rings y arandelas de los tornillos de ajuste (17, 16, 10)

## Desarme
1. Antes. Afloja los cables de acelerador y choke. Motor frío, llave cerrada, sin chispas y un trapo debajo. Quita el tapón (2), desenrosca la tapa (3) y saca la cortina (15) con su resorte (4A) y aguja. Al armar: acelerador que vuelve solo y sin goteo antes de prender.
2. Aguja. Con la cortina fuera, comprime su resorte y suelta el cable. Saca el soporte (5), su resorte (6) y la aguja (9A) con su pin (8) y su arandela (7). Al armar: el pin en la misma ranura de la aguja.
3. Choke. Quita su tapón (2), desenrosca la conexión del cable (11) del choke con la válvula (14) y su resorte (13A); comprime el resorte, suelta el cable y saca el o-ring (12). Al armar: que la válvula baje sola al soltar la palanca, si no, el motor se ahoga.
4. Fuera de la moto. Motor frío, sin chispas: afloja el drenaje (27) y vacía la taza por su manguera (35) en un recipiente. Suelta la manguera de gasolina sobre un trapo, el respiradero (21), el ducto y las tuercas; saca el o-ring (23). Al armar: o-ring nuevo, sin goteo.
5. Taza. Motor frío, sin chispas: si cambias la manguera (35) de drenaje, suelta sus abrazaderas (34A). Quita los tornillos (33) y baja la taza (32) con su empaque (31); el drenaje (27) y su o-ring (22) salen solo si gotea. Al armar: empaque nuevo y sin goteo antes de prender.
6. (heredado)
7. Chiclés. Desenrosca el chiclé de alta (26A), su base (25A) y el boquerel de mínima (24) con un destornillador justo, y saca el pulverizador (20A) empujándolo. Límpialos con limpiador y aire, nunca con alambre: agranda el orificio.
8. Ajuste. Cierra la aguja del aire (18) suave contando las vueltas y anótalas; sácala con su resorte (17), su arandela (10) y su o-ring (16), y el tornillo del ralentí (19) con los suyos. Al armar: mismas vueltas y ralentí de 1.300 a 1.700 rpm en caliente.

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **2 · Tapón de la tapa** · cambia · basico · Tapón Tapa Carburad · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El capuchón de caucho que cubre la entrada del cable en la tapa (3) (el catálogo pide 2: el otro va en el choke).
  - sirve: No deja entrar agua ni mugre por donde pasa el cable.
  - porque: Rajado o suelto, va nuevo: es barato.
  - cuando: Revísalo cuando quites la tapa o el cable.
  - fallas: desgaste: El caucho se reseca y se raja con el sol.
  - sintomas: Agua o polvo en la cortina: el acelerador se pone duro.
  - arrastra: Tapón roto → entra agua y la cortina (15) se pega.
- **3 · Tapa del carburador** · reutiliza · facil · Tapa Carburador · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: golpe: El codo se parte.; (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 15, 4A, 2 · efectos: 0
- **5 · Soporte de la aguja** · reutiliza · medio · Soporte Aguja Cortina · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La pieza que va dentro de la cortina (15) y aprieta la aguja (9A) en su sitio.
  - sirve: Sostiene la aguja y recibe el cable del acelerador.
  - porque: Se reutiliza si sostiene firme la aguja; si está gastado o deformado y la aguja baila, va nuevo.
  - cuando: Revísalo al limpiar el carburador.
  - fallas: desgaste: Se gasta o se deforma y la aguja queda floja.
  - sintomas: La moto falla a media aceleración aunque la aguja esté sana.
  - arrastra: Soporte gastado → la aguja (9A) baila y la mezcla cambia a media aceleración.
- **6 · Resorte de la aguja** · reutiliza · medio · Resorte Aguja Cortina · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El resorte chico que va debajo del soporte (5), dentro de la cortina (15).
  - sirve: Mantiene la aguja (9A) apretada para que no vibre.
  - porque: Se reutiliza si no está vencido ni oxidado; si quedó más corto, va nuevo.
  - cuando: Revísalo al limpiar el carburador.
  - fallas: desgaste: Se vence o se oxida y deja de apretar.
  - sintomas: La aguja vibra: el pulverizador se ovala antes de tiempo y la mezcla se enriquece.
  - arrastra: Resorte vencido → la aguja (9A) vibra y gasta el pulverizador (20A).
- **7 · Arandela plástica de la aguja** · reutiliza · facil · Arandela Plástica Aguja · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La arandela plástica que va con el pin (8) en la aguja (9A).
  - sirve: Asienta la aguja en la cortina sin juego.
  - porque: Se reutiliza si está plana y sana; si está rajada o deformada, va nueva.
  - cuando: Mírala cada vez que saques la aguja.
  - fallas: desgaste: Se raja o se deforma con los años.
  - sintomas: Está doblada, marcada o con el borde roto.
  - arrastra: Si falta, la aguja queda con juego y la mezcla cambia a media aceleración.
- **8 · Pin de la aguja** · reutiliza · medio · Pin Aguja Cortina · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El pin que va en una de las ranuras de la aguja (9A).
  - sirve: Fija la altura de la aguja: cambiarlo de ranura cambia la mezcla a media aceleración.
  - porque: Se reutiliza si agarra firme en la ranura; si está abierto o flojo, va nuevo. Al armar, va en la misma ranura.
  - cuando: Revísalo al limpiar el carburador.
  - fallas: desgaste: Se abre o se afloja y se sale de la ranura.
  - sintomas: La mezcla cambia sola a media aceleración.
  - arrastra: Pin flojo → la aguja (9A) baja de ranura → la mezcla cambia a media aceleración.
- **10 · Arandelas de los tornillos de ajuste** · reutiliza · taller · Arandela · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Las arandelas que van en la aguja del aire (18) y en el tornillo del ralentí (19).
  - sirve: Asientan el resorte de cada tornillo.
  - porque: Se reutiliza si está plana y sana; si está doblada o falta, va nueva: sin ella el resorte no asienta.
  - cuando: Mírala cuando sueltes su tornillo.
  - fallas: maluso: Se deforma si el tornillo se aprieta de más.
  - sintomas: El tornillo de ajuste se corre solo con la vibración.
  - arrastra: Si falta, el resorte no asienta y el tornillo se corre con la vibración.
- **11 · Conexión del cable del choke** · reutiliza · facil · Conexión Cable Choke · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La tuerca roscada al cuerpo por donde entra el cable del choke; la palanca está en el manubrio.
  - sirve: Guía el cable y tapa el alojamiento de la válvula del choke (14).
  - porque: Se limpia y se reutiliza si se mueve libre; si se traba o el cable está deshilachado, va nuevo.
  - cuando: Revísalo si la moto no arranca en frío.
  - fallas: desgaste: La rosca se barre o el cable se deshilacha y se traba en la conexión.
  - sintomas: Le cuesta arrancar en frío.; Gasta mucho o se ahoga si queda puesto.
  - arrastra: Cable trabado → la válvula del choke (14) no baja → mezcla rica → bujía negra.
- **12 · O-ring de la conexión del choke** · cambia · taller · Oring Conector Cable · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El anillo de caucho que sella la conexión del cable (11) contra el cuerpo.
  - sirve: No deja entrar aire falso por el choke.
  - porque: El caucho no se repara. Cada vez que lo sueltes, va uno nuevo. Móntalo untado con el lubricante que indique el manual.
  - cuando: Cámbialo cada vez que desarmes esa unión.
  - fallas: edad: El caucho se endurece y se aplana con los años; deja de sellar.; calor: El calor del motor lo reseca y lo agrieta.; maluso: Se corta si se monta seco o torcido.
  - sintomas: Hay humedad, gotas o mugre pegada en la unión.; El motor aspira aire falso: ralentí inestable.
  - arrastra: O-ring vencido → fuga o entrada de aire en la unión.
- **14 · Válvula del choke** · reutiliza · facil · Válvula Choke · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El émbolo con punta de caucho que sube con el cable del choke.
  - sirve: Al subir, abre un paso extra de gasolina para el arranque en frío; al bajar, lo cierra.
  - porque: Se limpia y se reutiliza si se mueve libre; si se traba o la punta de caucho está gastada o marcada, va nueva.
  - cuando: Revísalo si la moto no arranca en frío.
  - fallas: desgaste: El émbolo o el cable se traban y queda abierto o cerrado.
  - sintomas: Le cuesta arrancar en frío.; Gasta mucho o se ahoga si queda puesto.
  - arrastra: Choke pegado → mezcla rica → bujía negra.
- **15 · Cortina** · repara · facil · Cortina Carburador · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); Ralentí alto que no baja.
  - arrastra: (heredado)
  - conecta: 3, 4A, 9A · efectos: 0
- **16 · O-rings de los tornillos de ajuste** · cambia · taller · Oring Aguja Aire · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Los anillos de caucho de la aguja del aire (18) y del tornillo del ralentí (19).
  - sirve: Sellan para que no entre aire falso por el tornillo.
  - porque: El caucho no se repara. Cada vez que lo sueltes, va uno nuevo. Móntalo untado con el lubricante que indique el manual.
  - cuando: Cámbialo cada vez que desarmes esa unión.
  - fallas: edad: El caucho se endurece y se aplana con los años; deja de sellar.; calor: El calor del motor lo reseca y lo agrieta.; maluso: Se corta si se monta seco o torcido.
  - sintomas: Hay humedad, gotas o mugre pegada en la unión.; El motor aspira aire falso: ralentí inestable.
  - arrastra: O-ring vencido → fuga o entrada de aire en la unión.
- **17 · Resortes de los tornillos de ajuste** · reutiliza · taller · Resorte Aguja Aire · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Los resortes de la aguja del aire (18) y del tornillo del ralentí (19).
  - sirve: Frenan el tornillo para que no se mueva con la vibración.
  - porque: Se reutiliza si no está vencido ni oxidado; si quedó más corto o ya no frena el tornillo, va nuevo.
  - cuando: Revísalo cada vez que desarmes los tornillos de ajuste.
  - fallas: edad: Con los años pierde fuerza (se vence).; humedad: El óxido lo debilita y lo puede partir.
  - sintomas: El ralentí se desajusta solo al poco tiempo.
  - arrastra: Resorte vencido → el tornillo se corre con la vibración → el ralentí y la mezcla de mínima cambian solos.
- **18 · Aguja del aire** · reutiliza · taller · Aguja Aire Carburador · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 19, 24 · efectos: 0
- **19 · Tornillo del ralentí** · reutiliza · taller · Tornillo Ralentí · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 15, 18 · efectos: 0
- **1A · Cuerpo del carburador** · repara · taller · Carburador · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: conductos tapados → el boquerel de mínima (24) no chupa y el ralentí se cae
  - conecta: 15, 26A, 30 · efectos: 0
- **21 · Manguera del respiradero** · cambia · facil · Manguera Respiradero · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La manguera que deja respirar la taza (32).
  - sirve: Iguala la presión para que la gasolina baje pareja.
  - porque: Una manguera rajada no se repara con cinta: va nueva, con sus grapas en buen estado.
  - cuando: Revísala en cada servicio: sin grietas y bien asentada en sus puntas.
  - fallas: edad: El caucho se agrieta con los años.; calor: El calor del motor la reseca.; maluso: Se dobla o se pellizca si se monta mal.
  - sintomas: Está rajada, inflada, dura o doblada.; Hay fuga o mugre húmeda en sus puntas.
  - arrastra: Manguera tapada o doblada → la taza no respira y la gasolina no baja pareja: la moto falla.
- **22 · O-ring del tornillo de drenaje** · cambia · taller · Oring Tornillo Drenaje · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El anillo de caucho del tornillo de drenaje (27).
  - sirve: No deja gotear la taza.
  - porque: El caucho no se repara. Cada vez que lo sueltes, va uno nuevo. Móntalo untado con el lubricante que indique el manual.
  - cuando: Cámbialo cada vez que desarmes esa unión.
  - fallas: edad: El caucho se endurece y se aplana con los años; deja de sellar.; calor: El calor del motor lo reseca y lo agrieta.; maluso: Se corta si se monta seco o torcido.
  - sintomas: La taza gotea gasolina por el tornillo de drenaje.
  - arrastra: O-ring vencido → fuga o entrada de aire en la unión.
- **23 · O-ring del carburador** · cambia · taller · Oring Carburador · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El anillo de caucho grande entre el carburador y el múltiple de admisión.
  - sirve: Sella para que el motor no chupe aire falso.
  - porque: El caucho no se repara. Cada vez que lo sueltes, va uno nuevo. Móntalo untado con el lubricante que indique el manual.
  - cuando: Cámbialo cada vez que desarmes esa unión.
  - fallas: edad: El caucho se endurece y se aplana con los años; deja de sellar.; calor: El calor del motor lo reseca y lo agrieta.; maluso: Se corta si se monta seco o torcido.
  - sintomas: Hay humedad, gotas o mugre pegada en la unión.; El motor aspira aire falso: ralentí inestable.
  - arrastra: O-ring vencido → fuga o entrada de aire en la unión.
- **24 · Boquerel de mínima** · repara · taller · Boquerel Mínima #42 · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El chiclé fino del ralentí, número 42 según el catálogo.
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 18, 26A · efectos: 0
- **27 · Tornillo de drenaje** · reutiliza · taller · Tornillo Drenaje Carburador · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El tornillo del costado de la taza (32) que se afloja para vaciarla.
  - sirve: Saca la gasolina vieja, el agua y la mugre sin desarmar.
  - porque: Se reutiliza si la ranura y la rosca están sanas. Al armar, apriétalo suave con el destornillador: la rosca de la taza es blanda.
  - cuando: Revísalo cada vez que drenes la taza.
  - fallas: rosca: Apretado de más, barre la rosca blanda de la taza; flojo, gotea gasolina.
  - sintomas: Gotea gasolina por el tornillo de drenaje.; La ranura de la cabeza está barrida y no deja aflojarlo.
  - arrastra: Tornillo flojo → gotea gasolina sobre el motor caliente.
- **28 · Pasador de la flota** · reutiliza · taller · Pasador Flotador Carburador · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El eje fino sobre el que gira la flota (30).
  - sirve: Deja que la flota suba y baje con el nivel.
  - porque: Si está recto y la flota gira libre, se vuelve a poner.
  - cuando: Revísalo cada vez que bajes la taza.
  - fallas: desgaste: Se gasta o se tuerce y la flota (30) se traba.
  - sintomas: La taza rebosa o se queda sin gasolina aunque la aguja esté sana.
  - arrastra: Pasador torcido → la flota (30) se traba y la taza rebosa.
- **30 · Flota** · cambia · taller · Flotador Carburador · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: La taza rebosa.; (heredado)
  - arrastra: (heredado)
  - conecta: 29A, 1A · efectos: 0
- **31 · Empaque de la taza** · cambia · taller · Empaque Taza Carburador · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El empaque de caucho entre la taza (32) y el cuerpo.
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 33, 1A · efectos: 0
- **32 · Taza del carburador** · reutiliza · taller · Tasa Carburador · 1 pieza · aprox.: sirve
  - que: El vaso de abajo donde se guarda la gasolina que usa el carburador; adentro van la flota (30) y su aguja (29A).
  - sirve: Mantiene una reserva de gasolina al nivel justo para el chiclé y el boquerel.
  - porque: Se lava y se vuelve a poner; si está rajada o con la rosca del drenaje dañada, va nueva.
  - cuando: Límpiala cada vez que revises el carburador.
  - fallas: mugre: Se le junta agua y sedimento de la gasolina.
  - sintomas: Gotea por la unión o la moto se apaga por mugre al fondo.
  - arrastra: Mugre o agua al fondo de la taza → se tapa el boquerel de mínima (24) → el ralentí se cae.
- **33 · Tornillos de la taza** · reutiliza · taller · Tornillo Tasa Carb · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado)
  - arrastra: (heredado)
  - conecta: 31, 1A · efectos: 0
- **35 · Manguera de drenaje** · cambia · facil · Manguera Drenado Carburador · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La manguera que sale de la taza (32) hacia abajo.
  - sirve: Lleva lejos del motor la gasolina que sale al drenar o si la taza rebosa.
  - porque: Una manguera rajada no se repara con cinta: va nueva, con sus abrazaderas (34A) en buen estado.
  - cuando: Revísala en cada servicio: sin grietas y bien asentada en sus puntas.
  - fallas: edad: El caucho se agrieta con los años.; calor: El calor del motor la reseca.; maluso: Se dobla o se pellizca si se monta mal.
  - sintomas: Está rajada, inflada, dura o doblada.; Hay fuga o mugre húmeda en sus puntas.
  - arrastra: Manguera rajada o suelta → la gasolina del drenaje o del rebose cae sobre el motor caliente.
- **4A · Resorte de la cortina** · cambia · facil · Resorte Cortina Carburador · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: edad: Se cansa y pierde fuerza.
  - sintomas: (heredado); El ralentí queda alto.
  - arrastra: (heredado)
  - conecta: 15, 3 · efectos: 0
- **9A · Aguja de la cortina** · cambia · facil · Aguja Cortina Carbur. · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La aguja cónica que cuelga de la cortina (15) y entra en el pulverizador (20A). Arriba tiene ranuras para su pin (8).
  - sirve: (heredado)
  - porque: Doblada o gastada no se repara: va nueva, con el pin (8) en la misma ranura.
  - cuando: (heredado)
  - fallas: (heredado); golpe: Se dobla al sacarla.
  - sintomas: (heredado); Humo negro o consumo alto.
  - arrastra: (heredado)
  - conecta: 15, 26A · efectos: 0
- **13A · Resorte del choke** · reutiliza · facil · Resorte Válvula Choke · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El resorte que va sobre la válvula del choke (14).
  - sirve: Baja la válvula y cierra el paso extra de gasolina al soltar la palanca.
  - porque: Se reutiliza si baja la válvula con fuerza; si está vencido, oxidado o más corto, va nuevo.
  - cuando: Revísalo si la moto no arranca en frío.
  - fallas: edad: Se vence y ya no baja la válvula del todo.
  - sintomas: El motor queda ahogado o gasta más con el choke suelto.
  - arrastra: Resorte vencido → la válvula (14) no cierra → mezcla rica.
- **20A · Pulverizador** · repara · taller · Pulverizador Carbur. · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El tubo de latón con agujeros por donde sube la gasolina del chiclé de alta; en él entra la punta de la aguja (9A).
  - sirve: Mezcla la gasolina con aire antes de que salga al paso del aire.
  - porque: Se limpia con limpiador y aire, sin alambre; si está ovalado, va nuevo junto con la aguja.
  - cuando: Revísalo cada vez que limpies el chiclé y el boquerel.
  - fallas: mugre: Sus agujeros finos se tapan con gasolina vieja.; desgaste: La aguja (9A) lo ovala por dentro con los años y la mezcla se enriquece.
  - sintomas: Se ahoga o falla a media aceleración aunque el chiclé esté limpio.
  - arrastra: Pulverizador ovalado → mezcla rica, humo negro y bujía con hollín.
- **25A · Base del chiclé de alta** · repara · taller · Base Boquerel Altas · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La pieza roscada que une el chiclé de alta (26A) con el pulverizador (20A).
  - sirve: Sostiene el chiclé en el cuerpo.
  - porque: Se limpia y se reutiliza; si la rosca está dañada, va nueva.
  - cuando: Revísala cada vez que saques el chiclé de alta.
  - fallas: mugre: Se tapa por dentro igual que el chiclé.; rosca: Apretarla de más daña la rosca del cuerpo.
  - sintomas: Falla a media y alta aceleración.
  - arrastra: Base floja → pasa gasolina sin dosificar y la mezcla se enriquece.
- **26A · Chiclé de alta** · repara · taller · Boquerel Altas · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 9A, 24, 1A · efectos: 0
- **29A · Aguja de la flota** · cambia · taller · Aguja Flotador Carbur. · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado); Bujía negra.
  - arrastra: (heredado)
  - conecta: 30, 1A · efectos: 0
- **34A · Abrazaderas de la manguera de drenaje** · reutiliza · taller · Abrazadera Manguera Carb · 2 piezas · aprox.: sirve
  - que: Las dos abrazaderas que aprietan la manguera de drenaje (35) en la taza (32).
  - sirve: No dejan que la manguera se salga ni gotee.
  - porque: Si aprietan firme, se vuelven a poner; si quedaron abiertas, van nuevas.
  - cuando: Revísalas cada vez que sueltes la manguera.
  - fallas: desgaste: Pierden tensión con el calor y la manguera se afloja.
  - sintomas: Gotea gasolina por la punta de la manguera de drenaje.
  - arrastra: Abrazadera floja → la manguera gotea gasolina sobre el motor.
- fichas con los textos principales heredados: 3, 15, 18, 19, 1A, 30, 33, 4A, 26A, 29A

## Cómo funciona
1. (heredado)
2. (heredado)
3. 3 · Ralentí. La cortina (15) está casi cerrada. El aire que pasa por debajo chupa gasolina por el boquerel de mínima (24): poca, la justa para entre 1.300 y 1.700 rpm.
4. 4 · Aceleras. El cable sube la cortina y con ella la aguja (9A). Entra más aire y la aguja, que es cónica, destapa más el pulverizador (20A): pasa más gasolina del chiclé de alta (26A) en la misma proporción.
5. (heredado)
6. (heredado)

## Si falla
- **Agua en la gasolina**: Cuerpo del carburador: El agua pesa más que la gasolina y se va al fondo de la taza. → Boquerel de mínima: Tapa primero el boquerel de mínima (#42), el más fino: el ralentí se cae. → Chiclé de alta: Si sigue, llega al chiclé de alta: la moto se apaga al acelerar.
- **Aguja de corte rayada**: Aguja de la flota: La punta se marca con los años y deja de sellar. → Flota: Aunque la flota suba y empuje, la aguja rayada no sella: la taza rebosa. → Manguera de drenaje: La gasolina que sobra sale por la manguera (35) de drenaje y puede caer sobre el motor caliente: riesgo de incendio.
- **Choke que no baja**: Conexión del cable del choke: El cable del choke se pega o queda sin juego y la válvula (14) no baja del todo. → Válvula del choke: Sigue entrando gasolina extra por el paso del choke, también en caliente. → Cuerpo del carburador: Por el paso del choke, en el cuerpo (1A), la mezcla queda rica: humo negro, bujía con hollín y más consumo.

## Cuándo
- Filtro de aire: Límpialo cada 5.000 km y cámbialo cada 10.000 km; con polvo, antes. · Manual de usuario TVS Sport 100 ELS, Auteco (V3, 15-ago-2025), https://media.autecomobility.com/recursos/pdf/manuales/tvs/despues_agosto/Manual%20de%20Usuario%20TVS%20Sport%20100%20ELS.pdf, cronograma de mantenimiento periódico (p. 35); consultado el 29-nov-2026 Seguro
- Revisar el carburador: En cada servicio de la tabla (cada 5.000 km). En taller, también cuando prenda mal o se apague. · Manual de usuario TVS Sport 100 ELS (Auteco, V3), cronograma (p. 37). Seguro
- Revisar el ralentí: Con el motor caliente: 1.300 - 1.700 rpm, en cada servicio. · Manual de usuario TVS Sport 100 ELS (Auteco, V3), pp. 15 y 37. Seguro
- Filtro de gasolina: Revísalo en cada servicio y cámbialo si hace falta a los 20.000 km; si llega mugre a la taza, antes. · Manual de usuario TVS Sport 100 ELS (Auteco, V3), cronograma (p. 37). Seguro

## Fuentes y certezas
- Seguro: Números, nombres, códigos y cantidades de las 34 piezas: catálogo de partes TVS Sport 100 ELS/KLS (Auteco, nov. 2026), fig. 15 «Carburador» (pp. 31-32), versión AHO; boquerel de mínima #42 por su descripción.
- Seguro: Ralentí 1.300 - 1.700 rpm y bujía Bosch UR4AC: Manual de usuario TVS Sport 100 ELS (Auteco, V3), p. 15. Filtro de aire: limpiar cada 5.000 km y cambiar cada 10.000 km; carburador: revisar en cada servicio; filtro de gasolina: cambiar si hace falta a los 20.000 km: cronograma, pp. 35 y 37.
- Aprox.: Vista, proporciones y lugar de cada pieza dentro del cuerpo: deducidos del plano; el arte parte del carburador de otra lámina TallerYa del mismo tipo.
- Aprox.: Choke de émbolo movido por cable (palanca en el manubrio, p. 23 del manual): cómo trabaja, por la práctica de taller.
- Aprox.: Número del chiclé de alta, vueltas del tornillo de la mezcla y nivel de la flota: no están en el manual de usuario; van como «manual de servicio».

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `tvs-sport-100-els-colombia-manual-propietario.pdf` (manual de propietario, sin torques de chasis ni motor; 93 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 28 (impresa -, 3 piezas), 31 (impresa -, 3 piezas), 37 (impresa -, 2 piezas), 42 (impresa -, 2 piezas), 49 (impresa -, 2 piezas), 70 (impresa -, 2 piezas)
  claves buscadas: abrazaderas, aguja, arandela, arandelas, boquerel, carburador, chiclé, conexión, cortina, cuerpo, empaque, flota, manguera, pasador, pulverizador, resorte, resortes, rings, soporte, sport, tapón, tornillo, tornillos, válvula · para más: `buscar_manual.py tvs-sport100 "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Número del chiclé de alta (el catálogo solo da el #82 de la versión hasta 2016), vueltas de la aguja del aire y nivel de la flota: manual de servicio.
- El múltiple de admisión y la llave de gasolina son de otras figuras.
- El o-ring 36 del plano no tiene fila en la tabla del catálogo.
