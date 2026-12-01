<!-- json 46a693c4485f -->
# Revisión rápida · cb125f-carburador

Carburador · Honda CB 125F · catálogo honda-cb125f fig. E17-1 · página `motor/cb125f-carburador.html` · hermana `apache-carburador` (lo heredado sin cambio ya se revisó allá y va resumido)

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 3 avisos.
  - aviso: armado transparente: 10·10 y 7·7 muy juntos (6.1 px de radio); solo se ven al tocar la pieza
  - aviso: v2.grupos[cuerpo]: «Desarmar» no mueve 13
  - aviso: regresión: «caliente» aparecía 11 vez(es) antes de la corrección y ahora 9; revisa que no se perdiera un aviso o un paso
- Medición: - · 

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 GASKET SET ×1 · 2 Aguja y pulverizador ×1 · 3 Flotador ×1 · 4 Taza del carburador ×1 · 5 Tornillo de mezcla ×1 · 6 Tornillo del ralentí ×1 · 7 Platina de la aguja ×1 · 8 Válvula del cebador ×1 · 9 Válvula de corte de aire ×1 · 10 Resorte del pistón ×1 · 11 Calentador del carburador ×1 · 12 O-ring del drenaje ×1 · 13 Carburador completo ×1 · 14 Tapa del diafragma ×1 · 15 Pistón de vacío ×1 · 16 Soporte del cable ×1 · 17 Cuerpo del cebador ×1 · 18 Aguja del flotador ×1 · 19 Empaque de la taza ×1 · 20 Porta pulverizador ×1 · 21 Collar del calentador ×1 · 22 Boquerel de baja ×1 · 23 Manguera de drenaje ×1 · 24 Manguera de ventilación ×1 · 25 Empaque del cebador ×1 · 26 Arnés del calentador ×1 · 27 Tornillos de la tapa ×2 · 28 Tornillos de la válvula de corte ×2 · 29 Tornillos de la taza ×3 · 30 Tornillos del soporte ×2 · 31 Tornillos del cebador ×2 · 32 Abrazadera de la manguera de drenaje ×1 · 33 Abrazadera de la manguera de ventilación ×1 · 34 Boquerel de alta ×1

## Grupos (nombre (id); tornillería aparte)
- **Cuerpo, mangueras y soporte del cable** [cuerpo]: Carburador completo (13), Manguera de drenaje (23), Abrazadera de la manguera de drenaje (32), Manguera de ventilación (24), Abrazadera de la manguera de ventilación (33), Soporte del cable (16), Tornillos del soporte (30)
- **Tapa y resorte** [tapa]: Tapa del diafragma (14), Tornillos de la tapa (27), Resorte del pistón (10)
- **Pistón de vacío y aguja** [piston]: Pistón de vacío (15b), Pistón de vacío (15), Platina de la aguja (7), Aguja y pulverizador (2)
- **Taza, flotador y boquereles** [taza]: Taza del carburador (4), Empaque de la taza (19), Tornillos de la taza (29), O-ring del drenaje (12), Flotador (3), Aguja del flotador (18), Boquerel de alta (34), Porta pulverizador (20), Boquerel de baja (22)
- **Tornillos de mezcla y ralentí** [ajuste]: Tornillo de mezcla (5), Tornillo del ralentí (6)
- **Cebador** [cebador]: Cuerpo del cebador (17), Válvula del cebador (8), Empaque del cebador (25), Tornillos del cebador (31)
- **Válvula de corte de aire** [corte]: Válvula de corte de aire (9), Tornillos de la válvula de corte (28)
- **Calentador y su arnés** [calentador]: Calentador del carburador (11), Collar del calentador (21), Arnés del calentador (26)

## Desarme
1. Desmontarlo. Suelta el cable del acelerador y el conector del calentador (26). Motor frío, llave de gasolina cerrada, sin chispas, trapo: suelta la manguera del tanque y la del drenaje (23) con su abrazadera (32), el ducto y el múltiple. Al armar: que no gotee.
2. Soporte del cable. Quita los dos tornillos (30) y el soporte del cable (16) del acelerador. Al armar: el cable sin dobleces y con su juego libre.
3. Tapa. Quita los dos tornillos (27) sujetando la tapa (14) con el dedo: el resorte (10) la empuja. Levántala derecha. Al armar: el resorte centrado en el pistón y los tornillos parejos, sin pasarte.
4. Pistón de vacío. Sácalo tomándolo del pistón (15), nunca de la membrana: se rasga. Mírala contra la luz; con un poro, va el pistón completo. Al armar: la pestaña de la membrana en su muesca.
5. Aguja. Dentro del pistón, saca la platina (7) con su resorte y luego la aguja (2). Mírala recta y sin marcas. Al armar: la aguja en su asiento y la platina trabada.
6. Taza. Motor frío, sin chispas, trapo debajo: quita los tres tornillos (29) y baja la taza (4) con su empaque (19); el drenaje y su o-ring (12), solo si gotea. Al armar: empaque nuevo y que no gotee antes de prender.
7. Flotador. Saca el pasador del flotador (3) y levántalo con su aguja (18) colgada. Mira la punta: con un escalón o rayas no sella y la taza rebosa.
8. Boquereles. Desenrosca el boquerel de alta (34), el porta pulverizador (20) y el boquerel de baja (22); empuja el pulverizador hacia arriba y sácalo. Límpialos con limpiador y aire, nunca con alambre: agranda el orificio. Al armar: alta #108 y baja #38.
9. Ajuste. Cierra suave el tornillo de mezcla (5) contando las vueltas y sácalo; el tornillo del ralentí (6), solo si lo cambias. Al armar: mismas vueltas y ralentí a 1.400 ± 100 rpm con el motor caliente.
10. Cebador. Quita los dos tornillos (31) y saca el cuerpo del cebador (17) con su empaque (25) y la válvula (8). Al armar: empaque nuevo y que la palanca pase suave por sus posiciones y cierre del todo.
11. Corte de aire y calentador. Quita los dos tornillos (28) y la válvula de corte de aire (9): el resorte la empuja. El calentador (11) con su collar (21), solo si lo cambias. Con gafas, sopla los pasos con aire.

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **2 · Aguja y pulverizador** · cambia · media · NEEDLE SET, JET · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La aguja cónica que cuelga del pistón (15) y el pulverizador de bronce por donde entra la aguja; Honda los vende juntos.
  - sirve: Al subir con el pistón, la parte delgada de la aguja abre el pulverizador y deja pasar más gasolina a medio acelerador.
  - porque: Gastada o doblada va el juego nuevo; no se endereza.
  - cuando: Revísala cuando la moto tironee a medio acelerador o gaste de más.
  - fallas: desgaste: El roce gasta la aguja y el pulverizador y la mezcla se enriquece.; golpe: Doblada, roza y traba el pistón.
  - sintomas: Tironea o falla a medio acelerador.; Gasta más gasolina de lo normal.
  - arrastra: Aguja gastada → mezcla rica a medio acelerador → gasto y hollín en la bujía.
  - conecta: 15, 7, 20 · efectos: 0
- **3 · Flotador** · cambia · media · FLOAT SET · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El juego del flotador de plástico dentro de la taza (4), con su pasador.
  - sirve: Sube con la gasolina y empuja la aguja del flotador (18) para cerrar la entrada cuando la taza está llena.
  - porque: Con gasolina adentro o deformado va nuevo. El nivel se mide con el valor del manual de servicio. Motor frío, sin chispas cerca y revisa que no gotee antes de prender.
  - cuando: Revísalo si el carburador rebosa o al limpiarlo.
  - fallas: desgaste: Picado o con gasolina adentro, ya no flota.
  - sintomas: El carburador rebosa o gotea gasolina.; La moto se ahoga.
  - arrastra: Flotador pesado → taza rebosada → gasolina al motor o al piso.
  - conecta: 18, 4 · efectos: 0
- **4 · Taza del carburador** · reutiliza · media · CHAMBER SET, FLOAT · 1 pieza · trae el tornillo de drenaje · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La taza (cuba) de abajo, con su tornillo de drenaje, donde se guarda la gasolina con el flotador (3).
  - sirve: Guarda la gasolina al nivel justo para los boquereles; por el drenaje la vacías sin desarmar.
  - porque: Se limpia y se vuelve a usar; rajada, va nueva. Motor frío, sin chispas cerca y revisa que no gotee antes de prender.
  - cuando: Límpiala cada vez que limpies el carburador.
  - fallas: mugre: El agua y la mugre se asientan en el fondo.; golpe: Un golpe la raja.
  - sintomas: (heredado); Mugre o agua en el fondo.
  - arrastra: Agua en el fondo de la taza → boquerel tapado → la moto se apaga.
  - conecta: 3, 19, 29, 12 · efectos: 0
- **5 · Tornillo de mezcla** · reutiliza · taller · SCREW SET A · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El juego del tornillo de mezcla del ralentí, con su resorte, su arandela y su o-ring; va en el costado del cuerpo.
  - sirve: Regula cuánta mezcla pasa en ralentí: es el ajuste fino que se hace con el motor caliente.
  - porque: Se vuelve a usar con la punta sana; el ajuste de vueltas va según el manual de servicio.
  - cuando: Ajústalo solo si el ralentí falla después de limpiar el carburador.
  - fallas: maluso: Se aprieta a fondo con fuerza y se daña la punta y su asiento.; fatiga: El o-ring se endurece y entra aire.
  - sintomas: Ralentí inestable o que se cae.; Petardeo al soltar el acelerador.
  - arrastra: Tornillo mal ajustado → mezcla pobre en ralentí → petardeo al soltar.
  - conecta: 22, 6 · efectos: 0
- **6 · Tornillo del ralentí** · reutiliza · media · SCREW SET B · 1 pieza · aprox.: sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: Fija qué tan abierta queda la mariposa con el acelerador suelto: con él se pone el ralentí en 1.400 ± 100 rpm con el motor caliente.
  - porque: Se vuelve a usar; si el ralentí no se sostiene, busca la causa antes de subirlo.
  - cuando: Revisa el ralentí con el motor caliente.
  - fallas: maluso: Lo suben para tapar otra falla, como el boquerel de baja tapado.
  - sintomas: El ralentí está muy alto o la moto se apaga al soltar.
  - arrastra: Ralentí bajo → se apaga en los semáforos.
  - conecta: 5, 13 · efectos: 0
- **7 · Platina de la aguja** · reutiliza · media · PLATE SET, VALVE · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La pieza que traba la aguja (2) por dentro del pistón (15); viene con su resorte pequeño.
  - sirve: Mantiene la aguja apretada en su asiento para que suba y baje con el pistón sin bailar.
  - porque: Se vuelve a usar si traba firme; si no, va el juego nuevo.
  - cuando: Revísala cuando saques la aguja.
  - fallas: maluso: Se pierde o se arma sin su resorte.
  - sintomas: Tironeo a medio acelerador.; La aguja baila o se sale del pistón.
  - arrastra: Platina suelta → aguja que baila → tironeo a medio acelerador.
  - conecta: 2, 15 · efectos: 0
- **8 · Válvula del cebador** · repara · media · VALVE SET, STARTER · 1 pieza · aprox.: sirve, sintomas, fallas, porque
  - que: El émbolo del cebador con su palanca, la del estrangulador, que va en el carburador.
  - sirve: Al activar el estrangulador, sube y abre el paso del cebador; al cerrarlo, lo tapa.
  - porque: Se limpia; gastada o pegada, va el juego nuevo.
  - cuando: Apenas prenda, pásala a la mitad y ciérrala del todo en unos 15 segundos; con frío, cuando el motor responda. Con 35 °C o más no se usa.
  - fallas: maluso: Se deja activado con el motor caliente.; mugre: Se pega y no cierra del todo.
  - sintomas: No prende en frío.; Con el motor caliente, gasta más y echa humo negro.
  - arrastra: Estrangulador olvidado → mezcla rica → bujía con hollín.
  - conecta: 17, 25 · efectos: 0
- **9 · Válvula de corte de aire** · cambia · media · VALVE SET, AIR CUT · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La tapa redonda del costado con su membrana y su resorte adentro; Honda la vende como juego.
  - sirve: Al soltar el acelerador de golpe, el vacío la cierra y corta el aire del ralentí: la mezcla se enriquece un instante y no petardea el escape.
  - porque: Con la membrana rajada va el juego nuevo.
  - cuando: Revísala si petardea al soltar el acelerador.
  - fallas: desgaste: La membrana se raja o se endurece.
  - sintomas: Petardea por el escape al soltar el acelerador.; Ralentí que tarda en bajar.
  - arrastra: Membrana rajada → no corta el aire → petardeo al soltar.
  - conecta: 28, 5 · efectos: 0
- **10 · Resorte del pistón** · reutiliza · media · SPRING, COMPRESSION COIL · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El resorte largo entre la tapa (14) y el pistón de vacío (15).
  - sirve: Empuja el pistón hacia abajo: así solo sube cuando hay vacío suficiente, y baja solo al soltar el acelerador.
  - porque: (heredado)
  - cuando: Revísalo cuando saques el pistón.
  - fallas: (heredado)
  - sintomas: (heredado); Responde lento al soltar.
  - arrastra: Resorte vencido → el pistón sube de golpe → la moto se ahoga al acelerar.
  - conecta: 14, 15 · efectos: 0
- **11 · Calentador del carburador** · cambia · taller · HEATER ONLY · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La resistencia eléctrica roscada en el cuerpo, con su arnés (26).
  - sirve: Calienta el cuerpo para que no se forme hielo dentro del paso con aire frío y húmedo.
  - porque: Se mide con el multímetro; quemado va nuevo.
  - cuando: Revísalo si la moto falla solo con frío y humedad.
  - fallas: eléctrica: Se quema la resistencia o se suelta el conector.
  - sintomas: Con frío y humedad, se apaga o falla en ralentí.
  - arrastra: Calentador quemado → hielo en el paso → la moto se apaga en clima frío.
  - conecta: 26, 21 · efectos: 0
- **12 · O-ring del drenaje** · cambia · media · O-RING · 1 pieza · también en el kit ref. 1 (juego de empaques, 16010-KSP-911) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El o-ring pequeño del tornillo de drenaje de la taza (4).
  - sirve: Sella el drenaje para que no gotee.
  - porque: Va nuevo si gotea o si lo sacas: es barato. Motor frío, sin chispas cerca y revisa que no gotee antes de prender.
  - cuando: Cámbialo cuando el drenaje gotee.
  - fallas: fatiga: Se aplasta y se corta con los años.
  - sintomas: Gotea por el tornillo de drenaje.
  - arrastra: O-ring cortado → goteo por el drenaje → gasolina en el piso.
  - conecta: 4 · efectos: 0
- **13 · Carburador completo** · repara · taller · CARBURETOR ASSY.(AVK3BY A) · 1 pieza · se vende armado; las demás refs. son sus repuestos · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El carburador Keihin «AVK3BY A» armado: el cuerpo de aluminio con el paso del aire, la mariposa, la mitad de abajo de la cámara del diafragma y los pasos de los boquereles.
  - sirve: Mezcla el aire con la gasolina: el acelerador abre la mariposa y el vacío dosifica el resto por los pasos finos del cuerpo.
  - porque: Se limpia con limpiador y aire; con una rosca o la cámara dañada, va el carburador completo. Motor frío, sin chispas cerca y revisa que no gotee antes de prender.
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 4, 15, 34, 5 · efectos: 0
- **14 · Tapa del diafragma** · reutiliza · media · TOP · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: Encierra el vacío encima de la membrana y le da apoyo al resorte (10) que empuja el pistón (15) hacia abajo.
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado); Grieta o golpe en la tapa.
  - arrastra: Tapa rajada → el pistón no sube → la moto se queda sin fuerza arriba.
  - conecta: 27, 10, 15 · efectos: 0
- **15 · Pistón de vacío** · cambia · media · PISTON COMP., VACUUM · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El pistón (la campana) que sube y baja dentro de la torre, con su membrana de caucho arriba y la aguja (2) abajo. Se vende completo, con la membrana.
  - sirve: El vacío del paso del aire lo levanta contra el resorte (10): abre el paso y sube la aguja, así la gasolina sigue al aire que pide el motor.
  - porque: Con la membrana rajada, porosa o dura va el pistón completo: la membrana no se vende sola en este catálogo.
  - cuando: Revísalo contra la luz cada vez que limpies el carburador.
  - fallas: desgaste: La membrana se reseca, se raja o se le abre un poro.; maluso: Sacarlo tirando de la membrana la rasga.
  - sintomas: La moto va bien despacio, pero no pasa de media y se ahoga a fondo.; Ralentí inestable que sube y baja.
  - arrastra: Membrana rajada → el pistón no sube → la moto no pasa de media.
  - conecta: 10, 2, 14 · efectos: 0
- **16 · Soporte del cable** · reutiliza · media · STAY, WIRE · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La platina doblada de arriba del cuerpo, con dos tornillos (30): sostiene la funda del cable del acelerador.
  - sirve: Fija la funda para que el cable abra la mariposa sin juego de más.
  - porque: Se endereza o se cambia si está doblado.
  - cuando: Revísalo cuando ajustes el juego del acelerador.
  - fallas: golpe: Se dobla y el cable queda torcido.
  - sintomas: Acelerador con juego de más o que no vuelve solo.
  - arrastra: Soporte doblado → cable torcido → el acelerador no vuelve solo.
  - conecta: 30, 13 · efectos: 0
- **17 · Cuerpo del cebador** · repara · media · BODY COMP., BYSTARTER · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La caja pequeña del costado del cuerpo, con dos tornillos (31): guarda la válvula del cebador (8).
  - sirve: Lleva un paso aparte de mezcla rica para el arranque en frío.
  - porque: Se limpia con limpiador y aire; rajado, va nuevo.
  - cuando: Revísalo si no prende en frío.
  - fallas: mugre: Su paso se tapa con barniz.; golpe: Se raja por un golpe.
  - sintomas: No prende en frío aunque actives el estrangulador.
  - arrastra: Paso del cebador tapado → no prende en frío → batería descargada de tanto intentar.
  - conecta: 8, 25, 31 · efectos: 0
- **18 · Aguja del flotador** · cambia · media · VALVE COMP., FLOAT · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La válvula con punta de caucho que cuelga del flotador (3).
  - sirve: (heredado)
  - porque: Con la punta marcada va nueva: no se lija. Motor frío, sin chispas cerca y revisa que no gotee antes de prender.
  - cuando: Revísala si el carburador rebosa.
  - fallas: desgaste: La punta se marca y ya no cierra.; mugre: Una basura entre la punta y el asiento la deja abierta.
  - sintomas: Gotea por la manguera de drenaje con la moto quieta.; Se ahoga después de estar parada.
  - arrastra: Aguja que no cierra → rebose → gasolina en el aceite del motor.
  - conecta: 3, 4 · efectos: 0
- **19 · Empaque de la taza** · cambia · media · GASKET, FLOAT CHAMBER · 1 pieza · también en el kit ref. 1 (juego de empaques, 16010-KSP-911) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: Va nuevo cada vez que bajes la taza: el aplastado no vuelve a sellar. Motor frío, sin chispas cerca y revisa que no gotee antes de prender.
  - cuando: Cámbialo cada vez que destapes la taza.
  - fallas: fatiga: Se aplasta y se endurece con el calor.
  - sintomas: (heredado)
  - arrastra: Empaque duro → goteo → gasolina sobre el motor caliente.
  - conecta: 4, 29 · efectos: 0
- **20 · Porta pulverizador** · repara · media · HOLDER, NEEDLE JET · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La pieza de bronce que sostiene el pulverizador; abajo se le enrosca el boquerel de alta (34).
  - sirve: Une el boquerel de alta con el pulverizador para que la gasolina suba hasta la aguja (2).
  - porque: Se limpia con limpiador y aire; con la rosca barrida, va nuevo.
  - cuando: Límpialo junto con los boquereles.
  - fallas: mugre: Sus agujeros se tapan con barniz.; maluso: Se barre la rosca al apretar de más.
  - sintomas: Se ahoga a fondo aunque el boquerel esté limpio.
  - arrastra: Porta pulverizador tapado → poca gasolina a fondo → la moto se queda.
  - conecta: 34, 2 · efectos: 0
- **21 · Collar del calentador** · reutiliza · media · COLLAR, SETTING · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Un collar pequeño que va con el calentador (11), según el plano.
  - sirve: El catálogo no dice para qué es; por su lugar, asienta el calentador en el cuerpo.
  - porque: Se vuelve a usar si está sano.
  - cuando: Revísalo cuando cambies el calentador.
  - fallas: maluso: Se pierde al cambiar el calentador.
  - sintomas: Sin síntoma propio.
  - arrastra: Collar perdido → calentador mal asentado → falla en frío.
  - conecta: 11 · efectos: 0
- **22 · Boquerel de baja** · repara · media · JET, SLOW, #38 · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El chiclé delgado #38 que alimenta el ralentí; se ve al bajar la taza (4).
  - sirve: Da la gasolina del ralentí y de la salida desde parado.
  - porque: Se limpia con limpiador y aire, nunca con alambre; si no pasa el aire, va uno nuevo del mismo número (#38).
  - cuando: Míralo si el ralentí falla o la moto estuvo parada mucho tiempo con gasolina.
  - fallas: mugre: Su orificio es muy fino: la gasolina vieja lo tapa primero que a todos.
  - sintomas: No sostiene el ralentí o se apaga al soltar el acelerador.; Le cuesta arrancar en frío.
  - arrastra: Boquerel de baja tapado → la moto se apaga en el semáforo.
  - conecta: 5, 4 · efectos: 0
- **23 · Manguera de drenaje** · cambia · media · TUBE · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La manguera delgada que baja de la taza (4), con su abrazadera (32).
  - sirve: Lleva la gasolina que drenas, o la que rebosa, lejos del motor.
  - porque: Rajada o dura, va nueva. Motor frío, sin chispas cerca y revisa que no gotee antes de prender.
  - cuando: Revísala cada vez que limpies el carburador.
  - fallas: fatiga: Se endurece y se raja.
  - sintomas: Gotea gasolina sobre el motor.
  - arrastra: Manguera rajada → gasolina sobre el motor caliente → riesgo de incendio.
  - conecta: 4, 32 · efectos: 0
- **24 · Manguera de ventilación** · cambia · media · TUBE COMP., AIR VENT · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La manguera que sale de arriba del cuerpo, con su abrazadera (33).
  - sirve: Deja respirar la taza para que la gasolina baje pareja.
  - porque: Tapada o rajada, va nueva.
  - cuando: Revísala cada vez que limpies el carburador.
  - fallas: fatiga: Se tapa o se dobla.
  - sintomas: Se ahoga o falla al acelerar.
  - arrastra: Manguera doblada → la taza no respira → mezcla que cambia.
  - conecta: 33, 13 · efectos: 0
- **25 · Empaque del cebador** · cambia · media · GASKET, BYSTARTER · 1 pieza · también en el kit ref. 1 (juego de empaques, 16010-KSP-911) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El empaque entre el cuerpo del cebador (17) y el cuerpo del carburador.
  - sirve: Sella la unión para que no entre aire ni salga gasolina.
  - porque: Va nuevo cada vez que quites el cebador. Motor frío, sin chispas cerca y revisa que no gotee antes de prender.
  - cuando: Cámbialo cuando desarmes el cebador.
  - fallas: fatiga: Se aplasta con los años.
  - sintomas: Ralentí inestable.; Olor a gasolina en el costado.
  - arrastra: Empaque aplastado → entra aire → ralentí inestable.
  - conecta: 17, 8 · efectos: 0
- **26 · Arnés del calentador** · cambia · media · SUB HARNESS, CARBURETOR HEATER · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El cable con conector que lleva corriente al calentador (11).
  - sirve: Une el calentador con la instalación eléctrica de la moto.
  - porque: Con el cable roto va nuevo; el conector se limpia.
  - cuando: Revísalo si el calentador no calienta.
  - fallas: eléctrica: Conector sulfatado o cable roto.
  - sintomas: El calentador no calienta.
  - arrastra: Conector sulfatado → calentador sin corriente → falla en frío.
  - conecta: 11 · efectos: 0
- **27 · Tornillos de la tapa** · reutiliza · media · SCREW, PAN, 4X8 · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: Aprietan la tapa contra el borde de la membrana del pistón (15) para que la cámara no pierda vacío.
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: Tapa floja: el pistón sube a medias y la moto no pasa de media.
  - arrastra: (heredado)
  - conecta: 14, 15 · efectos: 0
- **28 · Tornillos de la válvula de corte** · reutiliza · media · SCREW, PAN, 4X10 · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Dos tornillos que sujetan la válvula de corte de aire (9) al cuerpo.
  - sirve: Aprietan la tapa parejo contra la membrana.
  - porque: Se vuelven a usar con la cabeza sana.
  - cuando: Revísalos cuando quites la válvula.
  - fallas: maluso: Apretados de más barren la rosca.
  - sintomas: Petardeo al soltar el acelerador.
  - arrastra: Tornillo flojo → la válvula pierde vacío → petardeo.
  - conecta: 9 · efectos: 0
- **29 · Tornillos de la taza** · reutiliza · media · SCREW, PAN, 4X12 · 3 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Tres tornillos que sujetan la taza (4) al cuerpo.
  - sirve: (heredado)
  - porque: Se vuelven a usar si la cabeza no está barrida; apriétalos en cruz.
  - cuando: Revísalos cada vez que bajes la taza.
  - fallas: maluso: Apretados de más barren la rosca o tuercen la taza.
  - sintomas: (heredado)
  - arrastra: Tornillo flojo → la taza gotea → gasolina sobre el motor.
  - conecta: 4, 19 · efectos: 0
- **30 · Tornillos del soporte** · reutiliza · media · SCREW, PAN, 5X12 · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Dos tornillos que sujetan el soporte del cable (16) al cuerpo.
  - sirve: Mantienen firme el soporte.
  - porque: Se vuelven a usar con la cabeza sana.
  - cuando: Revísalos cuando quites el soporte.
  - fallas: maluso: Apretados de más barren la rosca.
  - sintomas: El soporte se mueve.
  - arrastra: Tornillo flojo → el soporte se mueve → el acelerador cambia su juego.
  - conecta: 16 · efectos: 0
- **31 · Tornillos del cebador** · reutiliza · media · SCREW-WASHER, 5X12 · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Dos tornillos con arandela que sujetan el cuerpo del cebador (17).
  - sirve: Aprietan el cebador contra su empaque (25).
  - porque: Se vuelven a usar con la cabeza sana.
  - cuando: Revísalos cuando quites el cebador.
  - fallas: maluso: Apretados de más barren la rosca del cuerpo.
  - sintomas: El cebador se mueve o gotea por la unión.
  - arrastra: Tornillo flojo → aire por la unión → ralentí inestable.
  - conecta: 17, 25 · efectos: 0
- **32 · Abrazadera de la manguera de drenaje** · cambia · media · CLIP, TUBE(B8) · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La abrazadera pequeña de la manguera de drenaje (23).
  - sirve: Sujeta la manguera para que no se salga.
  - porque: Floja, va nueva: es barata.
  - cuando: Revísala cuando sueltes la manguera.
  - fallas: fatiga: Pierde presión.
  - sintomas: La manguera se suelta.
  - arrastra: Abrazadera floja → manguera suelta → goteo.
  - conecta: 23 · efectos: 0
- **33 · Abrazadera de la manguera de ventilación** · cambia · media · CLIP, TUBE(B10) · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La abrazadera pequeña de la manguera de ventilación (24).
  - sirve: Sujeta la manguera para que no se salga.
  - porque: Floja, va nueva: es barata.
  - cuando: Revísala cuando sueltes la manguera.
  - fallas: fatiga: Pierde presión.
  - sintomas: La manguera se suelta.
  - arrastra: Abrazadera floja → manguera suelta → la taza no respira bien.
  - conecta: 24 · efectos: 0
- **34 · Boquerel de alta** · repara · media · JET, MAIN, #108 · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El chiclé de bronce #108 que se enrosca en el porta pulverizador (20), dentro de la taza.
  - sirve: Deja pasar la gasolina justa cuando aceleras a fondo.
  - porque: Se limpia con limpiador y aire; agrandado o barrido, va uno nuevo del mismo número (#108).
  - cuando: Míralo cuando la moto se ahogue a fondo.
  - fallas: mugre: La mugre tapa el orificio y la mezcla queda pobre.; maluso: Limpiarlo con alambre agranda el orificio y la mezcla queda rica.
  - sintomas: Se ahoga o pierde fuerza a fondo.; Petardea o se calienta en carretera.
  - arrastra: Boquerel de alta tapado → mezcla pobre a fondo → el motor se calienta.
  - conecta: 20, 2, 4 · efectos: 0

## Cómo funciona
1. (heredado)
2. (heredado)
3. 3 · Arranque en frío. Con la palanca del estrangulador activada, la válvula del cebador (8) abre un paso aparte que lleva mezcla rica detrás de la mariposa. Apenas prenda, pásala a la mitad y ciérrala del todo en unos 15 segundos.
4. 4 · Ralentí. Mariposa casi cerrada y pistón (15) abajo. El aire que pasa junto a la mariposa chupa gasolina por el boquerel de baja (22): poca, la de 1.400 rpm.
5. 5 · Aceleras. El cable abre la mariposa, no el pistón. Entra más aire por debajo del pistón, va más rápido y su presión baja: ahí nace el vacío.
6. 6 · El vacío sube el pistón. Por su agujero, el vacío llega encima de la membrana; abajo hay aire a presión normal y la empuja: el pistón sube contra el resorte (10) y la aguja (2) destapa el pulverizador.
7. 7 · A fondo. Mariposa toda abierta y pistón arriba: manda el boquerel de alta (34). El nivel baja un poco y la aguja del flotador abre para reponer.
8. 8 · Membrana rota. El vacío se escapa por la raja y el pistón casi no sube aunque abras todo: la moto va bien despacio, pero no pasa de media y se ahoga a fondo.

## Si falla
- **Membrana del pistón con un poro**: Pistón de vacío: La membrana reseca se abre y el vacío de la cámara se escapa por ahí. → Aguja y pulverizador: El pistón no levanta la aguja: el pulverizador queda casi tapado al abrir el acelerador. → Boquerel de alta: El boquerel de alta no alcanza a mandar: la moto no pasa de media y se ahoga a fondo.
- **Punta del flotador gastada**: Aguja del flotador: Con los años la punta de caucho se marca y no sella contra su asiento. → Flotador: El flotador sube y empuja, pero la gasolina sigue entrando: la taza rebosa. → Manguera de drenaje: Lo que sobra sale por la manguera de drenaje (23) y puede caer sobre el motor caliente: riesgo de incendio.
- **Estrangulador olvidado**: Válvula del cebador: Arrancas en frío y sales sin cerrar la palanca del estrangulador. → Cuerpo del cebador: El cebador sigue mandando mezcla rica por su paso aparte, con el motor ya caliente. → Carburador completo: La moto gasta más, se ahoga en ralentí y la bujía se llena de hollín.

## Cuándo
- Cambiar el filtro de aire: Cada 16.000 km. En zonas húmedas o con polvo, antes: un filtro tapado deja la mezcla rica. · Manual del propietario Honda CB125F Twister (español), copia entregada por el usuario, cuadro de mantenimiento (pág. 35-36 del manual; columnas 1.000 / 4.000 … 24.000 km, anual y sustitución normal; círculo gris = revisar, figura oscura = cambiar), fila 'Filtro de aire' (cambiar a los 16.000 km); consultado el 14-nov-2026 Seguro
- Cambiar la bujía: Cada 8.000 km. Revísala a los 4.000: negra de hollín avisa mezcla rica. · Manual del propietario Honda CB125F Twister (español), copia entregada por el usuario, cuadro de mantenimiento (pág. 35-36 del manual; columnas 1.000 / 4.000 … 24.000 km, anual y sustitución normal; círculo gris = revisar, figura oscura = cambiar), fila 'Bujía' (revisar a los 4.000, 12.000 y 20.000 km; cambiar a los 8.000, 16.000 y 24.000); consultado el 14-nov-2026 Seguro
- Revisar el ralentí: 1.400 ± 100 rpm, con el motor caliente. El manual lo pide en su cuadro de mantenimiento. · Manual del propietario Honda CB125F Twister (español), copia entregada por el usuario: especificaciones (p. 115 del PDF) y fila «Velocidad de ralentí» del programa de mantenimiento (p. 45 del PDF) Seguro
- Limpiar el carburador: Si prende mal o se apaga. En taller; antes, si la moto estuvo parada más de un mes. · Práctica de taller: el manual del propietario no le pone plazo. Aprox.

## Fuentes y certezas
- Seguro: Números, nombres, códigos y cantidades de las piezas: catálogo de partes Honda CB125F (GLH125SH), fig. E-17-1 «Carburetor» (pp. 100-101 del catálogo; 39-40 del PDF), columna C; carburador AVK3BY A (16100-KVC-A01), boquerel de alta #108 y de baja #38, calentador y su arnés para Colombia.
- Seguro: Filtro de aire cada 16.000 km y bujía cada 8.000 km: manual del propietario, cuadro de mantenimiento.
- Seguro: Ralentí 1.400 ± 100 rpm (p. 115 del PDF) y uso de la palanca del estrangulador en el arranque en frío (pp. 34-36 del PDF): manual del propietario.
- Aprox.: Vista, proporciones y lugar de cada pieza: deducidos del plano; el arte parte del carburador de vacío de otra lámina TallerYa, y el cebador, la válvula de corte de aire, el soporte del cable y el calentador son dibujos propios.
- Aprox.: Para qué sirven la válvula de corte de aire (9), el collar (21) y el calentador (11): práctica de taller; el catálogo solo los nombra.
- Aprox.: Nivel del flotador, vueltas del tornillo de mezcla y apriete de los tornillos: no vienen en el manual del propietario («manual de servicio»).

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `manual-cb125f.pdf` (manual de propietario, sin torques de chasis ni motor; 122 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 25 (impresa -, 3 piezas), 64 (impresa -, 3 piezas), 101 (impresa -, 2 piezas), 102 (impresa -, 2 piezas), 107 (impresa -, 2 piezas), 117 (impresa -, 3 piezas)
- `manual-usuario-cb125f.pdf` (manual de propietario, sin torques de chasis ni motor; 123 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 63 (impresa -, 3 piezas), 99 (impresa -, 2 piezas), 100 (impresa -, 2 piezas), 101 (impresa -, 2 piezas), 106 (impresa -, 2 piezas), 116 (impresa -, 3 piezas)
  claves buscadas: abrazadera, aguja, arnés, boquerel, calentador, carburador, collar, cuerpo, diafragma, drenaje, empaque, flotador, manguera, pistón, platina, porta, resorte, soporte, tornillo, tornillos, válvula · para más: `buscar_manual.py honda-cb125f "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Nivel del flotador, vueltas del tornillo de mezcla y aprietes: falta el manual de servicio de la CB 125F.
- Plazo de la revisión del ralentí: el cuadro de mantenimiento del manual (p. 45 del PDF) es gráfico y no se pudo leer el kilometraje.
- Función exacta del collar (21), según el plano junto al calentador.
- El catálogo no vende la membrana aparte del pistón de vacío (15): confirmar con un concesionario Honda.
