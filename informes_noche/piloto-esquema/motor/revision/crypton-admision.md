<!-- json f3e47d5acd8f -->
# Revisión rápida · crypton-admision

Admisión y filtro de aire · Yamaha Crypton FI 115 · catálogo crypton-bf24 fig. 6 · página `motor/crypton-admision.html` · hermana `nmax-fig8` (lo heredado sin cambio ya se revisó allá y va resumido)

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 4 avisos.
  - aviso: armado transparente: 2·2 y 3·3 muy juntos (1.9 px de radio); solo se ven al tocar la pieza
  - aviso: funciona[0]: «0 rpm» sin fuente ni «aprox.» («En el tablero, 0 rpm y todo en 0 %.…»)
  - aviso: funciona[0]: «0 %» sin fuente ni «aprox.» («En el tablero, 0 rpm y todo en 0 %.…»)
  - aviso: funciona[1]: «1.600 rpm» sin fuente ni «aprox.» («El inyector da pulsos cortos y el motor queda entre 1.400 y 1.600 rpm …»)
- Medición: Bloqueantes: ninguno · Medible APRUEBA · Notas estimadas (criterios medibles): 6: 5 · 8: 4.7 · 9: 5.0 · 10: 5.0 · 11: 4.8 · 12: 4.8  → promedio 4.88

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 Múltiple de admisión ×1 · 2 O-ring del múltiple ×1 · 3 Pernos del múltiple ×2 · 4 Cuerpo de aceleración ×1 · 5 Pernos del cuerpo de aceleración ×2 · 6 Conjunto del inyector ×1 · 7 Inyector ×1 · 8 O-ring del inyector ×1 · 9 Sello de la punta del inyector ×1 · 10 Tubo de combustible ×1 · 11 Grapa del tubo ×1 · 12 Perno del inyector ×1 · 13 Abrazadera de la unión ×1 · 14 Caja del filtro ×1 · 15 Filtro de aire ×1 · 16 Tapa de la caja del filtro ×1 · 17 Unión de la caja al cuerpo ×1 · 18 Sello del filtro ×1 · 19 Sello de la tapa ×1 · 20 Tornillos de la tapa ×7 · 21 Manguera de drenaje ×1 · 22 Grapa de la manguera de drenaje ×1 · 23 Tubo de drenaje de la tapa ×1 · 24 Grapa del tubo de drenaje de la tapa ×1 · 25 Caucho de apoyo (tira) ×1 · 26 Caucho de apoyo (taco) ×1 · 27 Bujes de la caja ×2 · 28 Tornillos de la caja ×2 · 29 Presilla de la caja ×1

## Grupos (nombre (id); tornillería aparte)
- **Tapa y filtro** [tapa]: Tapa de la caja del filtro (16), Tubo de drenaje de la tapa (23), Filtro de aire (15), Sello del filtro (18), Sello de la tapa (19) · Tornillos de la tapa (20) · Grapa del drenaje de la tapa (24)
- **Caja del filtro** [caja]: Caja del filtro (14), Manguera de drenaje (21), Caucho de apoyo (tira) (25), Caucho de apoyo (taco) (26) · Grapa del drenaje (22) · Montaje de la caja (28, 27) · Presilla de la caja (29)
- **Unión de caucho** [union]: Unión de la caja al cuerpo (17) · Abrazadera de la unión (13)
- **Inyector** [inyector]: Conjunto del inyector (6), Inyector (7), Sello de la punta del inyector (9), O-ring del inyector (8), Tubo de combustible (10), Grapa del tubo (11) · Tornillo del inyector (12)
- **Cuerpo de aceleración** [cuerpo]: Cuerpo de aceleración (4) · Tornillos del cuerpo (5)
- **Múltiple** [multiple]: Múltiple de admisión (1), O-ring del múltiple (2) · Tornillos del múltiple (3)

## Desarme
1. Tapa de la caja. Con la moto apagada y fría, sueltas los cinco tornillos (20) de la tapa (16). Bájala recta, sin forzarla, y sacas su grapa (24) y el tubo de drenaje (23).
2. Filtro y sellos. Sacas los dos tornillos (20) del filtro (15) y lo sacas sin sacudirlo dentro de la caja, para que la mugre no caiga hacia la unión. Revisa el sello del filtro (18) y el de la tapa (19): si están duros o partidos, van nuevos.
3. Manguera de drenaje. Sueltas la grapa (22) con un alicate y sacas la manguera de drenaje (21) para vaciarla y limpiarla.
4. (heredado)
5. Caja del filtro. Sacas los dos tornillos (28) de montaje y salen sus bujes (27). Retira la caja (14) hacia afuera.
6. Inyector. Motor frío, sin chispas ni llamas y un trapo debajo: hay gasolina con presión. Sueltas conector y manguera del tanque y sacas perno (12), grapa (11) e inyector (7) con su tubo (10). Al armar: o-ring y sello nuevos, 10 N·m; da contacto y mira que no gotee.
7. Cuerpo de aceleración. Desconectas sus conectores y el cable del acelerador, sueltas los dos pernos (5) y separas el cuerpo (4) del múltiple (1). Tapa la boca con un trapo limpio.
8. Múltiple de admisión. Sacas los dos pernos (3) y separas el múltiple (1) de la culata. El o-ring del múltiple (2) va nuevo. Al armar, sin trapos adentro y los pernos parejos, sin pasarte (el manual de taller no da su torque).

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **1 · Múltiple de admisión** · reutiliza · taller · MULTIPLE · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: El múltiple dura: lo que se cambia es el o-ring del múltiple (2) cada vez que se suelta.
  - cuando: (heredado)
  - fallas: calor: El o-ring se cocina con el calor del motor.; golpe: Una caída lo puede rajar.
  - sintomas: (heredado); Ves una grieta o un o-ring que sopla.
  - arrastra: O-ring que sopla → entra aire falso y el ralentí sube y baja.
  - conecta: 2, 3, 7, 4 · efectos: 0
- **2 · O-ring del múltiple** · cambia · taller · ANILLO O · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El anillo de caucho que sella el múltiple (1) contra la culata.
  - sirve: (heredado)
  - porque: Se cambia cada vez que sueltes el múltiple: aplastado, ya no sella y entra aire falso.
  - cuando: (heredado)
  - fallas: (heredado); edad: Se reseca y se parte.
  - sintomas: Al soltar el múltiple, ves el o-ring aplastado o partido.; Ralentí inestable o silbido (aire falso).
  - arrastra: O-ring roto → entra aire falso entre el múltiple y la culata.
- **3 · Pernos del múltiple** · reutiliza · facil · PERNO · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Al armar: torque del manual de taller (no aparece en las páginas de la admisión).
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
- **4 · Cuerpo de aceleración** · repara · taller · CAJA DE ACELERADOR COMPL. · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: Casi siempre basta con limpiarlo con el limpiador correcto y ajustar el ralentí con su tornillo (manual de taller). Si el sensor falla, va el conjunto.
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 5, 17 · efectos: 0
- **5 · Pernos del cuerpo de aceleración** · reutiliza · facil · CERROJO, REBORDE HUECO PROFUND · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Al armar: torque del manual de taller (no aparece en las páginas de la admisión).
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
- **6 · Conjunto del inyector** · cambia · taller · INYECTOR · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El conjunto del inyector: el inyector con su tubo, su o-ring, su sello y su grapa.
  - sirve: (heredado)
  - porque: Se vende como conjunto; casi siempre basta con limpiar el inyector y cambiar el o-ring y el sello.
  - cuando: (heredado)
  - fallas: edad: La punta del inyector se tapa y el o-ring y el sello se endurecen.; (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: Punta tapada → cono de gasolina pobre y la moto se ahoga al acelerar.
  - conecta: 7, 10 · efectos: 0
- **7 · Inyector** · repara · taller · INYECTOR · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: Se limpia con ultrasonido en el taller. Si gotea o no abre, se cambia. El o-ring del inyector (8) y el sello (9) van nuevos siempre.
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado); Gasta más de lo normal.
  - arrastra: (heredado)
  - conecta: 1, 6, 9, 8, 10 · efectos: 0
- **8 · O-ring del inyector** · cambia · taller · ANILLO O · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
- **9 · Sello de la punta del inyector** · cambia · taller · ANILLO DE SELLO · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
- **10 · Tubo de combustible** · cambia · facil · TUBO DE ADMISION · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
- **11 · Grapa del tubo** · cambia · facil · PRESILLA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Mírala cuando revises la pieza que sujeta.
  - fallas: (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
- **12 · Perno del inyector** · reutiliza · facil · CERROJO, REBORDE HUECO PROFUND · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: Si la rosca y la cabeza están sanas, se vuelve a poner; si está barrido u oxidado, va nuevo. Al armar, apriétalo a 10 N·m: no a ojo.
  - cuando: Al armar: o-ring y sello nuevos, y el perno a 10 N·m.
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
- **13 · Abrazadera de la unión** · reutiliza · facil · BANDA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
- **14 · Caja del filtro** · cambia · taller · CAJA FILTRO DEL AIRE 1 · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La caja negra de plástico, con el filtro adentro.
  - sirve: Guarda el filtro (15) y lleva el aire limpio hacia la unión (17).
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 16, 17, 15 · efectos: 0
- **15 · Filtro de aire** · cambia · facil · ELEMENTO DEL FILTRO DEL AIRE · 1 pieza · aprox.: sintomas, fallas
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Cámbialo cada 15.000 km; antes si andas mucho en polvo o con lluvia.
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: (heredado); (heredado)
  - conecta: 14, 16, 18 · efectos: 0
- **16 · Tapa de la caja del filtro** · reutiliza · facil · TAPA CAJA DEL FILTRO 1 · 1 pieza · aprox.: sirve, sintomas, fallas, porque
  - que: La tapa de la caja, la que miras desde el lado izquierdo, con cinco tornillos.
  - sirve: Cierra la caja y sostiene el tubo de drenaje (23).
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); golpe: Se raja en una caída.
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 14, 25, 20, 23 · efectos: 0
- **17 · Unión de la caja al cuerpo** · cambia · facil · UNION DEL FILTRO DEL AIRE 1 · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: Lleva el aire limpio al cuerpo de aceleración (4) y aguanta la vibración del motor sin rajarse.
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 4, 14, 13 · efectos: 0
- **18 · Sello del filtro** · cambia · facil · SELLO · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El marco de caucho que cierra el borde del filtro contra la caja.
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado)
  - arrastra: (heredado)
  - conecta: 14, 16, 15 · efectos: 0
- **19 · Sello de la tapa** · cambia · facil · SELLO · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El marco de caucho que cierra la tapa (16) contra la caja (14).
  - sirve: Sella la unión de la tapa: así no entra aire sin filtrar por el borde.
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado)
  - arrastra: Sello duro → aire con polvo que entra por el borde de la tapa.
  - conecta: 16, 14 · efectos: 0
- **20 · Tornillos de la tapa** · reutiliza · facil · TORNILLO ROSCA HEMBRA · 7 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Los siete tornillos de la caja: cinco cierran la tapa (16) y dos sujetan el filtro (15) a la caja (14).
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
- **21 · Manguera de drenaje** · reutiliza · facil · TUBO, DRENAJE · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 14, 23, 22 · efectos: 0
- **22 · Grapa de la manguera de drenaje** · cambia · facil · PRESILLA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La grapa que sujeta la manguera de drenaje (21) de la caja.
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Mírala cuando revises la pieza que sujeta.
  - fallas: (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 21 · efectos: 0
- **23 · Tubo de drenaje de la tapa** · reutiliza · facil · TUBO, DRENAJE 2 · 1 pieza · aprox.: sirve, sintomas, fallas, porque
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Límpialo en cada mantenimiento del cuadro: si tiene mugre o agua, vacíalo y revisa el filtro.
  - fallas: (heredado)
  - sintomas: (heredado)
  - arrastra: (heredado)
  - conecta: 16, 15, 21 · efectos: 0
- **24 · Grapa del tubo de drenaje de la tapa** · cambia · facil · PRESILLA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La grapa que sujeta el tubo de drenaje de la tapa (23).
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Mírala cuando revises la pieza que sujeta.
  - fallas: (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 23 · efectos: 0
- **25 · Caucho de apoyo (tira)** · cambia · facil · AMORTIGUADOR 2 · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La tira de caucho que va sobre el borde de la caja (el catálogo la llama «amortiguador 2»): la protege de rozar y vibrar contra el chasis.
  - sirve: Apoya la caja (14) contra el chasis sin que vibre ni suene; no lleva aire.
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado)
  - arrastra: (heredado)
  - conecta: 14 · efectos: 0
- **26 · Caucho de apoyo (taco)** · cambia · facil · AMORTIGUADOR 3 · 1 pieza · aprox.: que, sirve, sintomas, fallas, porque, cuando
  - que: El taco de caucho que va sobre la caja (el catálogo lo llama «amortiguador 3»): la apoya contra el chasis sin vibrar.
  - sirve: Apoya la caja (14) contra el chasis sin que vibre ni suene; no lleva aire.
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado)
  - arrastra: (heredado)
  - conecta: 14 · efectos: 0
- **27 · Bujes de la caja** · reutiliza · taller · ESPACIADOR · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
- **28 · Tornillos de la caja** · reutiliza · facil · TORNILLO CON ARANDELA · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
- **29 · Presilla de la caja** · cambia · facil · PRESILLA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La presilla que va en la caja (14) junto al taco de caucho (26) (aprox.: el catálogo no dice qué sujeta).
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Mírala cuando revises la pieza que sujeta.
  - fallas: (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 14, 26 · efectos: 0
- fichas con los textos principales heredados: 8, 9, 10, 13, 21, 27, 28

## Cómo funciona
1. (heredado)
2. 2 · Ralentí. La mariposa sigue cerrada. El tornillo de ralentí deja abierto un paso chico al lado: entra poco aire (aprox. 8 %). El inyector da pulsos cortos y el motor queda entre 1.400 y 1.600 rpm (manual del propietario).
3. (heredado)
4. (heredado)
5. (heredado)
6. (heredado)
7. (heredado)

## Si falla
- **Drenaje lleno**: Tubo de drenaje de la tapa: Nadie lo vacía y se llena de agua y mugre. → Manguera de drenaje: El agua que sigue entrando se queda en el fondo de la caja. → Filtro de aire: El filtro se moja, se tapa y la moto pierde fuerza. → Caja del filtro: El agua y la mugre se quedan en la caja y mojan también el filtro nuevo.

## Cuándo
- Cambiar el filtro de aire: Cada 15.000 km; antes si andas mucho en polvo o con lluvia. · Manual del propietario Crypton FI (T115FL-5), cuadro de mantenimiento (p. 41). Seguro
- Limpiar el tubo de drenaje de la caja: En cada mantenimiento del cuadro; más seguido si llueve o hay polvo. · Manual del propietario Crypton FI, cuadro de mantenimiento (p. 41: «tubo colector del filtro de aire, limpiar»). Seguro
- Revisar la unión y su abrazadera: Con cada cambio de filtro: que el caucho no esté rajado y la abrazadera esté firme. · Práctica de taller. Aproximado

## Fuentes y certezas
- Seguro: Catálogo de partes Yamaha Crypton FI 115 (BF24, Colombia 2019), fig. 6 «Admisión»: números, nombres, cantidades y códigos.
- Seguro: Perno del inyector 10 N·m: manual de taller Crypton FI 115, «Cuerpo del acelerador e inyector» (PDF p. 79-82, impresas 5-23 a 5-26).
- Seguro: Filtro cada 15.000 km y limpieza del tubo de drenaje: manual del propietario Crypton FI, cuadro de mantenimiento (p. 41) y «Filtro de aire» (p. 49-50).
- Aprox.: Forma de las piezas: dibujos propios de TallerYa, no a escala (parten de la admisión de otra Yamaha con inyección).
- Aprox.: Funcionamiento, fallas y orden del desarme: práctica de taller y manual del propietario.

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `manual-propietario-crypton-fi.pdf` (manual de propietario, sin torques de chasis ni motor; 97 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 33 (impresa 5-2, 3 piezas), 42 (impresa 7-5, 3 piezas), 78 (impresa 9-1, 3 piezas), 89 (impresa 13-5, 2 piezas), 90 (impresa 13-6, 2 piezas), 91 (impresa 13-7, 2 piezas)
- `manual-taller-crypton-fi-115.pdf` (manual de servicio; 199 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 57 (impresa 5-1, 5 piezas), 79 (impresa 5-23, 7 piezas), 80 (impresa 5-24, 6 piezas), 81 (impresa 5-25, 6 piezas), 82 (impresa 5-26, 7 piezas), 194 (impresa 8-4, 7 piezas)
- `manual-usuario-crypton-fi.pdf` (manual de propietario, sin torques de chasis ni motor; 101 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 31 (impresa 4-3, 3 piezas), 41 (impresa 6-3, 3 piezas), 48 (impresa 6-10, 3 piezas), 49 (impresa 6-11, 3 piezas), 50 (impresa 6-12, 4 piezas), 73 (impresa 7-1, 2 piezas)
  claves buscadas: abrazadera, admisión, bujes, caucho, combustible, crypton, cuerpo, drenaje, filtro, grapa, inyector, manguera, múltiple, perno, pernos, presilla, sello, tornillos, unión · para más: `buscar_manual.py crypton-bf24 "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Torques de los pernos del múltiple (3) y del cuerpo (5): no aparecen en las páginas de la admisión del manual de taller.
- Amortiguadores 2 y 3 (25, 26): se dibujan como cauchos de apoyo sobre la caja; el catálogo no dice dónde van exactamente.
- La unión (17) se dibuja lisa con la biblioteca; la real es corrugada.
- El guardapiernas que se quita primero va en otra lámina.
