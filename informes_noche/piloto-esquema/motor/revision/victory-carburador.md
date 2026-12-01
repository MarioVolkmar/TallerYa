<!-- json 6799f6e0e826 -->
# Revisión rápida · victory-carburador

Carburador · Victory One MP · catálogo victory-one fig. 17 · página `motor/victory-carburador.html` · hermana `sport100-carburador` (lo heredado sin cambio ya se revisó allá y va resumido)

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 2 avisos.
  - aviso: armado transparente: 30·30 y 32·32 muy juntos (2.4 px de radio); solo se ven al tocar la pieza
  - aviso: v2.grupos[cuerpo]: «Desarmar» no mueve 10
- Medición: Bloqueantes: ninguno · Medible APRUEBA · Notas estimadas (criterios medibles): 6: 5 · 8: 4.7 · 9: 4.3 · 10: 5.0 · 11: 4.7 · 12: 4.8  → promedio 4.75

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 Carburador ×1 · 2 Manguera de la tapa ×1 · 3 Tapa del carburador ×1 · 4 Empaque de la tapa ×1 · 5 Resorte de la cortina ×1 · 6 Soporte de la aguja ×1 · 7 Pin de seguridad de la aguja ×1 · 8 Aguja de la cortina ×1 · 9 Cortina ×1 · 10 Cuerpo del carburador ×1 · 11 Aguja del aire ×1 · 12 Resorte de la aguja del aire ×1 · 13 Tornillo del ralentí ×1 · 14 Resorte del tornillo del ralentí ×1 · 15 O-ring del carburador ×1 · 16 Abrazadera de la manguera del cuerpo ×1 · 17 Manguera del cuerpo ×1 · 18 Difusor ×1 · 19 Base del chiclé de alta ×1 · 20 Chiclé de alta ×1 · 21 Boquerel de baja ×1 · 22 Buje del carburador ×1 · 23 Pasador de la flota ×1 · 24 Aguja de la flota ×1 · 25 Flota ×1 · 26 Empaque de la taza ×1 · 27 Taza del carburador ×1 · 28 Arandela del tornillo de drenaje ×1 · 29 Tornillo de drenaje ×1 · 30 O-ring de arriba del filtro ×1 · 31 O-ring del tapón del filtro ×1 · 32 Filtro de gasolina ×1 · 33 Tapón del filtro ×1 · 34 Abrazadera de la manguera de gasolina ×1 · 35 Manguera de gasolina ×1 · 36 O-ring del grifo ×1 · 37 Grifo de gasolina ×1 · 38 Arandelas del grifo ×2 · 39 Tornillos del grifo ×2 · 40 Arandela de la aguja del aire ×1

## Grupos (nombre (id); tornillería aparte)
- **Tapa, cortina y aguja** [tapa]: Tapa del carburador (3), Manguera de la tapa (2), Empaque de la tapa (4), Resorte de la cortina (5), Cortina (9), Aguja de la cortina (8), Soporte de la aguja (6), Pin de seguridad de la aguja (7)
- **Grifo y manguera de gasolina** [grifo]: Grifo de gasolina (37), O-ring del grifo (36), Manguera de gasolina (35) · Tornillos y arandelas del grifo (39, 38) · Abrazadera de la manguera de gasolina (34)
- **Cuerpo, chiclés y mangueras** [cuerpo]: Cuerpo del carburador (10), O-ring del carburador (15), Manguera del cuerpo (17), Buje del carburador (22), Difusor (18), Base del chiclé de alta (19), Chiclé de alta (20), Boquerel de baja (21) · Abrazadera de la manguera del cuerpo (16)
- **Taza, flota y filtro** [taza]: Taza del carburador (27), Empaque de la taza (26), Flota (25), Aguja de la flota (24), Pasador de la flota (23), Tapón del filtro (33), O-ring del tapón del filtro (31), Filtro de gasolina (32), O-ring de arriba del filtro (30) · Tornillo de drenaje y su arandela (29, 28)
- **Tornillos de ajuste** [ajuste]: Aguja del aire (11), Tornillo del ralentí (13) · Resortes y arandela de los tornillos de ajuste (12, 14, 40)

## Desarme
1. Antes. Afloja el acelerador y suelta el cable del choke. Motor frío, grifo en OFF, sin chispas y un trapo debajo. Saca la manguera (2), la tapa (3) con su empaque (4), la cortina (9) y su resorte (5). Al armar: acelerador que vuelve solo y sin goteo antes de prender.
2. Aguja. Con la cortina fuera, comprime su resorte y suelta el cable. Saca el soporte (6) y la aguja (8) con su pin de seguridad (7). Al armar: el pin en la misma ranura de la aguja.
3. Filtro, en la moto. Motor frío, grifo en OFF, sin chispas y un trapo debajo: vacía la taza por el drenaje (29) en un recipiente. Desenrosca el tapón (33) y saca el filtro (32) y sus o-rings (arriba (30) y del tapón (31)). Al armar: que no gotee antes de prender.
4. Bajarlo. Motor frío, grifo en OFF, sin chispas, trapo debajo: suelta la manguera de gasolina (35) pinzada (abrazadera (34)). Suelta la manguera del cuerpo (17) (abrazadera (16)), el ducto del filtro y las tuercas; saca el o-ring (15). Al armar: o-ring nuevo, sin goteo.
5. Grifo. Ya en el banco, sin chispas y con un trapo debajo. Si gotea o no cierra, quita los dos tornillos (39) con sus arandelas (38) y saca el grifo (37) con su o-ring (36). Al armar: o-ring nuevo y revisa que no gotee en ON ni en OFF antes de prender.
6. Taza. Ya en el banco, sin chispas y con un trapo debajo. Quita los tornillos de la taza (27) y bájala (con el grifo, si no lo sacaste) con su empaque (26) y su tornillo de drenaje (29) con su arandela (28). Al armar: empaque nuevo y revisa que no gotee antes de prender.
7. (heredado)
8. Chiclés. Desenrosca el chiclé de alta (20), su base (19), el difusor (18) y el boquerel de baja (21), y saca el buje (22). Límpialos con limpiador y aire, nunca con alambre: agranda el orificio.
9. Ajuste. Cierra la aguja del aire (11) suave contando vueltas y sácala con su resorte (12) y arandela (40); igual el tornillo (13) y su resorte (14). Al armar: 1½ vueltas en Medellín; ralentí 1.500 ± 100 rpm en caliente.

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **2 · Manguera de la tapa** · cambia · basico · Manguera · 1 pieza · aprox.: sirve
  - que: El tubo de caucho que sale de la tapa (3) y guía el cable del acelerador.
  - sirve: Protege el cable a la entrada de la tapa y no deja entrar agua ni polvo a la cortina.
  - porque: Rajada o suelta, va nueva: es barata.
  - cuando: Revísala cada vez que quites la tapa o cambies el cable.
  - fallas: desgaste: El caucho se reseca y se raja con el sol y el calor.
  - sintomas: Acelerador duro o que no vuelve bien después de lavar la moto.
  - arrastra: Si la manguera de la tapa se raja → entra agua → la cortina (9) se pega y el acelerador no vuelve.
- **3 · Tapa del carburador** · reutiliza · facil · Tapa carburador · 1 pieza · también en el kit ref. 1 (carburador completo, PGC16100A2A00) · aprox.: porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: Sana se vuelve a usar con su empaque (4) en buen estado.
  - cuando: (heredado)
  - fallas: golpe: El codo se parte.; (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 9, 5 · efectos: 0
- **4 · Empaque de la tapa** · cambia · basico · Empaque tapa carburador · 1 pieza · también en el kit ref. 1 (carburador completo, PGC16100A2A00) · aprox.: sirve
  - que: El anillo que sella la tapa (3) sobre la torre del cuerpo.
  - sirve: No deja entrar agua ni aire falso por arriba de la cortina.
  - porque: Si está aplastado, roto o duro, va nuevo cuando abras la tapa.
  - cuando: Revísalo cada vez que quites la tapa.
  - fallas: edad: Se aplasta y se endurece con el calor.
  - sintomas: Entra agua a la torre de la cortina.; La tapa queda floja aunque esté apretada.
  - arrastra: Empaque aplastado → entra agua → la cortina (9) se oxida y se pega.
- **5 · Resorte de la cortina** · cambia · facil · Resorte valvula carburador · 1 pieza · también en el kit ref. 1 (carburador completo, PGC16100A2A00) · aprox.: porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: edad: Se cansa y pierde fuerza.
  - sintomas: (heredado); El ralentí queda alto.
  - arrastra: (heredado)
  - conecta: 9, 3 · efectos: 0
- **6 · Soporte de la aguja** · reutiliza · medio · Pin · 1 pieza · también en el kit ref. 1 (carburador completo, PGC16100A2A00) · aprox.: porque, cuando
  - que: La pieza que el catálogo llama «pin»: va dentro de la cortina (9) y aprieta la aguja (8) en su sitio.
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado)
  - arrastra: (heredado)
- **7 · Pin de seguridad de la aguja** · reutiliza · medio · Pin seguridad · 1 pieza · también en el kit ref. 1 (carburador completo, PGC16100A2A00) · aprox.: porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado)
  - arrastra: Si el pin de seguridad se afloja → la aguja (8) baja de ranura → la mezcla cambia a media aceleración.
- **8 · Aguja de la cortina** · cambia · facil · Aguja cortina carburador · 1 pieza · también en el kit ref. 1 (carburador completo, PGC16100A2A00) · aprox.: porque, cuando
  - que: La aguja cónica que cuelga de la cortina (9) y entra en el difusor (18). Arriba tiene ranuras para su pin (7).
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); golpe: Se dobla al sacarla.
  - sintomas: (heredado); Humo negro o consumo alto.
  - arrastra: (heredado)
  - conecta: 9, 18 · efectos: 0
- **9 · Cortina** · repara · facil · Cortina carburador · 1 pieza · también en el kit ref. 1 (carburador completo, PGC16100A2A00) · aprox.: porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); Ralentí alto que no baja.
  - arrastra: (heredado)
  - conecta: 3, 5, 8 · efectos: 0
- **10 · Cuerpo del carburador** · repara · taller · Cuerpo carburador · 1 pieza · también en el kit ref. 1 (carburador completo, PGC16100A2A00) · aprox.: porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: Si se tapan los conductos del cuerpo → el boquerel de baja (21) no chupa → el ralentí se cae.
  - conecta: 9, 20, 25 · efectos: 0
- **11 · Aguja del aire** · reutiliza · taller · Tornillo aire · 1 pieza · también en el kit ref. 1 (carburador completo, PGC16100A2A00) · aprox.: porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 13, 21 · efectos: 0
- **12 · Resorte de la aguja del aire** · reutiliza · taller · Resorte tornillo aire · 1 pieza · también en el kit ref. 1 (carburador completo, PGC16100A2A00) · aprox.: porque, cuando
  - que: El resorte de la aguja del aire (11).
  - sirve: Frena la aguja para que no se mueva con la vibración.
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado)
  - arrastra: Si el resorte se vence → la aguja del aire se corre con la vibración → la mezcla del ralentí cambia sola.
- **13 · Tornillo del ralentí** · reutiliza · taller · Tornillo ralenti · 1 pieza · también en el kit ref. 1 (carburador completo, PGC16100A2A00) · aprox.: porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 9, 11 · efectos: 0
- **14 · Resorte del tornillo del ralentí** · reutiliza · taller · Resorte · 1 pieza · también en el kit ref. 1 (carburador completo, PGC16100A2A00) · aprox.: sirve
  - que: El resorte que va en el tornillo del ralentí (13).
  - sirve: Frena el tornillo para que no se mueva con la vibración.
  - porque: Se reutiliza si frena firme; si está vencido u oxidado, va nuevo.
  - cuando: Míralo cada vez que saques el tornillo del ralentí.
  - fallas: edad: Se vence o se oxida y deja de frenar el tornillo.
  - sintomas: (heredado)
  - arrastra: Si el resorte se vence → el tornillo (13) se corre → el ralentí cambia solo.
- **15 · O-ring del carburador** · cambia · taller · O_ring · 1 pieza · también en el kit ref. 1 (carburador completo, PGC16100A2A00) · aprox.: porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
- **16 · Abrazadera de la manguera del cuerpo** · reutiliza · basico · Abrazadera · 1 pieza · aprox.: sirve
  - que: La abrazadera que aprieta la manguera (17) en la boquilla del cuerpo.
  - sirve: No deja que la manguera se salga con la vibración.
  - porque: Si aprieta firme, se vuelve a poner; si quedó abierta, va nueva.
  - cuando: Revísala cada vez que sueltes la manguera.
  - fallas: desgaste: Pierde tensión con el calor.
  - sintomas: La manguera del cuerpo está suelta o se sale.
  - arrastra: Si la abrazadera se afloja → la manguera (17) se sale.
- **17 · Manguera del cuerpo** · cambia · facil · Manguera · 1 pieza · aprox.: sirve
  - que: La manguera que sale de la boquilla del cuerpo (10) hacia abajo.
  - sirve: Deja respirar la taza y saca lejos del motor la gasolina que sobra si rebosa (aprox., por el plano).
  - porque: Una manguera rajada no se repara con cinta: va nueva, con su abrazadera (16) en buen estado.
  - cuando: (heredado)
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: Si la manguera del cuerpo se tapa o se dobla → la taza no respira y la gasolina no baja pareja: la moto falla.
- **18 · Difusor** · repara · taller · Difusor · 1 pieza · también en el kit ref. 1 (carburador completo, PGC16100A2A00) · aprox.: porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado)
  - arrastra: Si el difusor se ovala → mezcla rica, humo negro y bujía con hollín.
- **19 · Base del chiclé de alta** · repara · taller · Boquerel · 1 pieza · también en el kit ref. 1 (carburador completo, PGC16100A2A00) · aprox.: porque, cuando
  - que: La pieza roscada que el catálogo llama «boquerel»: une el chiclé de alta (20) con el difusor (18).
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado)
  - arrastra: (heredado)
- **20 · Chiclé de alta** · repara · taller · Boquerel deta · 1 pieza · también en el kit ref. 1 (carburador completo, PGC16100A2A00) · aprox.: porque, cuando
  - que: El chiclé grande, abajo del boquerel (19): mide la gasolina a media y alta aceleración. Su número no lo da el catálogo.
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 8, 21, 10 · efectos: 0
- **21 · Boquerel de baja** · repara · taller · Boquerel de baja · 1 pieza · también en el kit ref. 1 (carburador completo, PGC16100A2A00) · aprox.: porque, cuando
  - que: El chiclé fino del ralentí. Su número no lo da el catálogo.
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado); Prende solo con el choke.
  - arrastra: (heredado)
  - conecta: 11, 20 · efectos: 0
- **22 · Buje del carburador** · cambia · taller · Buje carburador · 1 pieza · también en el kit ref. 1 (carburador completo, PGC16100A2A00) · aprox.: que, sirve
  - que: El buje en forma de copa que va en el cuerpo (10), junto al chiclé y el boquerel.
  - sirve: Tapa un conducto del cuerpo (aprox., por el plano).
  - porque: Si está roto o falta, va nuevo: es barato.
  - cuando: Míralo cada vez que desarmes el carburador.
  - fallas: edad: Se endurece o se raja con los años.
  - sintomas: Falta o está roto al desarmar.
  - arrastra: Buje roto → puede entrar aire falso o mugre al cuerpo.
- **23 · Pasador de la flota** · reutiliza · taller · Pasador flota carburador · 1 pieza · también en el kit ref. 1 (carburador completo, PGC16100A2A00) · aprox.: porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado)
  - arrastra: (heredado)
- **24 · Aguja de la flota** · cambia · taller · Aguja flota carburador · 1 pieza · también en el kit ref. 1 (carburador completo, PGC16100A2A00) · aprox.: porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: Marcada no sella: va nueva; revisa la flota en el mismo desarme.
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado); Bujía negra.
  - arrastra: (heredado)
  - conecta: 25, 10 · efectos: 0
- **25 · Flota** · cambia · taller · Flota carburador · 1 pieza · también en el kit ref. 1 (carburador completo, PGC16100A2A00) · aprox.: porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: La taza rebosa.; (heredado)
  - arrastra: (heredado)
  - conecta: 24, 10 · efectos: 0
- **26 · Empaque de la taza** · cambia · taller · Empaque taza carburador · 1 pieza · también en el kit ref. 1 (carburador completo, PGC16100A2A00) · aprox.: porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Cámbialo cada vez que abras la taza.
  - fallas: edad: La gasolina lo hincha o lo endurece.; (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 10 · efectos: 0
- **27 · Taza del carburador** · reutiliza · taller · Taza carburador · 1 pieza · también en el kit ref. 1 (carburador completo, PGC16100A2A00) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El vaso de abajo donde se guarda la gasolina; adentro van la flota (25) y su aguja (24), y en su base, el filtro (32).
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado)
  - arrastra: Mugre o agua al fondo de la taza → se tapa el boquerel de baja (21) → el ralentí se cae.
- **28 · Arandela del tornillo de drenaje** · cambia · taller · Arandela · 1 pieza · también en el kit ref. 1 (carburador completo, PGC16100A2A00) · aprox.: porque, cuando
  - que: La arandela del tornillo de drenaje (29).
  - sirve: Sella el tornillo para que la taza no gotee.
  - porque: No se repara: cada vez que saques el tornillo de drenaje, va una nueva; si solo lo aflojaste para vaciar la taza y no gotea, sigue.
  - cuando: Cámbiala cada vez que saques el tornillo de drenaje.
  - fallas: (heredado); calor: El calor del motor la reseca y la agrieta.; (heredado)
  - sintomas: (heredado)
  - arrastra: Si la arandela del drenaje se vence → gotea gasolina sobre el motor caliente.
- **29 · Tornillo de drenaje** · reutiliza · taller · Tornillo drenaje · 1 pieza · también en el kit ref. 1 (carburador completo, PGC16100A2A00) · aprox.: porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
- **30 · O-ring de arriba del filtro** · cambia · basico · O_ring · 1 pieza · también en el kit ref. 1 (carburador completo, PGC16100A2A00) · aprox.: sirve
  - que: El anillo de caucho que va arriba del filtro (32), contra la taza (27).
  - sirve: Sella el filtro en su asiento para que la gasolina no pase por un lado.
  - porque: Si está aplastado, duro o roto, va nuevo cuando saques el filtro.
  - cuando: Revísalo cada vez que limpies el filtro.
  - fallas: edad: Se endurece y se aplasta con la gasolina.
  - sintomas: Mugre al fondo de la taza o chiclés tapados aunque el filtro esté limpio.
  - arrastra: O-ring aplastado → la mugre pasa por un lado del filtro (32) → se tapan el chiclé y el boquerel.
- **31 · O-ring del tapón del filtro** · cambia · basico · O_ring · 1 pieza · también en el kit ref. 1 (carburador completo, PGC16100A2A00) · aprox.: sirve
  - que: El anillo de caucho que sella el tapón (33) contra la base de la taza (27).
  - sirve: No deja gotear la gasolina por el tapón.
  - porque: Si está aplastado, duro o roto, va nuevo cuando saques el tapón.
  - cuando: Revísalo cada vez que limpies el filtro.
  - fallas: edad: Se endurece y se aplasta con la gasolina.
  - sintomas: Gotea gasolina por el tapón de la taza.
  - arrastra: O-ring duro → gotea gasolina sobre el motor caliente: riesgo de incendio.
- **32 · Filtro de gasolina** · repara · basico · Filtro gasolina · 1 pieza · también en el kit ref. 1 (carburador completo, PGC16100A2A00) · aprox.: sirve
  - que: La malla fina que va en la base de la taza (27), debajo de su tapón (33).
  - sirve: Atrapa la mugre de la gasolina para que no tape el chiclé ni el boquerel.
  - porque: Se lava con gasolina limpia y aire; si la malla está rota, va nuevo.
  - cuando: Límpialo a los 500 km y luego cada 5.000 km (manual, p. 41).
  - fallas: mugre: Se tapa con óxido del tanque y mugre de la gasolina.; desgaste: La malla se rompe y deja pasar la mugre.
  - sintomas: La moto se apaga o pierde fuerza a media aceleración.; El ralentí se cae y hay mugre al fondo de la taza.
  - arrastra: Filtro tapado → llega poca gasolina al chiclé y el boquerel → la moto se apaga al acelerar.
- **33 · Tapón del filtro** · reutiliza · basico · Tapon filtro gasolina · 1 pieza · también en el kit ref. 1 (carburador completo, PGC16100A2A00) · aprox.: sirve
  - que: El tapón roscado de la base de la taza (27) que guarda el filtro (32).
  - sirve: Cierra la taza por abajo y deja sacar el filtro para limpiarlo.
  - porque: Se reutiliza si la rosca está sana; apriétalo suave a mano y un poco más con la llave.
  - cuando: Quítalo cada vez que limpies el filtro.
  - fallas: rosca: Apretado de más, daña la rosca blanda de la taza.
  - sintomas: Gotea gasolina por la base de la taza.
  - arrastra: Tapón flojo → gotea gasolina sobre el motor: riesgo de incendio.
- **34 · Abrazadera de la manguera de gasolina** · reutiliza · basico · Abrazadera · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La abrazadera que aprieta la manguera de gasolina (35) en la boquilla del grifo (37).
  - sirve: No deja que la manguera se salga ni gotee.
  - porque: Si aprieta firme, se vuelve a poner; si quedó abierta, va nueva.
  - cuando: Revísala cada vez que sueltes la manguera de gasolina.
  - fallas: desgaste: Pierde tensión con el calor y la manguera se afloja.
  - sintomas: Gotea gasolina por la boquilla del grifo, donde entra la manguera.
  - arrastra: Si la abrazadera se afloja → la manguera gotea gasolina sobre el motor.
- **35 · Manguera de gasolina** · cambia · basico · Manguera · 1 pieza · aprox.: que, sirve
  - que: La manguera que baja del tanque y entra en la boquilla del grifo (37).
  - sirve: Lleva la gasolina del tanque al carburador.
  - porque: Rajada, dura o hinchada, va nueva.
  - cuando: Revísala a los 500 km y luego cada 5.000 km (manual, p. 41).
  - fallas: edad: Se reseca y se raja con el calor y los años.
  - sintomas: Olor a gasolina o gotas en la manguera.; La moto se apaga por falta de gasolina.
  - arrastra: Si la manguera de gasolina se raja → gotea sobre el motor caliente: riesgo de incendio.
- **36 · O-ring del grifo** · cambia · taller · O_ring · 1 pieza · también en el kit ref. 1 (carburador completo, PGC16100A2A00) · aprox.: que, sirve
  - que: El anillo de caucho entre el grifo (37) y la taza (27).
  - sirve: Sella la unión para que no gotee la gasolina.
  - porque: Va nuevo cada vez que saques el grifo.
  - cuando: Cámbialo cada vez que saques el grifo.
  - fallas: edad: Se endurece y se aplasta con la gasolina.
  - sintomas: Gotea gasolina por la unión del grifo con la taza.
  - arrastra: O-ring duro → gotea gasolina sobre el motor caliente: riesgo de incendio.
- **37 · Grifo de gasolina** · reutiliza · taller · Leva choke · 1 pieza · también en el kit ref. 1 (carburador completo, PGC16100A2A00) · aprox.: que
  - que: La llave de la gasolina, atornillada al costado de la taza (27) con dos tornillos (39); a su boquilla llega la manguera de gasolina (35). El catálogo lo nombra como leva del choke.
  - sirve: Abre (ON) o cierra (OFF) el paso de la gasolina del tanque al carburador (manual, p. 25).
  - porque: Si gotea o no cierra, va nuevo: no se repara por dentro.
  - cuando: Revísalo a los 500 km y luego cada 5.000 km (manual, p. 41).
  - fallas: desgaste: El sello de adentro se gasta y ya no cierra en OFF.; mugre: Se tapa con mugre del tanque.
  - sintomas: Gotea gasolina por el grifo.; Con el grifo en OFF la taza se sigue llenando y rebosa.; La moto se apaga por falta de gasolina aunque haya en el tanque.
  - arrastra: Grifo que no cierra → la taza rebosa con la moto parada → riesgo de incendio.
- **38 · Arandelas del grifo** · reutiliza · taller · Arandela 4mm · 2 piezas · también en el kit ref. 1 (carburador completo, PGC16100A2A00) · aprox.: sirve
  - que: Las dos arandelas de los tornillos del grifo (39) (la medida va en «Para pedirla»).
  - sirve: Reparten el apriete para no marcar el grifo.
  - porque: Se reutilizan si están planas; si faltan, van nuevas.
  - cuando: Míralas cada vez que saques el grifo.
  - fallas: falta: Se pierden al desarmar.
  - sintomas: Tornillo del grifo flojo.
  - arrastra: Sin arandela → el tornillo se afloja con la vibración.
- **39 · Tornillos del grifo** · reutiliza · taller · Tornillo 4×12 · 2 piezas · también en el kit ref. 1 (carburador completo, PGC16100A2A00) · aprox.: sirve
  - que: Los dos tornillos que sujetan el grifo (37) a la taza (la medida va en «Para pedirla»).
  - sirve: Aprietan el grifo contra su o-ring (36).
  - porque: Se reutilizan si la rosca y la cabeza están sanas; apriétalos suave.
  - cuando: Revísalos cada vez que saques el grifo.
  - fallas: rosca: Apretados de más barren la rosca blanda de la taza.
  - sintomas: El grifo está flojo o gotea por la unión.
  - arrastra: Tornillo flojo → el o-ring (36) no aprieta y gotea gasolina.
- **40 · Arandela de la aguja del aire** · reutiliza · taller · Arandela · 1 pieza · también en el kit ref. 1 (carburador completo, PGC16100A2A00) · aprox.: porque, cuando
  - que: La arandela que va con el resorte de la aguja del aire (11).
  - sirve: Asienta el resorte de la aguja del aire.
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado)
  - arrastra: (heredado)
- fichas con los textos principales heredados: 5, 7, 9, 10, 11, 13, 15, 18, 23, 25, 29

## Cómo funciona
1. 1 · Abres el grifo. Con el grifo (37) en ON, la gasolina baja del tanque, pasa por el filtro (32) y entra por la aguja de corte (24), abierta porque la flota (25) está abajo. La taza se va llenando.
2. (heredado)
3. 3 · Ralentí. La cortina (9) está casi cerrada. El aire que pasa por debajo chupa gasolina por el boquerel de baja (21): poca, la justa para unas 1.500 rpm.
4. 4 · Aceleras. El cable sube la cortina y con ella la aguja (8). Entra más aire y la aguja, que es cónica, destapa más el difusor (18): pasa más gasolina del chiclé de alta (20) en la misma proporción.
5. (heredado)
6. (heredado)

## Si falla
- **Agua en la gasolina**: Cuerpo del carburador: El agua pesa más que la gasolina: entra al carburador y se junta al fondo de la taza (27), debajo del cuerpo (10). → Boquerel de baja: Tapa primero el boquerel de baja, el más fino: el ralentí se cae. → Chiclé de alta: Si sigue, llega al chiclé de alta: la moto se apaga al acelerar.
- **Aguja de corte rayada**: Aguja de la flota: La punta se marca con los años y deja de sellar. → Flota: Aunque la flota suba y empuje, la aguja rayada no sella: la taza rebosa. → Manguera del cuerpo: La gasolina que sobra sale por la manguera del cuerpo (17) y puede caer sobre el motor caliente: riesgo de incendio.
- **Grifo que no cierra**: Grifo de gasolina: El grifo (37) se gasta por dentro y ya no cierra en OFF. → Aguja de la flota: Con la moto parada la gasolina sigue llegando y, si la aguja de corte (24) no sella del todo, la taza se llena de más. → Manguera del cuerpo: La taza rebosa por la manguera del cuerpo (17): charco y olor a gasolina donde parqueas; riesgo de incendio.

## Cuándo
- Filtro de aire: Límpialo cada 5.000 km y cámbialo cada 10.000 km; con polvo, antes. · Manual de garantía y mantenimiento Victory ONE MP, Auteco (sep-2025), https://media.autecomobility.com/recursos/pdf/manuales/manuales-combustion-septiembre-2025/Manual-de-garantia-y-mantenimiento-ONE-MP.pdf, tabla p. 41; consultado el 29-nov-2026 Seguro
- Revisar, limpiar y ajustar el carburador: En el servicio de los 500 km y luego cada 5.000 km. En taller, antes si prende mal o se apaga. · Manual de garantía y mantenimiento Victory ONE MP (Auteco, sep. 2025), tabla (p. 41). Seguro
- Ralentí y aguja del aire: Con el motor caliente: 1.500 ± 100 rpm; aguja del aire a 1½ vueltas entre 1.000 y 2.000 m. Cada 5.000 km. · Manual de garantía y mantenimiento Victory ONE MP (Auteco, sep. 2025), pp. 40-41. Seguro
- Filtro de gasolina: Límpialo en el servicio de los 500 km y luego cada 5.000 km; si llega mugre a la taza, antes. · Manual de garantía y mantenimiento Victory ONE MP (Auteco, sep. 2025), tabla (p. 41). Seguro
- Grifo y mangueras de gasolina: Revisa que no goteen y que el grifo cierre a los 500 km y luego cada 5.000 km. El choke, igual. · Manual de garantía y mantenimiento Victory ONE MP (Auteco, sep. 2025), tabla: línea de combustible y choke (p. 41). Seguro

## Fuentes y certezas
- Seguro: Números, nombres, códigos y cantidades de las 40 piezas: catálogo de partes Victory One MP 2026 (Auteco), fig. 17 «Carburador» (pp. 33-34).
- Seguro: Ralentí 1.500 ± 100 rpm y tornillo del aire a 1 vuelta (0-1.000 m), 1½ (1.000-2.000 m) o 2 (2.000-3.000 m), ± ¼: Manual de garantía y mantenimiento Victory ONE MP (Auteco, sep. 2025), p. 40. Carburador: revisar, limpiar y ajustar; filtro de combustible: limpiar; choke y línea de combustible: revisar, a los 500 km y cada 5.000 km; filtro de aire: limpiar cada 5.000 y cambiar cada 10.000 km: tabla, p. 41.
- Seguro: Grifo de gasolina en un costado del carburador, con ON y OFF: Manual de garantía y mantenimiento Victory ONE MP (Auteco, sep. 2025), p. 25. Choke con palanca en el comando izquierdo: p. 23.
- Aprox.: Vista, proporciones y lugar de cada pieza dentro del cuerpo: deducidos del plano; el arte parte del carburador de otra lámina TallerYa del mismo tipo.
- Aprox.: La pieza 37 el catálogo la nombra como leva del choke; por el plano (atornillada a la taza, con la boquilla de la manguera 35) y el manual (p. 25) es el grifo. La función del buje 22: por el plano.
- Aprox.: Número de los chiclés y nivel de la flota: no están en el manual del propietario; van como «manual de servicio».

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `victory-one-mp-colombia-manual-propietario.pdf` (manual de propietario, sin torques de chasis ni motor; 79 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 29 (impresa -, 3 piezas), 40 (impresa -, 3 piezas), 42 (impresa -, 5 piezas), 50 (impresa -, 3 piezas), 62 (impresa -, 3 piezas), 71 (impresa -, 3 piezas)
  claves buscadas: abrazadera, aguja, arandela, arandelas, arriba, boquerel, carburador, chiclé, cortina, cuerpo, difusor, empaque, filtro, flota, grifo, manguera, pasador, resorte, seguridad, soporte, tapón, tornillo, tornillos, victory · para más: `buscar_manual.py victory-one "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Número de los chiclés de alta y de baja y nivel de la flota: manual de servicio (el catálogo no los da).
- Los tornillos de la taza no tienen fila en la tabla del catálogo (vendrían con el cuerpo).
- Contenido del carburador completo (kit 1): aprox., todas las piezas menos mangueras y abrazaderas.
- Pieza 37: el catálogo dice leva del choke y aquí va como grifo (plano y manual p. 25): confirmarlo en una moto. El choke de cable actúa en el cuerpo, sin repuesto propio en esta figura.
- Función exacta del buje 22: por el plano.
