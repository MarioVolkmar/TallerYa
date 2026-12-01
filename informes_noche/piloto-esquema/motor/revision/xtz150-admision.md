<!-- json a98e823f3765 -->
# Revisión rápida · xtz150-admision

Admisión e inyector · XTZ 150 · catálogo xtz150-bbl1 fig. 6 · página `motor/xtz150-admision.html` · hermana `crypton-admision` (lo heredado sin cambio ya se revisó allá y va resumido)

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 5 avisos.
  - aviso: armado transparente: 22·22 y 25·25 muy juntos (5.8 px de radio); solo se ven al tocar la pieza
  - aviso: regresión: «torque» aparecía 8 vez(es) antes de la corrección y ahora 6; revisa que no se perdiera un aviso o un paso
  - aviso: regresión: «manual de servicio» aparecía 14 vez(es) antes de la corrección y ahora 12; revisa que no se perdiera un aviso o un paso
  - aviso: funciona[0]: «0 rpm» sin fuente ni «aprox.» («En el tablero, 0 rpm y todo en 0 %.…»)
  - aviso: funciona[0]: «0 %» sin fuente ni «aprox.» («En el tablero, 0 rpm y todo en 0 %.…»)
- Medición: Bloqueantes: ninguno · Medible APRUEBA · Notas estimadas (criterios medibles): 6: 5 · 8: 5.0 · 9: 4.3 · 10: 5.0 · 11: 4.7 · 12: 4.8  → promedio 4.8

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 Tobera ×1 · 2 Múltiple de admisión ×1 · 3 Tornillos allen del múltiple ×2 · 4 O-rings de la tobera ×2 · 5 Inyector ×1 · 6 O-ring del inyector ×1 · 7 Empaque del asiento del inyector ×1 · 8 Tornillo del inyector ×1 · 9 Junta del múltiple al cuerpo ×1 · 10 Brida de la unión ×1 · 11 Bandas de la junta ×2 · 12 FILTRO DE AIRE COMPLETO ×1 · 13 Caja del filtro ×1 · 14 Tuercas de la caja ×3 · 15 Tapa de la caja del filtro ×1 · 16 Filtro de aire ×1 · 17 Unión de la caja al cuerpo ×1 · 18 Sello de la tapa ×1 · 19 Resonador ×1 · 20 Presilla del resonador ×1 · 21 Tubo de drenaje ×1 · 22 Presilla del drenaje ×1 · 23 Tornillos de la tapa ×5 · 24 Conducto de entrada ×1 · 25 Tornillos de la caja ×2 · 26 Tubo respiradero ×1 · 27 Presilla del respiradero (caja) ×1 · 28 Presilla del respiradero (motor) ×1 · 29 Tuerca de resorte ×1 · 30 Tubo de combustible ×1

## Grupos (nombre (id); tornillería aparte)
- **Tapa y filtro** [tapa]: Tapa de la caja del filtro (15), Filtro de aire (16), Sello de la tapa (18) · Tornillos de la tapa (23) · Tuerca de resorte (29)
- **Caja del filtro** [caja]: Caja del filtro (13), Conducto de entrada (24), Tubo de drenaje (21) · Presilla del drenaje (22) · Montaje de la caja (25, 14)
- **Tubo respiradero** [resp]: Tubo respiradero (26) · Presillas del respiradero (27, 28)
- **Unión y resonador** [union]: Unión de la caja al cuerpo (17), Resonador (19) · Brida de la unión (10) · Presilla del resonador (20)
- **Inyector** [inyector]: Inyector (5), O-ring del inyector (6), Empaque del asiento del inyector (7), Tubo de combustible (30) · Tornillo del inyector (8)
- **Junta al cuerpo del acelerador** [junta]: Junta del múltiple al cuerpo (9) · Bandas de la junta (11a, 11b)
- **Múltiple y tobera** [multiple]: Múltiple de admisión (2), Tobera (1), O-rings de la tobera (4) · Tornillos allen (3)

## Desarme
1. Tapa de la caja. Moto apagada y fría. Sueltas los cinco tornillos (23) de la tapa (15) (uno entra en la tuerca de resorte (29)) y la sacas recta, sin forzarla.
2. Filtro y sello. Sacas el filtro (16) sin sacudirlo dentro de la caja, para que la mugre no caiga hacia el lado limpio. Mira si el sello de la tapa (18) está duro, cortado o fuera de su canal.
3. Tubo de drenaje. Sueltas la presilla (22) y sacas el drenaje de la caja (21) para vaciarlo y limpiarlo; si trae agua o aceite, revisa también el filtro.
4. Tubo respiradero. Sueltas las presillas de la caja (27) y del motor (28) y sacas el tubo respiradero (26). Si escurre aceite, anótalo: viene del motor.
5. Unión y resonador. Aflojas la brida (10) (sin sacarle el tornillo) y separas la unión (17) del cuerpo del acelerador. Sueltas la presilla (20) y sacas el resonador (19). Tapa la boca del cuerpo con un trapo limpio.
6. Caja del filtro. Sacas los dos tornillos (25) de montaje (entran en las tuercas (14) de la caja) y retiras la caja (13) con su conducto (24).
7. Inyector. Motor frío, sin chispas ni llamas, trapo debajo y presión de gasolina quitada (manual de servicio). Sueltas conector y tubo (30), el tornillo (8) y sacas el inyector completo (5). Al armar: o-ring (6) y empaque (7) nuevos; revisa que no gotee antes de prender.
8. Junta. Aflojas las dos bandas (11), corres el cuerpo del acelerador hacia atrás (cable y conector siguen puestos) y sacas la junta (9) de caucho. Si está rajada, va nueva.
9. Múltiple y tobera. Sacas los dos tornillos allen (3): sale el múltiple (2) y, debajo, la tobera (1) con sus dos o-rings (4). Tapa la entrada de la culata. Al armar: o-rings nuevos y apriete del manual de servicio.

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **1 · Tobera** · reutiliza · taller · TOBERA · 1 pieza · aprox.: porque, cuando
  - que: La brida de aluminio que va entre la culata y el múltiple (2); lleva un o-ring (4) de cada lado.
  - sirve: Hace de puente entre el múltiple (2) y la culata: por ella pasa la mezcla hacia la válvula de admisión.
  - porque: La brida dura; lo que va nuevo son sus dos o-rings (4) cada vez que se suelta.
  - cuando: Solo se suelta si hay entrada de aire falso o se trabaja la culata.
  - fallas: calor: Los o-rings de sus dos caras se endurecen con el calor del motor y dejan entrar aire falso.; maluso: Apretada sin los o-rings bien asentados, queda torcida y no sella.
  - sintomas: Ralentí que sube y baja o un silbido cerca de la culata.; Hollín o humedad de gasolina en el borde de la brida.
  - arrastra: O-ring de la tobera duro → entra aire falso → ralentí inestable.
  - conecta: 2, 4, 3 · efectos: 0
- **2 · Múltiple de admisión** · reutiliza · taller · MULTIPLE · 1 pieza · aprox.: porque, cuando
  - que: El codo de aluminio que va de la junta (9) a la tobera (1) de la culata, con el asiento del inyector de gasolina (5).
  - sirve: Lleva el aire hasta la válvula de admisión y sostiene el inyector de gasolina (5).
  - porque: El múltiple dura: lo que se cambia son los o-rings (4) de la tobera cada vez que se suelta.
  - cuando: (heredado)
  - fallas: calor: Los o-rings de la tobera se cocinan con el calor del motor.; golpe: Una caída lo puede rajar.
  - sintomas: (heredado); Ves una grieta o una unión que sopla.
  - arrastra: Unión que sopla → entra aire falso y el ralentí sube y baja.
  - conecta: 1, 4, 3, 5, 9 · efectos: 0
- **3 · Tornillos allen del múltiple** · reutiliza · facil · TORNILLO ALLEN · 2 piezas · aprox.: porque, cuando
  - que: Los dos tornillos allen que sujetan el múltiple (2) y la tobera (1) a la culata.
  - sirve: (heredado)
  - porque: Si la rosca y la cabeza están sanas, se vuelven a poner. Si están barridos u oxidados, van nuevos. Al armar, apriétalos parejo, alternando y con el torque del manual de servicio: no a ojo.
  - cuando: Al armar: torque del manual de servicio.
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
- **4 · O-rings de la tobera** · cambia · taller · ANILLO O · 2 piezas · aprox.: porque, cuando
  - que: Los dos anillos de caucho que sellan la tobera (1): uno contra la culata y otro contra el múltiple (2).
  - sirve: Sellan la tobera (1) por sus dos caras: así todo el aire que llega al motor pasó por el cuerpo del acelerador.
  - porque: El caucho no se repara: van nuevos cada vez que sueltas el múltiple.
  - cuando: (heredado)
  - fallas: (heredado); edad: Se reseca y se parte.
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 1, 2 · efectos: 0
- **5 · Inyector** · repara · taller · INYECTOR · 1 pieza · aprox.: porque, cuando
  - que: El inyector completo: la válvula eléctrica que rocía la gasolina en el múltiple (2), con su acople para el tubo de combustible (30) y su o-ring (6).
  - sirve: Pone la gasolina en el aire que va al motor: el computador lo abre más o menos tiempo según el aire que entra.
  - porque: Primero se prueba en el taller (rocío y caudal) y se limpia; si no mejora, va nuevo. La prueba y sus valores: manual de servicio.
  - cuando: Solo si la moto falla al acelerar o huele a gasolina.
  - fallas: edad: La punta se tapa con residuos de la gasolina y el rocío sale chorreado.; maluso: Un golpe o un mal montaje parte el acople o corta el o-ring.
  - sintomas: (heredado); Cuesta prenderla en frío.; (heredado)
  - arrastra: Punta tapada → rocío chorreado → la moto tironea al acelerar.
  - conecta: 2, 6, 7, 8, 30 · efectos: 0
- **6 · O-ring del inyector** · cambia · taller · ANILLO O · 1 pieza · aprox.: porque, cuando
  - que: El anillo de caucho de la punta del inyector de gasolina (5), que sella contra el múltiple (2).
  - sirve: Sella la punta del inyector de gasolina (5) en el múltiple: sin él entra aire falso.
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 5, 2 · efectos: 0
- **7 · Empaque del asiento del inyector** · cambia · taller · EMPAQUE · 1 pieza · aprox.: porque, cuando
  - que: El empaque plano que va entre el asiento del inyector de gasolina (5) y el múltiple (2).
  - sirve: Sella la base del inyector de gasolina (5) contra el múltiple (2) y lo aísla del calor.
  - porque: Una vez apretado queda marcado: va nuevo cada vez que sacas el inyector.
  - cuando: Cada vez que saques el inyector.
  - fallas: calor: Se aplasta y se endurece con el calor.; maluso: Se reutiliza aplastado y deja de sellar.
  - sintomas: Silbido o ralentí inestable después de sacar el inyector.
  - arrastra: Empaque reutilizado → aire falso → ralentí inestable.
  - conecta: 5, 2, 8 · efectos: 0
- **8 · Tornillo del inyector** · reutiliza · facil · TORNILLO DE REBORDE · 1 pieza · aprox.: porque, cuando
  - que: El tornillo que sujeta el inyector de gasolina (5) en su asiento del múltiple (2).
  - sirve: Mantiene el inyector completo (5) firme en su asiento, con la presión justa.
  - porque: Si la rosca y la cabeza están sanas, se vuelve a poner; si está barrido u oxidado, va nuevo. Al armar, el torque del manual de servicio: no a ojo.
  - cuando: Al armar: o-ring y empaque nuevos, y el tornillo al torque del manual de servicio.
  - fallas: maluso: Apretado de más, la rosca se estira o se barre; flojo, el inyector vibra y deja pasar aire.; humedad: El óxido lo pega y la cabeza se daña al soltarlo.
  - sintomas: El inyector queda flojo o con juego en su asiento.; El tornillo tiene la cabeza redondeada.
  - arrastra: (heredado)
  - conecta: 5, 7, 2 · efectos: 0
- **9 · Junta del múltiple al cuerpo** · cambia · taller · JUNTA DE ADMISION 1 · 1 pieza · aprox.: porque, cuando
  - que: El manguito de caucho que une el múltiple (2) con el cuerpo del acelerador; lo aprietan dos bandas (11).
  - sirve: Lleva el aire medido del cuerpo del acelerador al múltiple (2) sin dejar entrar aire de afuera, y aísla el cuerpo de la vibración.
  - porque: Si tiene una grieta, va nueva: por ahí entra aire que el computador no midió.
  - cuando: Revísala cuando trabajes la admisión o si el ralentí se vuelve inestable.
  - fallas: edad: El caucho se reseca con el calor y se raja.; maluso: Las bandas apretadas de más lo cortan.
  - sintomas: (heredado); Ves grietas en el caucho al doblarlo con la mano.; La moto petardea al soltar el acelerador.
  - arrastra: Junta rajada → aire sin medir → mezcla pobre, ralentí inestable y petardeo.
  - conecta: 11, 2 · efectos: 0
- **10 · Brida de la unión** · reutiliza · facil · BRIDA, MANGUERA · 1 pieza · aprox.: porque, cuando
  - que: La abrazadera de tornillo que aprieta la unión (17) contra el cuerpo del acelerador.
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
- **11 · Bandas de la junta** · reutiliza · media · BANDA · 2 piezas · aprox.: porque, cuando
  - que: Los dos flejes con tornillo que aprietan las puntas de la junta (9): uno contra el múltiple (2) y otro contra el cuerpo del acelerador.
  - sirve: Aprietan la junta (9) contra el múltiple y contra el cuerpo del acelerador para que no entre aire.
  - porque: Se reutiliza si el fleje y el tornillo están sanos. Al armar, apriétala parejo, sin cortar el caucho.
  - cuando: Cada vez que sueltes la junta.
  - fallas: (heredado); humedad: El óxido la debilita.
  - sintomas: La junta gira con la mano o se sale de su sitio.; El fleje está oxidado o deformado.
  - arrastra: Banda floja → aire sin medir → ralentí inestable.
  - conecta: 9, 2 · efectos: 0
- **13 · Caja del filtro** · cambia · taller · CAJA FILTRO DEL AIRE 1 · 1 pieza · también en el kit ref. 12 (filtro de aire completo, B0L-E4410-00) · aprox.: porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: Caja rajada → entra polvo directo al cuerpo del acelerador (cuerpo).
  - conecta: 15, 17, 16, 24, 21, 14 · efectos: 0
- **14 · Tuercas de la caja** · reutiliza · facil · TUERCA · 3 piezas · también en el kit ref. 12 (filtro de aire completo, B0L-E4410-00) · aprox.: porque, cuando
  - que: Las tres tuercas que van encajadas en la caja (13); dos de ellas reciben los tornillos (25) de montaje.
  - sirve: Dan una rosca firme para los tornillos (25) de montaje sin que se barra el plástico de la caja.
  - porque: Se reutilizan; si giran en su encaje o tienen la rosca barrida, van nuevas.
  - cuando: Míralas cuando saques la caja.
  - fallas: maluso: Apretado de más, la tuerca gira o se sale de su encaje.
  - sintomas: La caja vibra o queda floja.; El tornillo gira sin apretar.
  - arrastra: Tuerca barrida → la caja queda floja → vibra y se raja.
  - conecta: 25, 13 · efectos: 0
- **15 · Tapa de la caja del filtro** · reutiliza · facil · TAPA CAJA DEL FILTRO 1 · 1 pieza · también en el kit ref. 12 (filtro de aire completo, B0L-E4410-00) · aprox.: porque
  - que: (heredado)
  - sirve: Cierra el costado de la caja para que solo entre aire por el conducto (24).
  - porque: (heredado)
  - cuando: Se abre para limpiar el filtro cada 3.000 km y para cambiarlo cada 6.000 km.
  - fallas: (heredado); golpe: Se raja en una caída.
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 13, 23, 18, 29 · efectos: 0
- **16 · Filtro de aire** · cambia · facil · ELEMENTO COMP.FILTRO DE AIRE · 1 pieza · también en el kit ref. 12 (filtro de aire completo, B0L-E4410-00)
  - que: El elemento filtrante que va dentro de la caja, entre la tapa (15) y la caja (13).
  - sirve: Atrapa el polvo antes de que llegue al cuerpo del acelerador y al cilindro.
  - porque: Se limpia cada 3.000 km como indica el manual del propietario y se cambia cada 6.000 km, o antes si está roto o empapado.
  - cuando: Límpialo cada 3.000 km y cámbialo cada 6.000 km; más seguido si andas en polvo o barro.
  - fallas: (heredado); (heredado); maluso: Limpiado de forma distinta a la del manual, se rompe y deja pasar mugre.
  - sintomas: (heredado); (heredado); El elemento se ve negro, aceitoso o roto.
  - arrastra: (heredado); (heredado)
  - conecta: 13, 15, 18 · efectos: 0
- **17 · Unión de la caja al cuerpo** · cambia · facil · UNION DEL FILTRO DEL AIRE 1 · 1 pieza · también en el kit ref. 12 (filtro de aire completo, B0L-E4410-00) · aprox.: porque, cuando
  - que: El fuelle de caucho que une la caja (13) con el cuerpo del acelerador; lleva el resonador (19) encima.
  - sirve: Lleva el aire limpio al cuerpo del acelerador (cuerpo) y aguanta la vibración del motor sin rajarse.
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); Hay polvo en la boca del cuerpo del acelerador, después del filtro.
  - arrastra: (heredado)
  - conecta: 13, 10, 19 · efectos: 0
- **18 · Sello de la tapa** · cambia · facil · SELLO · 1 pieza · también en el kit ref. 12 (filtro de aire completo, B0L-E4410-00) · aprox.: porque, cuando
  - que: El cordón de caucho que va en el borde de la tapa (15) y la sella contra la caja (13).
  - sirve: Sella la tapa (15) contra la caja (13): así el aire solo entra por el conducto (24) y pasa por el filtro (16).
  - porque: Duro o partido, va nuevo: si no sella, entra polvo sin pasar por el filtro.
  - cuando: Revísalo cada vez que abras la tapa.
  - fallas: (heredado)
  - sintomas: (heredado)
  - arrastra: Sello de la tapa duro → rendija entre tapa y caja → entra polvo sin filtrar y llega al motor.
  - conecta: 13, 15, 16 · efectos: 0
- **19 · Resonador** · cambia · facil · RESONATOR · 1 pieza · también en el kit ref. 12 (filtro de aire completo, B0L-E4410-00) · aprox.: porque, cuando
  - que: La cámara de plástico que va sobre la unión (17), sujeta con su presilla (20).
  - sirve: Amortigua las pulsaciones del aire en la admisión: baja el ruido de succión y ayuda a que el aire llegue parejo.
  - porque: Si está rajado o falta, va nuevo: sin él la admisión suena más y puede entrar mugre por la boca.
  - cuando: Míralo cuando sueltes la unión.
  - fallas: golpe: Se raja con un golpe o al desarmar.; maluso: Se arma sin su presilla y se suelta.
  - sintomas: Se oye más fuerte la succión del motor.; El resonador está suelto, rajado o falta.
  - arrastra: Resonador suelto → entra aire por su boca → ruido y mugre en la unión.
  - conecta: 17, 20 · efectos: 0
- **20 · Presilla del resonador** · reutiliza · facil · PRESILLA · 1 pieza · también en el kit ref. 12 (filtro de aire completo, B0L-E4410-00) · aprox.: porque, cuando
  - que: La grapa que sujeta el resonador (19) a la unión (17).
  - sirve: Mantiene el resonador (19) firme sobre la unión (17).
  - porque: Si aprieta bien, se vuelve a poner; floja, va nueva.
  - cuando: Cada vez que saques el resonador.
  - fallas: edad: Pierde la fuerza del resorte.
  - sintomas: (heredado)
  - arrastra: Presilla floja → el resonador se suelta.
  - conecta: 19, 17 · efectos: 0
- **21 · Tubo de drenaje** · reutiliza · facil · TUBO, DRENAJE · 1 pieza · también en el kit ref. 12 (filtro de aire completo, B0L-E4410-00) · aprox.: porque
  - que: El tubo del fondo de la caja (13) por donde sale el agua y el aceite que se juntan adentro.
  - sirve: (heredado)
  - porque: Se reutiliza si no está rajado ni tapado.
  - cuando: Revísalo y vacíalo en cada servicio; más seguido con lluvia o polvo.
  - fallas: (heredado); calor: El calor del motor lo reseca.; (heredado)
  - sintomas: Está rajado, duro o doblado.; Gotea agua o aceite por su punta.
  - arrastra: Tubo rajado o tapado → el agua se queda en la caja y moja el filtro.
  - conecta: 13, 22 · efectos: 0
- **22 · Presilla del drenaje** · cambia · facil · PRESILLA · 1 pieza · también en el kit ref. 12 (filtro de aire completo, B0L-E4410-00) · aprox.: porque, cuando
  - que: La grapa que sujeta el drenaje de la caja (21) a la caja.
  - sirve: Mantiene el drenaje de la caja (21) en su sitio para que no se suelte ni roce.
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 21 · efectos: 0
- **23 · Tornillos de la tapa** · reutiliza · facil · TORNILLO CON RONDONA · 5 piezas · también en el kit ref. 12 (filtro de aire completo, B0L-E4410-00) · aprox.: porque, cuando
  - que: Los cinco tornillos con arandela que cierran la tapa (15) contra la caja (13); uno entra en la tuerca de resorte (29).
  - sirve: (heredado)
  - porque: Si la rosca y la cabeza están sanas, se vuelven a poner. Si están barridos u oxidados, van nuevos. Al armar, apriétalos parejo, alternando y con el torque del manual de servicio: no a ojo.
  - cuando: Revísalos cuando desarmes esta parte.
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 15, 13, 29 · efectos: 0
- **24 · Conducto de entrada** · reutiliza · facil · CONDUCTO · 1 pieza · también en el kit ref. 12 (filtro de aire completo, B0L-E4410-00) · aprox.: porque, cuando
  - que: La boca de plástico por donde entra el aire a la caja (13) del filtro.
  - sirve: Toma el aire por un lugar alto y protegido, lejos del agua y del barro de la rueda.
  - porque: Se limpia y se vuelve a poner; rajado, va nuevo.
  - cuando: Míralo cada vez que limpies el filtro.
  - fallas: maluso: Se tapa con mugre o con algo guardado debajo del asiento.; golpe: Se raja al desarmar.
  - sintomas: Hojas, barro o un trapo tapando la boca.; El conducto está rajado o suelto.
  - arrastra: Conducto tapado → poco aire → la moto pierde fuerza.
  - conecta: 13 · efectos: 0
- **25 · Tornillos de la caja** · reutiliza · facil · TORNILLO DE REBORDE · 2 piezas · aprox.: porque, cuando
  - que: Los dos tornillos de reborde que sujetan la caja (13) del filtro; entran en sus tuercas (14).
  - sirve: (heredado)
  - porque: Si la rosca y la cabeza están sanas, se vuelven a poner. Si están barridos u oxidados, van nuevos. Al armar, apriétalos parejo, alternando y con el torque del manual de servicio: no a ojo.
  - cuando: Revísalos cuando desarmes esta parte.
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 13, 14 · efectos: 0
- **26 · Tubo respiradero** · cambia · facil · TUBO RESPIRADERO 1 · 1 pieza · aprox.: porque, cuando
  - que: La manguera que lleva los vapores del motor a la caja (13) del filtro, sujeta con la presilla de la caja (27) y la del motor (28).
  - sirve: Saca los vapores de aceite del motor y los manda a la admisión para que se quemen.
  - porque: Rajada o dura, va nueva: si se suelta, salen vapores de aceite y entra mugre al motor.
  - cuando: Revísala en cada servicio.
  - fallas: (heredado); calor: El calor del motor la endurece.
  - sintomas: Aceite en la caja del filtro.; La manguera está rajada, dura o suelta.; Mucho aceite en el drenaje: revisa el nivel del motor.
  - arrastra: Respiradero suelto → vapor de aceite afuera → mugre y olor.
  - conecta: 27, 28, 13 · efectos: 0
- **27 · Presilla del respiradero (caja)** · reutiliza · facil · PRESILLA · 1 pieza · aprox.: porque, cuando
  - que: La grapa que sujeta el tubo respiradero (26) a la caja.
  - sirve: Mantiene el tubo respiradero (26) firme en la caja.
  - porque: Si aprieta bien, se vuelve a poner; floja, va nueva.
  - cuando: Cada vez que sueltes el respiradero.
  - fallas: edad: Pierde la fuerza del resorte.
  - sintomas: La grapa está floja u oxidada.
  - arrastra: Presilla floja → el tubo se suelta.
  - conecta: 26 · efectos: 0
- **28 · Presilla del respiradero (motor)** · reutiliza · facil · PRESILLA · 1 pieza · aprox.: porque, cuando
  - que: La grapa que sujeta el tubo respiradero (26) al motor.
  - sirve: Mantiene el tubo respiradero (26) firme en el motor.
  - porque: Si aprieta bien, se vuelve a poner; floja, va nueva.
  - cuando: Cada vez que sueltes el respiradero.
  - fallas: calor: El calor del motor le quita fuerza.
  - sintomas: La grapa está floja u oxidada.
  - arrastra: Presilla floja → salen vapores de aceite.
  - conecta: 26 · efectos: 0
- **29 · Tuerca de resorte** · cambia · facil · TUERCA DE RESORTE · 1 pieza · aprox.: porque, cuando
  - que: La tuerca de lámina que se mete a presión en la tapa (15) y recibe uno de sus tornillos (23).
  - sirve: Da una rosca firme a un tornillo (23) de la tapa sin barrer el plástico.
  - porque: Si se abrió o está oxidada, va nueva: es barata.
  - cuando: Mírala cada vez que abras la tapa.
  - fallas: maluso: Apretada de más se abre y deja de agarrar.; humedad: Se oxida.
  - sintomas: El tornillo gira sin apretar.; La tuerca se cayó o está oxidada.
  - arrastra: Tuerca abierta → la tapa queda floja en esa esquina → entra polvo.
  - conecta: 23, 15 · efectos: 0
- **30 · Tubo de combustible** · cambia · taller · ANILLO DE ESPACIADOR · 1 pieza · aprox.: porque, cuando
  - que: El tubo que lleva la gasolina con presión desde la manguera que baja del tanque hasta el inyector de gasolina (5), con su acople rápido.
  - sirve: Lleva la gasolina con presión de la manguera del tanque al inyector de gasolina (5) sin fugas.
  - porque: Con fuga o rajado va nuevo: es gasolina con presión junto al motor. Presión de la bomba: manual de servicio.
  - cuando: Revísalo en cada servicio: sin olor ni humedad en el acople.
  - fallas: edad: Se reseca y se raja.; maluso: El acople se fuerza al soltarlo y se parte la traba.
  - sintomas: Olor a gasolina cerca del inyector.; Humedad en el acople o el tubo rajado.
  - arrastra: Acople que gotea → gasolina sobre el motor caliente → riesgo de incendio.
  - conecta: 5 · efectos: 0
- **cuerpo · Cuerpo del acelerador** · repara · taller · Fig. 7 del catálogo: CAJA DE ACELERADOR COMPL. · 1 pieza (trae tornillo, válvula solenoide con su o-ring, juego del tornillo de aire y placa: refs. 2 a 6) · aprox.: porque, cuando
  - que: El cuerpo de aluminio con la mariposa que abre el cable del acelerador; va entre la junta (9) y la unión (17).
  - sirve: Dosifica el aire que entra al motor. Le avisa al computador cuánto abriste, y el computador manda la gasolina justa al inyector de gasolina (5). Su tornillo de aire fija el paso chico del ralentí.
  - porque: Casi siempre basta con limpiarlo con el limpiador correcto. El tornillo de aire y la válvula solenoide se ajustan o prueban solo con el manual de servicio; si falla, va el conjunto.
  - cuando: (heredado)
  - fallas: (heredado); maluso: Lavado con chorro o químicos fuertes, se dañan sus partes eléctricas.
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 9, 17, 10, 11 · efectos: 0
- fichas con los textos principales heredados: 13

## Cómo funciona
1. (heredado)
2. 2 · Ralentí. La mariposa sigue cerrada. El tornillo de aire del cuerpo deja abierto un paso chico al lado: entra poco aire (aprox. 8 %). El inyector da pulsos cortos y el motor queda en ralentí (las rpm exactas, en el manual de servicio).
3. (heredado)
4. (heredado)
5. 5 · El filtro trabaja. El aire atraviesa los pliegues del filtro (16) y el polvo se queda del lado de afuera. Al motor solo llega aire limpio; el polvo que pasara rayaría el cilindro y los anillos.
6. 6 · Filtro tapado. Aceleras a fondo pero por el filtro lleno de mugre pasa poco aire. El computador manda menos gasolina para ese poco aire: menos rpm y menos fuerza; en el día a día tienes que acelerar más para andar igual. Cámbialo a tiempo.
7. (heredado)

## Si falla
- **Filtro sin limpiar**: Filtro de aire: Pasa de los 3.000 km sin limpiarlo o anda mucho en polvo y se tapa. → Cuerpo del acelerador: Llega poco aire a la mariposa aunque aceleres. → Inyector: Con menos aire medido, el inyector rocía menos gasolina. → Múltiple de admisión: La moto pierde fuerza y tienes que acelerar más para andar igual.
- **Junta rajada**: Junta del múltiple al cuerpo: El caucho se reseca con el calor y se raja. → Bandas de la junta: Aunque aprietes las bandas, la grieta sigue abierta. → Múltiple de admisión: Por la grieta entra aire que el computador no midió. → Inyector: La mezcla queda pobre: ralentí inestable y petardeo al soltar.
- **Drenaje lleno**: Tubo de drenaje: Nadie lo vacía y se llena de agua y aceite. → Caja del filtro: Lo que sigue entrando se queda en el fondo de la caja. → Filtro de aire: El filtro se moja, se tapa y la moto pierde fuerza. → Cuerpo del acelerador: Si lo que llega es aceite, ensucia la mariposa y el ralentí se desajusta.

## Cuándo
- Cambiar filtro de aire: Cada 6.000 km. Antes si andas en polvo o barro. · Manual del propietario XTZ150 (Incolmotos, rev. may-2025), cuadro general de mantenimiento pp. 6-4 a 6-6. Seguro
- Limpiar filtro de aire: Cada 3.000 km, entre cambios. · Manual del propietario XTZ150 (Incolmotos, rev. may-2025), cuadro general de mantenimiento pp. 6-4 a 6-6. Seguro
- Limpiar tubo de drenaje de la caja: En cada servicio. Más seguido con lluvia o polvo. · Manual del propietario XTZ150 (Incolmotos, rev. may-2025), cuadro general de mantenimiento pp. 6-4 a 6-6. Seguro

## Fuentes y certezas
- Seguro: Catálogo de partes XTZ150 BBL1 (Colombia, 2019), fig. 6 «Admisión 1» (pp. 14-15): números, nombres, cantidades y códigos; fig. 7 «Admisión 2» (p. 16): cuerpo del acelerador.
- Seguro: Filtro: limpiar cada 3.000 km y cambiar cada 6.000 km; tubo de drenaje en cada servicio: manual del propietario XTZ150 (Incolmotos, rev. may-2025), cuadro general de mantenimiento pp. 6-4 a 6-6.
- Aprox.: Forma de las piezas: dibujos propios de TallerYa, no a escala (parten de la admisión de otra moto con inyección).
- Aprox.: Lugar de la tobera, el empaque del inyector y las bandas: plano de la fig. 6; el resonador, el conducto y el respiradero, dibujados en un lugar aproximado.
- Aprox.: Funcionamiento, fallas y orden del desarme: práctica de taller; las rpm del «Cómo funciona» son aproximadas.

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `XTZ150.pdf` (manual de propietario, sin torques de chasis ni motor; 102 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 3 (impresa -, 1 piezas), 94 (impresa 13-5, 3 piezas), 95 (impresa 13-6, 2 piezas), 96 (impresa 13-7, 2 piezas), 101 (impresa 14-2, 1 piezas)
  claves buscadas: admisión, bandas, brida, combustible, conducto, cuerpo, drenaje, empaque, filtro, inyector, junta, múltiple, presilla, resonador, respiradero, rings, sello, tobera, tornillo, tornillos, tuerca, tuercas, unión · para más: `buscar_manual.py xtz150-bbl1 "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Torques (tornillos allen del múltiple, tornillo del inyector, bandas y brida), presión de la bomba de gasolina, prueba del inyector, rpm de ralentí y ajuste del tornillo de aire: manual de servicio XTZ150 (no hay copia en texto).
- Función exacta de la válvula solenoide del cuerpo (fig. 7, ref. 3): manual de servicio.
- «Limpiar filtro cada 3.000 km» y «tubo de drenaje en cada servicio» no son tareas propias en garaje/intervalos/yamaha_xtz_150.json (van en las notas de filtro-aire).
- La unión (17) y la junta (9) se dibujan lisas con la biblioteca.
