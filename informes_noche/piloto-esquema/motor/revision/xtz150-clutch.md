<!-- json b6cf12bd2812 -->
# Revisión rápida · xtz150-clutch

Clutch · XTZ 150 · catálogo xtz150-bbl1 fig. 12 · página `motor/xtz150-clutch.html` · hermana `crypton-embrague` (lo heredado sin cambio ya se revisó allá y va resumido)

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 1 avisos.
  - aviso: armado transparente: 10·10 y 23·23 muy juntos (3.2 px de radio); solo se ven al tocar la pieza
- Medición: Bloqueantes: ninguno · Medible APRUEBA · Notas estimadas (criterios medibles): 6: 5 · 8: 5.0 · 9: 4.3 · 10: 5.0 · 11: 4.7 · 12: 4.8  → promedio 4.8

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 Piñón primario ×1 · 2 Chaveta del piñón primario ×1 · 3 Arandela del piñón primario ×1 · 4 Tuerca del piñón primario ×1 · 5 EMBRAGUE COMPLETO ×1 · 6 Campana del clutch ×1 · 7 Arandela de empuje ×1 · 8 Cubo del embrague ×1 · 9 Discos de fricción ×5 · 10 Discos de acero ×4 · 11 Plato de presión ×1 · 12 Resortes del embrague ×4 · 13 Tornillos del plato ×4 · 14 Placa de empuje ×1 · 15 Varilla corta ×1 · 16 Arandela de la tuerca de ajuste ×1 · 17 Tuerca de ajuste del mecanismo ×1 · 18 Arandela de seguridad del cubo ×1 · 19 Tuerca del cubo ×1 · 20 Arandela cónica ×1 · 21 Palanca de empuje ×1 · 22 Resorte de retorno de la palanca ×1 · 23 Varilla larga ×1 · 24 Esfera ×1 · 25 Rodamiento de la palanca ×1 · 26 Retén de la palanca ×1 · 27 Seguro de la palanca ×1

## Grupos (nombre (id); tornillería aparte)
- **Plato de presión y varilla corta** [plato]: Plato de presión (11), Resortes del embrague (12), Placa de empuje (14), Varilla corta (15), Esfera (24) · Tornillos del plato (13) · Tuerca y arandela de ajuste (17, 16)
- **Discos y cubo** [cubo]: Discos de fricción (9), Discos de acero (10), Cubo del embrague (8) · Tuerca y arandela del cubo (19, 18)
- **Campana y arandelas** [campana]: Campana del clutch (6), Arandela de empuje (7), Arandela cónica (20)
- **Piñón primario** [primario]: Piñón primario (1), Chaveta del piñón primario (2) · Tuerca y arandela del piñón (4, 3)
- **Palanca de empuje y varilla larga** [mando]: Palanca de empuje (21), Resorte de retorno de la palanca (22), Varilla larga (23), Retén de la palanca (26), Rodamiento de la palanca (25) · Seguro de la palanca (27)

## Desarme
1. Plato de presión. Afloja el cable en la manigueta, drena el aceite con el motor frío y saca la tapa derecha (otra figura). Afloja en cruz los tornillos (13): salen los resortes (12) y el plato (11) con la placa de empuje (14) y su ajuste (tuerca (17) y arandela (16)).
2. Varilla corta y esfera. Saca la varilla corta (15) y la esfera (24) del centro del eje; guárdalas juntas, la esfera se pierde fácil. No aflojes la tuerca de ajuste que salió con el plato: así el ajuste queda como estaba.
3. Discos. Saca los cinco discos de fricción (9) y los cuatro de acero (10), en orden. Mide grosor y torcedura con los límites del manual de servicio. Al armar: untados de aceite de motor nuevo y en el mismo orden.
4. Tuerca del cubo. Endereza la lengüeta de la arandela de seguridad (18), traba el cubo (8) con el soporte universal de embrague y afloja la tuerca (19). Al armar: arandela de seguridad nueva, torque del manual de servicio y dobla la lengüeta.
5. Piñón primario. Con una cuña de aluminio entre el piñón primario (1) y el engranaje de la campana, afloja la tuerca (4); salen la arandela (3), el piñón y la chaveta (2). Al armar: chaveta en su ranura, cuña del otro lado y torque del manual de servicio.
6. Cubo y campana. Saca el cubo (8), la arandela de empuje (7), la campana (6) y la arandela cónica (20) de detrás. Mira las garras de la campana y las estrías del cubo: con escalones, el clutch trabaja a saltos.
7. Palanca de empuje. Solo si la palanca está dura o gotea. Del lado izquierdo, bajo la tapa del piñón (otra figura): suelta el cable, saca el seguro (27) y sale la palanca de empuje (21) con su resorte (22).
8. Varilla larga, retén y rodamiento. Saca la varilla larga (23) por el eje. El retén (26) y el rodamiento (25) de la palanca salen solo si gotea o tiene juego. Al armar: retén nuevo con grasa y ajusta el juego de la manigueta.

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **1 · Piñón primario** · reutiliza · taller · ENGRANAJE TRACC.PRIMARIA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El engranaje pequeño en la punta derecha del cigüeñal que mueve el engranaje de la campana (6). Lo fijan la chaveta (2), la arandela (3) y la tuerca (4).
  - sirve: Pasa el giro del cigüeñal a la campana del clutch, reduciendo las vueltas.
  - porque: Con dientes sanos se vuelve a poner; picado o con la ranura dañada, va nuevo junto con la revisión de la campana.
  - cuando: Míralo cada vez que abras la tapa del clutch.
  - fallas: desgaste: Dientes gastados o picados con aceite viejo.; maluso: La tuerca floja deja que el piñón trabaje la chaveta.
  - sintomas: Zumbido o chillido que sube con las rpm, en cualquier cambio.; Golpeteo al acelerar y soltar.
  - arrastra: Tuerca floja → la chaveta se gasta → el piñón golpea y daña su ranura.
  - conecta: 6, 2, 4 · efectos: 0
- **2 · Chaveta del piñón primario** · cambia · taller · CHAVETA, RECTA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La cuña recta que va en la ranura del cigüeñal y del piñón primario (1).
  - sirve: Hace que el piñón gire junto con el cigüeñal, sin patinar.
  - porque: Si está marcada o deformada, va nueva: es barata.
  - cuando: Mírala cuando saques el piñón primario.
  - fallas: desgaste: Se marca o se parte si la tuerca quedó floja.
  - sintomas: Golpeteo seco al acelerar y soltar.
  - arrastra: Chaveta marcada → el piñón toma juego → golpea.
  - conecta: 1 · efectos: 0
- **3 · Arandela del piñón primario** · reutiliza · taller · ARANDELA PLANA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La arandela plana entre el piñón primario (1) y su tuerca (4).
  - sirve: Reparte el apriete de la tuerca sobre el piñón.
  - porque: Plana y sin marcas se vuelve a poner; deformada, va nueva.
  - cuando: Mírala cuando saques el piñón.
  - fallas: desgaste: Se marca o se deforma con el apriete.
  - sintomas: La tuerca del piñón se afloja.
  - arrastra: Arandela deformada → la tuerca pierde apriete → el piñón toma juego.
  - conecta: 1, 4 · efectos: 0
- **4 · Tuerca del piñón primario** · reutiliza · taller · TUERCA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La tuerca de la punta del cigüeñal que sujeta el piñón primario (1).
  - sirve: Mantiene el piñón apretado contra su chaveta.
  - porque: Con la rosca sana se vuelve a poner. Al armar: cuña de aluminio entre los engranajes y torque del manual de servicio.
  - cuando: Al armar el piñón primario.
  - fallas: maluso: Mal apretada, se afloja con la vibración.
  - sintomas: Golpeteo en la tapa del clutch al acelerar y soltar.
  - arrastra: Tuerca floja → el piñón se mueve → la chaveta se parte.
  - conecta: 1, 3 · efectos: 0
- **6 · Campana del clutch** · reutiliza · taller · CAMPANA DE EMBRAGUE · 1 pieza · también en el kit ref. 5 (clutch completo, 2SB-E6300-10) · aprox.: porque, cuando
  - que: La canasta con el engranaje grande atrás: la mueve el piñón primario (1) y en sus garras entran las orejas de los discos de fricción (9).
  - sirve: Recibe el giro del cigüeñal y se lo pasa a los discos.
  - porque: Las rebabas leves se quitan; con escalones hondos, campana nueva; con juego entre los engranajes, se revisan la campana y el piñón primario.
  - cuando: (heredado)
  - fallas: (heredado); desgaste: Juego entre su engranaje y el piñón primario.
  - sintomas: Golpeteo al soltar la manigueta.; (heredado)
  - arrastra: (heredado)
  - conecta: 9, 7 · efectos: 0
- **7 · Arandela de empuje** · reutiliza · taller · ARANDELA, DE EMPUJE 1 · 1 pieza · también en el kit ref. 5 (clutch completo, 2SB-E6300-10) · aprox.: porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: Plana se vuelve a poner.
  - cuando: Revísala al sacar el cubo.
  - fallas: desgaste: Se marca si falta aceite.
  - sintomas: (heredado)
  - arrastra: Arandela gastada → la campana roza el cubo → se marcan los dos.
  - conecta: 6, 8 · efectos: 0
- **8 · Cubo del embrague** · reutiliza · taller · CUBO, DE EMBRAGUE · 1 pieza · también en el kit ref. 5 (clutch completo, 2SB-E6300-10) · aprox.: porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado)
  - arrastra: (heredado)
  - conecta: 10, 19, 7 · efectos: 0
- **9 · Discos de fricción** · cambia · taller · PLACA DE FRICCION · 5 piezas · también en el kit ref. 5 (clutch completo, 2SB-E6300-10)
  - que: Cinco discos con forro y orejas por fuera que entran en las garras de la campana (6).
  - sirve: (heredado)
  - porque: Se cambian los cinco juntos cuando llegan al límite del manual de servicio o están quemados.
  - cuando: Mídelos al abrir el clutch, con el límite del manual de servicio.
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); Olor a quemado.
  - arrastra: (heredado)
  - conecta: 6, 10, 11 · efectos: 0
- **10 · Discos de acero** · reutiliza · taller · PLACA DE EMBRAGUE · 4 piezas · también en el kit ref. 5 (clutch completo, 2SB-E6300-10) · aprox.: porque
  - que: Cuatro discos lisos de acero que van entre los discos de fricción (9), enganchados al cubo (8).
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Mide su torcedura al cambiar los de fricción, con el límite del manual de servicio.
  - fallas: (heredado)
  - sintomas: (heredado); Discos azulados.
  - arrastra: (heredado)
  - conecta: 9, 8 · efectos: 0
- **11 · Plato de presión** · reutiliza · taller · PLATO DE PRESION · 1 pieza · también en el kit ref. 5 (clutch completo, 2SB-E6300-10) · aprox.: porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: calor: Se azula o se raja.
  - sintomas: (heredado)
  - arrastra: (heredado)
  - conecta: 12, 13, 9, 15 · efectos: 0
- **12 · Resortes del embrague** · cambia · taller · RESORTE DE EMBRAGUE 1 · 4 piezas · también en el kit ref. 5 (clutch completo, 2SB-E6300-10)
  - que: (heredado)
  - sirve: (heredado)
  - porque: Si alguno está más corto que el límite del manual de servicio, se cambian los cuatro.
  - cuando: Mídelos al cambiar los discos.
  - fallas: fatiga: Se acortan con el calor.
  - sintomas: (heredado)
  - arrastra: (heredado)
  - conecta: 11, 13 · efectos: 0
- **13 · Tornillos del plato** · reutiliza · taller · TORNILLO DE RESORTE · 4 piezas · también en el kit ref. 5 (clutch completo, 2SB-E6300-10) · aprox.: sirve, sintomas, fallas, porque
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Al armar: en cruz y parejo, con el torque del manual de servicio.
  - fallas: (heredado)
  - sintomas: (heredado)
  - arrastra: Tornillo flojo → la pieza vibra y se daña la rosca de su base.
  - conecta: 11, 12, 8 · efectos: 0
- **14 · Placa de empuje** · reutiliza · taller · PLACA DE EMPUJE · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La pieza del centro del plato de presión (11) que recibe el empuje de la varilla corta (15); su vástago sale por el plato y lleva la tuerca (17) de ajuste.
  - sirve: Lleva el empuje de las varillas al plato de presión para separar los discos.
  - porque: Con la cara lisa se vuelve a poner; picada o doblada, va nueva.
  - cuando: Mírala cada vez que saques el plato de presión.
  - fallas: desgaste: La cara donde apoya la varilla se gasta o se pica.
  - sintomas: El clutch no suelta del todo aunque el cable tenga buen juego.; Ruido en el centro del plato con la manigueta apretada.
  - arrastra: Placa gastada → el plato no abre parejo → el clutch arrastra.
  - conecta: 11, 15, 17 · efectos: 0
- **15 · Varilla corta** · reutiliza · taller · VARILLA DE EMPUJE 1 · 1 pieza · aprox.: porque, cuando
  - que: Una varilla corta que va en el centro del eje: su punta empuja la placa de empuje (14) del plato de presión.
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado)
  - arrastra: Varilla corta gastada → el plato abre menos → el clutch arrastra.
  - conecta: 24, 11, 23 · efectos: 0
- **16 · Arandela de la tuerca de ajuste** · reutiliza · taller · ARANDELA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La arandela de la tuerca (17) de ajuste, en el centro del plato de presión (11).
  - sirve: Reparte el apriete de la contratuerca del ajuste.
  - porque: Si está deformada, va nueva.
  - cuando: Mírala cuando aflojes el ajuste.
  - fallas: desgaste: Se aplasta con los aprietes.
  - sintomas: El ajuste del mecanismo se corre solo.
  - arrastra: Arandela aplastada → la tuerca se afloja → el ajuste se corre.
  - conecta: 17, 14 · efectos: 0
- **17 · Tuerca de ajuste del mecanismo** · reutiliza · taller · TUERCA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La contratuerca del centro del plato de presión (11) que fija la placa de empuje (14) en su punto.
  - sirve: Fija el ajuste del mecanismo de empuje para que el clutch suelte y agarre bien.
  - porque: Se vuelve a poner. Al armar: el ajuste como estaba (o el del manual de servicio) y la tuerca firme.
  - cuando: Cada vez que desarmes el plato de presión.
  - fallas: maluso: Se arma sin marcar la posición y el ajuste queda corrido.
  - sintomas: El juego de la manigueta cambia solo.; El clutch arrastra o patina después de un desarme.
  - arrastra: Ajuste corrido → la varilla queda empujando → el clutch patina.
  - conecta: 14, 16 · efectos: 0
- **18 · Arandela de seguridad del cubo** · cambia · taller · ARANDELA DE CIERRE · 1 pieza · aprox.: sirve, sintomas, fallas
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado)
  - arrastra: Arandela deformada → la tuerca del cubo pierde apriete.
  - conecta: 19, 8 · efectos: 0
- **19 · Tuerca del cubo** · reutiliza · taller · TUERCA · 1 pieza · aprox.: porque
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Al armar: trabando el cubo con el soporte universal y con el torque del manual de servicio.
  - fallas: (heredado)
  - sintomas: (heredado)
  - arrastra: (heredado)
  - conecta: 18, 8 · efectos: 0
- **20 · Arandela cónica** · reutiliza · taller · ARANDELA DE RESORTE CONICO · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La arandela de resorte, en forma de plato, que va detrás de la campana (6) sobre el eje.
  - sirve: Hace de resorte y quita el juego de lado de la campana.
  - porque: Con su forma de plato se vuelve a poner; plana, va nueva. Al armar: con la cara como estaba.
  - cuando: Mírala cuando saques la campana.
  - fallas: desgaste: Pierde la forma y queda plana.
  - sintomas: Golpeteo de la campana en neutro.
  - arrastra: Arandela plana → la campana toma juego → golpetea.
  - conecta: 6, 7 · efectos: 0
- **21 · Palanca de empuje** · reutiliza · taller · LEVA DE EMPUJE COMPLETA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El eje con brazo que va del lado izquierdo del motor, opuesto al clutch; en su brazo engancha el cable y su eje empuja la varilla larga (23).
  - sirve: Convierte el tirón del cable de la manigueta en el empuje que separa los discos.
  - porque: Se vuelve a poner si gira suave; gastada donde empuja, va nueva.
  - cuando: Engrasa el cable y mira que regrese sola cuando sueltas la manigueta.
  - fallas: desgaste: Su eje se gasta donde apoya la varilla.; humedad: Se oxida si el retén deja entrar agua.
  - sintomas: La manigueta queda dura o no regresa.; Aceite en el eje de la palanca.
  - arrastra: Palanca dura → el clutch no suelta del todo → los cambios entran duros.
  - conecta: 22, 23, 26, 25 · efectos: 0
- **22 · Resorte de retorno de la palanca** · cambia · taller · RESORTE DE RETORNO · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El resorte que regresa la palanca de empuje (21) cuando sueltas la manigueta.
  - sirve: Devuelve la palanca a su sitio para que la varilla deje de empujar.
  - porque: Vencido o partido, va nuevo.
  - cuando: Míralo cuando saques la palanca.
  - fallas: desgaste: Se vence o se parte.
  - sintomas: La manigueta regresa despacio.
  - arrastra: Resorte vencido → la palanca no regresa → el clutch patina.
  - conecta: 21 · efectos: 0
- **23 · Varilla larga** · reutiliza · taller · VARILLA DE EMPUJE 2 · 1 pieza
  - que: (heredado)
  - sirve: Lleva el empuje de la palanca de empuje (21) hasta la esfera (24) y la varilla corta (15).
  - porque: Recta, se vuelve a poner; doblada (límite en el manual de servicio), va nueva.
  - cuando: Ruédala sobre una superficie plana al sacarla: debe rodar derecha.
  - fallas: (heredado)
  - sintomas: (heredado)
  - arrastra: (heredado)
  - conecta: 24, 15 · efectos: 0
- **24 · Esfera** · reutiliza · taller · BOLA · 1 pieza · aprox.: porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: Lisa se vuelve a poner.
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado)
  - arrastra: Esfera perdida o gastada → las varillas no empujan parejo → el clutch no suelta del todo.
  - conecta: 23, 15 · efectos: 0
- **25 · Rodamiento de la palanca** · cambia · taller · COJINETE · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El rodamiento donde gira el eje de la palanca de empuje (21).
  - sirve: Deja que la palanca gire suave y sin juego.
  - porque: Con juego o áspero, va nuevo.
  - cuando: Míralo cuando saques la palanca.
  - fallas: desgaste: Se gasta o se oxida.
  - sintomas: La manigueta se siente áspera.; La palanca tiene juego de lado.
  - arrastra: Rodamiento gastado → la palanca baila → el clutch suelta disparejo.
  - conecta: 21, 26 · efectos: 0
- **26 · Retén de la palanca** · cambia · taller · SELLO ACEITE · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El retén de caucho del eje de la palanca de empuje (21).
  - sirve: No deja salir aceite ni entrar agua por el eje de la palanca.
  - porque: El caucho no se repara: va nuevo cada vez que sale.
  - cuando: Cámbialo si gotea o cuando saques la palanca.
  - fallas: desgaste: El labio se endurece con los años.
  - sintomas: Gotas de aceite bajo la tapa del piñón.
  - arrastra: Retén duro → gotea aceite → baja el nivel.
  - conecta: 21, 25 · efectos: 0
- **27 · Seguro de la palanca** · cambia · taller · PRESILLA REDONDA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El anillo de resorte que retiene la palanca de empuje (21) en su sitio.
  - sirve: No deja que la palanca se salga de su alojamiento.
  - porque: Si quedó abierto, va nuevo.
  - cuando: Cada vez que saques la palanca.
  - fallas: maluso: Se abre o se pierde si se saca sin pinzas.
  - sintomas: La palanca tiene juego hacia arriba.
  - arrastra: Seguro abierto → la palanca se sale → el clutch deja de soltar.
  - conecta: 21 · efectos: 0
- fichas con los textos principales heredados: 8, 11, 18

## Cómo funciona
1. 1 · Manigueta suelta. Los cuatro resortes, apoyados en los tornillos enroscados en el cubo, aprietan el plato de presión contra los discos: fricción y acero quedan pegados y la campana arrastra el cubo y el eje de la caja. La moto anda.
2. 2 · Aprietas la manigueta. El cable gira la palanca de empuje; su eje empuja la varilla larga, la esfera y la varilla corta por dentro del eje de la caja.
3. 3 · El plato se aleja. La placa de empuje separa el plato de presión contra los resortes: los discos se sueltan, la campana gira libre y el cambio entra sin golpe.
4. 4 · Sueltas despacio. Los resortes vuelven a apretar los discos. El punto donde empiezan a agarrar es el que dosificas al arrancar; soltar de golpe con mucho acelerador da un tirón.
5. 5 · El juego de la manigueta. Sin juego, la varilla queda empujando y el clutch patina; con mucho, no suelta y los cambios entran duros. Se ajusta en el cable (dato del manual de servicio); el ajuste del plato, solo si el cable no alcanza.

## Si falla
- **Aceite viejo o para carro**: Discos de fricción: Los aditivos del aceite para carro o el aceite viejo hacen patinar los discos de fricción. → Discos de acero: Los discos de acero se calientan y se tuercen. → Resortes del embrague: El calor debilita los resortes y el clutch patina más.
- **Cable sin juego**: Palanca de empuje: El cable sin juego deja la palanca empujando. → Varilla corta: Las varillas mantienen el plato un poco abierto. → Discos de fricción: Los discos de fricción patinan y se queman. → Discos de acero: Los de acero se tiñen de azul y se tuercen.
- **Tuerca del cubo floja**: Arandela de seguridad del cubo: Reusas la arandela de seguridad o no doblas su lengüeta. → Tuerca del cubo: La tuerca se afloja con la vibración. → Cubo del embrague: El cubo toma juego en el eje y golpea los discos.

## Cuándo
- Cambiar aceite del motor: A los 1.000 km y luego cada 3.000 km. Baña el clutch: 10W-40 JASO MA; 1,00 L (1,10 L con filtro). · Manual del propietario XTZ150 (Incolmotos, rev. may-2025), cuadro general de mantenimiento pp. 6-4 a 6-6, fila 24. Seguro
- Revisar discos y resortes: Si el clutch patina. Con los límites del manual de servicio. · Práctica de taller; límites: manual de servicio (sin dato aquí). Aprox.

## Fuentes y certezas
- Seguro: Catálogo de partes XTZ150 BBL1 (Colombia, 2019), fig. 12 «Embrague» (p. 21): números, nombres, cantidades y códigos (5 discos de fricción, 4 de acero, 4 resortes).
- Seguro: Aceite 10W-40 JASO MA, 1,00 L (1,10 L con filtro), a los 1.000 km y cada 3.000 km: manual del propietario XTZ150 (Incolmotos, rev. may-2025), cuadro general de mantenimiento pp. 6-4 a 6-6, fila 24.
- Seguro: Palanca de empuje a la izquierda: plano de la fig. 12 (la varilla larga atraviesa el eje de la caja hasta la palanca) y fotos de la moto (cadena y piñón a la izquierda).
- Aprox.: Proporciones del dibujo: adaptadas de otra lámina de clutch de TallerYa; no se midió una pieza real.
- Aprox.: Torques, límites de discos, resortes y varilla, juego de la manigueta: sin dato (no hay manual de servicio de la XTZ150 en texto).

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `XTZ150.pdf` (manual de propietario, sin torques de chasis ni motor; 102 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 94 (impresa 13-5, 2 piezas), 96 (impresa 13-7, 1 piezas), 97 (impresa 13-8, 3 piezas)
  claves buscadas: arandela, campana, chaveta, clutch, discos, embrague, esfera, palanca, piñón, placa, plato, resorte, resortes, retén, rodamiento, seguro, tornillos, tuerca, varilla · para más: `buscar_manual.py xtz150-bbl1 "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Torques (plato, cubo, piñón primario), límites de discos, resortes y varilla, y juego de la manigueta: manual de servicio XTZ150.
- Tapa derecha, tapa del piñón y cable del clutch van en otras figuras.
- Sin 3D propio de la palanca de empuje (va con la forma común de pasador).
