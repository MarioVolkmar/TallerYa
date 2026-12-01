<!-- json a2059f5872d1 -->
# Revisión rápida · nmax-fig4

Árbol de levas y cadena · Yamaha NMAX 155 · catálogo nmax-bbe4 fig. 4 · página `motor/nmax-fig4.html`

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 3 avisos.
  - aviso: armado transparente: 2·2 y 13·13 muy juntos (0.8 px de radio); solo se ven al tocar la pieza
  - aviso: regresión: «cadena» aparecía 45 vez(es) antes de la corrección y ahora 44; revisa que no se perdiera un aviso o un paso
  - aviso: funciona[2]: «dos levas», pero el catálogo trae 1
- Medición: Bloqueantes: ninguno · Medible APRUEBA · Notas estimadas (criterios medibles): 6: 5 · 8: 4.7 · 9: 5.0 · 10: 5.0 · 11: 4.8 · 12: 4.8  → promedio 4.88

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 Árbol de levas ×1 · 2 O-ring del árbol de levas ×1 · 3 Rodamiento del árbol de levas ×1 · 4 Piñón del árbol con descompresor ×1 · 5 Leva del descompresor ×1 · 6 Tornillo del piñón ×1 · 7 Cadena de distribución ×1 · 8 Guía fija de la cadena ×1 · 9 Guía móvil de la cadena ×1 · 10 Perno de la guía móvil ×1 · 11 Tensor de la cadena ×1 · 12 Empaque del tensor ×1 · 13 Tornillos del tensor ×2

## Grupos (nombre (id); tornillería aparte)
- **Tensor y su empaque** [tensor]: Tensor de la cadena (11), Empaque del tensor (12) · Tornillos del tensor (13)
- **Piñón y descompresor** [pinon]: Piñón del árbol con descompresor (4) · Tornillo del piñón (6)
- **Árbol de levas** [arbol]: Árbol de levas (1), Leva del descompresor (5), O-ring del árbol de levas (2), Rodamiento del árbol de levas (3)
- **Cadena y guías** [cadena]: Cadena de distribución (7), Guía fija de la cadena (8), Guía móvil de la cadena (9) · Perno de la guía móvil (10)

## Desarme
1. PMS y tornillo del piñón. Motor frío. Quita la tapa de la culata (fig. 1) y gira el cigüeñal al PMS de compresión (pistón arriba): marca del piñón (4) con la de la culata. Sostén el cigüeñal (rotor o polea de la CVT) y afloja, sin sacar, el tornillo (6).
2. Tensor. Suelta el tapón y los dos tornillos (13) y saca el tensor (11) con su empaque (12). Al armar: empaque nuevo, émbolo recogido; suéltalo montado y pon el tapón. Luego tornillo (6) al torque del manual de servicio (cigüeñal sostenido), dos vueltas y marcas en PMS.
3. Piñón. Amarra la cadena (7) con alambre (que no caiga) y saca el tornillo (6) y el piñón (4) con el contrapeso del descompresor. Al armar: marcas en PMS, cadena tensa del lado de la guía fija y tornillo a mano; el torque va en el paso 2, ya con el tensor.
4. Árbol de levas. Con los balancines y su placa fuera (fig. 3), saca el árbol (1) con la leva del descompresor (5), rodamiento (3) y o-ring (2). Al armar: o-ring nuevo, aceite de motor en levas y apoyos, y holgura de válvulas en frío.
5. Guías y cadena (taller). La guía fija (8) sale con la culata fuera (fig. 1); quitando la tapa que cubre el piñón del cigüeñal (aprox.), suelta el perno (10) y saca la móvil (9) y la cadena (7). Al armar: con cadena nueva, revisa guías y tensor y cambia los gastados.

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **1 · Árbol de levas** · cambia · taller · CAMSHAFT ASSY 1 · 1 pieza · aprox.: sirve, sintomas, fallas, porque, que
  - que: El eje de acero con tres levas que abren las válvulas: una de escape y dos de admisión (baja y alta) para el VVA (la distribución variable de Yamaha), que pasa a la leva alta en altas revoluciones. Lleva metida la leva del descompresor (5). Va en la culata y lo mueve el piñón (4).
  - sirve: Abre y cierra las válvulas en el momento justo: da una vuelta por cada dos del cigüeñal.
  - porque: Una leva gastada o picada no se rellena: el árbol va nuevo y se revisan los balancines (fig. 3) que trabajan contra él. Al armar: aceite de motor en levas y apoyos.
  - cuando: Holgura de válvulas: a los 1.000 km y luego cada 6.000 km o 6 meses, en frío y en el taller. Aceite a los 1.000 km, a los 5.000 km siguientes y luego cada 6.000 km.
  - fallas: desgaste: Aceite viejo o bajo gasta las puntas de leva y los apoyos.; maluso: Holgura de válvulas sin revisar golpea el árbol y lo pica.; calor: Un recalentamiento sin aceite lo raya y lo pega a la culata.
  - sintomas: Tic-tac metálico arriba del motor que sube con las revoluciones.; Pierde fuerza y prende mal aunque la bujía esté bien.; Rayas o picaduras en el árbol al destapar.
  - arrastra: Leva gastada → la válvula abre menos → el motor respira mal y pierde fuerza.
  - conecta: 4, 3, 7, 5 · efectos: 0
- **2 · O-ring del árbol de levas** · cambia · taller · O-RING · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El anillo de caucho que viene con el árbol de levas (1), en la punta del lado del rodamiento (3).
  - sirve: Sella esa punta para que el aceite no se salga por ahí.
  - porque: Cada vez que saques el árbol va nuevo y untado de aceite: es barato y uno viejo bota aceite.
  - cuando: Cuando saques el árbol de levas.
  - fallas: edad: El caucho se endurece con el calor y deja de sellar.; maluso: Se pellizca si se monta seco.
  - sintomas: Aceite alrededor de la punta del árbol, en la culata.
  - arrastra: O-ring duro → bota aceite → baja el nivel del motor.
  - conecta: 1, 3 · efectos: 0
- **3 · Rodamiento del árbol de levas** · cambia · taller · BEARING · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El rodamiento de bolas que sostiene la punta del árbol de levas (1) en la culata, del lado contrario al piñón (4).
  - sirve: Deja girar el árbol suave y sin juego.
  - porque: Con ruido o juego va nuevo: un rodamiento no se repara.
  - cuando: Revísalo cuando saques el árbol de levas.
  - fallas: desgaste: Con los km se le gastan las pistas.; edad: Aceite viejo o sucio lo raya.
  - sintomas: Zumbido o ruido de rodamiento arriba del motor.; Juego al mover el árbol con la mano.
  - arrastra: Rodamiento con juego → el árbol baila → la cadena y el árbol se gastan antes.
  - conecta: 1, 2 · efectos: 0
- **4 · Piñón del árbol con descompresor** · cambia · taller · DECOMPRESSION ASSY · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando, que
  - que: La rueda dentada que recibe la cadena (7) y mueve el árbol de levas (1). Trae el descompresor: un contrapeso con resorte que hace girar la leva (5) metida en el árbol. Tiene una marca para el PMS (punto muerto superior: pistón arriba, al final de la compresión).
  - sirve: Pasa el giro de la cadena al árbol. Al dar arranque, el descompresor afloja la compresión para que el motor gire suave.
  - porque: Con dientes en punta va nuevo, junto con la cadena; con el descompresor dañado también va nuevo (viene en el conjunto). Al armar: marca en el PMS de compresión, tensor puesto, tornillo al torque del manual de servicio y dos vueltas al cigüeñal para revisar las marcas.
  - cuando: Revísalo cuando cambies la cadena de distribución.
  - fallas: desgaste: Una cadena estirada le gasta los dientes.; edad: El resorte del descompresor se cansa o el contrapeso se pega con aceite sucio.
  - sintomas: Arranque pesado o que golpea al dar arranque (descompresor pegado).; Dientes en punta o brillantes.
  - arrastra: Descompresor pegado → no afloja la compresión → arranque pesado y se esfuerza el motor de arranque.
  - conecta: 7, 5, 6, 1 · efectos: 0
- **5 · Leva del descompresor** · cambia · taller · CAM, DECOMPRESSION · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando, que
  - que: La leva chica metida en el árbol (1), al lado de la leva de escape, que el contrapeso del descompresor (4) hace girar: al dar arranque levanta apenas, por su balancín, la válvula de escape durante la compresión.
  - sirve: Hace que el motor gire suave al arrancar. Con el motor andando, el contrapeso la retira y deja de actuar.
  - porque: Gastada o trabada va nueva; el catálogo trae dos códigos que sirven igual.
  - cuando: Revísala cuando saques el árbol de levas: sale metida en él.
  - fallas: desgaste: El roce la gasta en la punta.; edad: Se traba con aceite sucio.
  - sintomas: Arranque pesado o golpe al dar arranque.; Pierde compresión en marcha si se queda trabada actuando.
  - arrastra: Leva trabada actuando → la válvula no cierra del todo → baja la compresión y pierde fuerza.
  - conecta: 4, 1 · efectos: 0
- **6 · Tornillo del piñón** · reutiliza · taller · BOLT · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El tornillo con brida que sujeta el piñón (4) al árbol de levas (1).
  - sirve: Aprieta el piñón contra el árbol para que giren como uno.
  - porque: Sano se vuelve a usar; con la rosca dañada va nuevo (el catálogo trae dos códigos que sirven igual). Aflójalo antes de sacar el tensor, con el cigüeñal sostenido (rotor o polea de la CVT). Al armar: con las marcas en PMS y el tensor puesto, al torque del manual de servicio.
  - cuando: Cuando saques el piñón.
  - fallas: maluso: Sin el apriete del manual se afloja y el piñón juega.; desgaste: La rosca se daña si se aprieta de más.
  - sintomas: Tic metálico arriba si se afloja.
  - arrastra: Tornillo flojo → el piñón juega → la distribución se corre.
  - conecta: 4, 1 · efectos: 0
- **7 · Cadena de distribución** · cambia · taller · CHAIN (DID SCR-0404 SV) · 1 pieza · aprox.: sirve, sintomas, fallas, porque
  - que: La cadena que une el piñón del cigüeñal con el piñón del árbol de levas (4). Corre entre la guía fija (8) y la guía móvil (9), que el tensor (11) empuja.
  - sirve: Mueve el árbol de levas al ritmo del cigüeñal para que las válvulas abran a tiempo.
  - porque: Estirada va nueva, junto con las guías y el tensor si están gastados. Si salta un diente, las válvulas pueden tocar el pistón: no la uses con ruido fuerte.
  - cuando: Aceite a los 1.000 km, a los 5.000 km siguientes y luego cada 6.000 km (aviso OIL, pág. 6-7; 10W-40 y 0,90 L, pág. 11-1; manual del propietario B6Y4, otra versión). Revísala si suena.
  - fallas: desgaste: Con los km se estira: los pasadores se gastan.; edad: Aceite viejo o bajo la gasta más rápido.; maluso: Pasar de los cambios de aceite acelera el estiramiento.
  - sintomas: Ruido de cadena (traqueteo) en mínimo y al soltar el acelerador.; Ruido que baja cuando el motor calienta y vuelve en frío.; Motor que pierde fuerza o no prende si saltó un diente.
  - arrastra: Cadena estirada → el tensor llega al final → la cadena golpea las guías y puede saltar un diente.
  - conecta: 4, 8, 9, 11 · efectos: 0
- **8 · Guía fija de la cadena** · cambia · taller · GUIDE, STOPPER 1 · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El patín recto, metido en el túnel de la cadena del cilindro y sujeto arriba por la culata, que guía el tramo de la cadena (7) que no lleva el tensor.
  - sirve: Mantiene la cadena en su carril y le quita el golpeteo.
  - porque: Con surcos hondos o rajada va nueva, junto con la cadena.
  - cuando: Revísala cuando cambies la cadena.
  - fallas: desgaste: La cadena le come el patín.; edad: El plástico se endurece y se raja con el calor.
  - sintomas: Traqueteo de cadena.; Pedacitos de plástico en el filtro o el colador de aceite.
  - arrastra: Guía rota → pedazos en el aceite → tapan el colador y la cadena golpea.
  - conecta: 7, 9 · efectos: 0
- **9 · Guía móvil de la cadena** · cambia · taller · GUIDE, STOPPER 2 · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El patín curvo que gira sobre su perno (10) y sobre el que empuja el tensor (11) para tensar la cadena (7).
  - sirve: Pasa el empuje del tensor a la cadena para que no quede floja.
  - porque: Con surcos o rajada va nueva, con la cadena y la guía fija.
  - cuando: Revísala cuando cambies la cadena.
  - fallas: desgaste: La cadena le gasta el patín.; edad: El plástico se raja con el calor.
  - sintomas: Traqueteo de cadena.; Surcos hondos en el patín.
  - arrastra: Guía gastada → el tensor sale más → la cadena queda floja antes.
  - conecta: 7, 10, 11 · efectos: 0
- **10 · Perno de la guía móvil** · reutiliza · taller · BOLT · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El perno con brida en el que pivota la guía móvil (9), en la punta del lado del cigüeñal.
  - sirve: Sostiene la guía y la deja girar.
  - porque: Sano se vuelve a usar. Al armar: torque del manual de servicio.
  - cuando: Cuando saques la guía móvil.
  - fallas: maluso: Sin el apriete del manual se afloja.
  - sintomas: Traqueteo si se afloja.
  - arrastra: Perno flojo → la guía baila → la cadena golpea.
  - conecta: 9 · efectos: 0
- **11 · Tensor de la cadena** · cambia · taller · TENSIONER ASSY, CAM CHAIN · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando, que
  - que: El tensor automático que va atornillado al cilindro: un émbolo con resorte que empuja la guía móvil (9) y solo avanza.
  - sirve: Recoge solo la holgura que gana la cadena (7) con los km, para que no suene ni salte.
  - porque: Si no sostiene el émbolo va nuevo; si está al final de su recorrido, la cadena está estirada. Al armar: empaque nuevo; sin el tapón, recoge el émbolo girándolo a tope con un destornillador delgado (aprox., práctica de taller en Yamaha), monta el tensor y suelta el destornillador.
  - cuando: Revísalo si la cadena suena.
  - fallas: desgaste: El trinquete se gasta y deja que el émbolo se devuelva.; edad: Se pega con aceite sucio.
  - sintomas: Traqueteo de cadena aunque la cadena esté bien.; El émbolo ya no avanza o se devuelve al empujarlo.
  - arrastra: Tensor pegado → la cadena queda floja → golpea las guías y puede saltar un diente.
  - conecta: 9, 7, 12, 13 · efectos: 0
- **12 · Empaque del tensor** · cambia · taller · GASKET, TENSIONER CASE · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El empaque delgado entre el tensor (11) y el cilindro.
  - sirve: Sella para que el aceite del motor no se salga por el tensor.
  - porque: Cada vez que saques el tensor va nuevo.
  - cuando: Cuando saques el tensor.
  - fallas: edad: Se aplasta y deja de sellar.
  - sintomas: Aceite alrededor del tensor.
  - arrastra: Empaque viejo → bota aceite → baja el nivel.
  - conecta: 11, 13 · efectos: 0
- **13 · Tornillos del tensor** · reutiliza · taller · BOLT, FLANGE DEEP RECESS · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Los dos tornillos con brida que sujetan el tensor (11) al cilindro.
  - sirve: Aprietan el tensor y su empaque (12).
  - porque: Sanos se vuelven a usar. Al armar: parejos y al torque del manual de servicio.
  - cuando: Cuando saques el tensor.
  - fallas: maluso: Apretados de más dañan la rosca del cilindro.
  - sintomas: Aceite alrededor del tensor si se aflojan.
  - arrastra: Tornillo flojo → el empaque no sella → bota aceite.
  - conecta: 11, 12 · efectos: 0

## Cómo funciona
1. 1 · El cigüeñal tira. El piñón chico del cigüeñal arrastra la cadena (7) y la cadena hace girar el piñón del árbol (4). Mira los dos puntos naranja: el del árbol va más despacio.
2. 2 · Media vuelta. El piñón del árbol (4) tiene el doble de dientes: por cada dos vueltas del cigüeñal (720°), el árbol de levas (1) da una (360°). Así cada válvula abre una vez por ciclo.
3. 3 · La leva abre. Cuando la leva de escape pasa, empuja su balancín (fig. 3) y este baja la válvula y la abre; al seguir girando, el resorte la cierra. En admisión hay dos levas: en altas, el VVA pasa a la alta, que abre más la válvula.
4. 4 · El tensor recoge. Con los km la cadena (7) se estira. El tensor (11) empuja la guía móvil (9) y recoge esa holgura solo. Si su émbolo llega al final, la cadena está estirada: va nueva y se revisan guías y tensor (taller).
5. 5 · Arranque suave. Al dar arranque, la leva del descompresor (5) deja la válvula de escape apenas abierta en la compresión: el motor gira fácil. Ya prendido, el contrapeso sale y deja de actuar.

## Si falla
- **Aceite viejo**: Cadena de distribución: Sin aceite limpio, los pasadores se gastan y la cadena se estira. → Tensor de la cadena: El tensor avanza hasta el final de su recorrido. → Guía móvil de la cadena: La cadena floja golpea la guía y le come el patín: traqueteo arriba del motor.
- **Tensor pegado**: Tensor de la cadena: El émbolo se pega y ya no empuja. → Cadena de distribución: La cadena queda floja y puede saltar un diente al desacelerar. → Piñón del árbol con descompresor: Si salta un diente, la distribución se corre: pierde fuerza o no prende.
- **Descompresor trabado**: Leva del descompresor: La leva del descompresor se traba recogida en el árbol con aceite sucio. → Piñón del árbol con descompresor: El contrapeso del piñón ya no la puede hacer girar: no afloja la compresión al dar arranque. → Árbol de levas: Sin el alivio, la válvula de escape queda cerrada en la compresión: el motor gira pesado y le cuesta prender.

## Cuándo
- Holgura de válvulas: Revisar y ajustar en frío a los 1.000 km y luego cada 6.000 km o 6 meses (en el taller). · Plan de la NMAX en TallerYa = manual del propietario NMAX 155 (B6Y4, 2022: otra versión de la BBE4), cuadro de mantenimiento (págs. 9-2 a 9-6, fila «Holgura de las válvulas») Seguro
- Aceite del motor: A los 1.000 km, a los 5.000 km siguientes y luego cada 6.000 km (aviso OIL): SAE 10W-40, API SG o más, JASO MA o MB; 0,90 L en el cambio. · Plan de la NMAX en TallerYa = manual del propietario NMAX 155 (B6Y4, 2022: otra versión de la BBE4), secciones «Aceite del motor» y «Especificaciones» Seguro
- Cadena, guías y tensor: Sin intervalo en el manual del propietario: revisar si suena la cadena. · Práctica de taller; no hay manual de servicio de la NMAX en la carpeta Aproximado

## Fuentes y certezas
- Seguro: Números, nombres, cantidades y códigos: catálogo de partes Yamaha NMAX 155 (BBE4, Colombia), fig. 4 «Camshaft & chain».
- Seguro: Holgura de válvulas en frío cada 6.000 km y aceite 10W-40 (0,90 L) cada 6.000 km: manual del propietario NMAX 155 (B6Y4, 2022: otra versión de la BBE4), cuadro de mantenimiento y especificaciones.
- Seguro: Aviso de aceite (OIL): a los 1.000 km, a los 5.000 km siguientes y luego cada 6.000 km (manual del propietario B6Y4, pág. 6-7).
- Aprox.: Dibujo simplificado de lado, con el cilindro acostado como en el plano y el árbol de levas hacia atrás desde el piñón para que se vean sus levas.
- Aprox.: Tres levas (VVA), piñón incluido en el conjunto del descompresor, procedimiento del tensor y orden del desarme: plano y práctica de taller (no hay manual de servicio de la NMAX en la carpeta).
- Aprox.: Torques del tornillo del piñón, del perno de la guía y de los tornillos del tensor: sin dato (manual de servicio).
- Aprox.: Fallas, síntomas y decisiones: práctica de taller.

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `yamaha-nmax-155-2022-B6Y4-manual-propietario.pdf` (manual de propietario, sin torques de chasis ni motor; 112 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 57 (impresa 7-3, 3 piezas), 70 (impresa 9-9, 3 piezas), 80 (impresa 9-19, 2 piezas), 93 (impresa 9-32, 3 piezas), 94 (impresa 9-33, 3 piezas), 102 (impresa 10-2, 2 piezas)
  claves buscadas: cadena, descompresor, empaque, levas, móvil, perno, piñón, rodamiento, tensor, tornillo, tornillos, árbol · para más: `buscar_manual.py nmax-bbe4 "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Torques del tornillo del piñón, del perno de la guía y del tensor, y límites de la cadena y de las levas: no hay manual de servicio de la NMAX.
- Procedimiento exacto del tensor (cómo se recoge el émbolo) y por dónde sale la cadena (lado del cigüeñal): confirmar con el manual de servicio.
- Catálogo: 5 min (pasó del doble) porque se hizo junto con la 2.ª revisión de nmax-fig17.
- 3D: solo el árbol de levas; la cadena no tiene 3D.
