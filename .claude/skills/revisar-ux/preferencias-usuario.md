# Preferencias del usuario (segunda capa, sobre la congruencia con la guía)

Gustos que el usuario ya expresó al corregir entregas. Se revisan **después** de la regla 1 (congruencia con
[anexo-guia.md](anexo-guia.md)) y **antes** del resto de la lista. Cada regla: qué, antes → después, de dónde salió.

**Cómo se aprende:** cuando el usuario corrija un detalle visual, la sesión que lo arregla agrega aquí la regla
(o amplía el ejemplo de una que ya existe: **no duplicar**), con fecha y página. Formato:
`N. **Regla corta.** Antes: … → Después: … _(fecha · página)_`. Si la regla contradice otra, gana la más reciente y la
vieja se borra. Luego se copia el archivo al respaldo (`~/.claude/skills_respaldo/tallerya/revisar-ux/`).

## Forma y componentes
1. **Nada punteado.** Ni recuadros, ni avisos, ni separadores con borde punteado; solo las zonas para subir archivos.
   Antes: aviso «Mi ruta · tu jornada…» con borde punteado en `/garaje/` → Después: se quitó; una chapa pequeña «Trabajo» en la tarjeta. _(19-nov · garaje)_
2. **Nada de enlaces subrayados sueltos.** Una acción es un botón secundario o un chip; el subrayado solo dentro de una frase,
   y nunca enlaces naranjas que rompan el renglón. Antes: «Ajustes», «ver», «Gastos: Gastos y consumo.» →
   Después: botón con ícono de engranaje «Ajustes», botón «Ver gastos y consumo →». _(16 y 19-nov · Mi ruta, despiece)_
3. **Los botones respiran.** El texto nunca toca el borde ni se corta; si no cabe, texto más corto o el botón a todo
   el ancho en el celular. Antes: «Cerrar jornada» pegado al borde → Después: relleno, interlineado y los dos botones apilados a 375 px. _(19-nov · franja Moto de trabajo)_
4. **Los controles van dentro de su tarjeta.** Interruptores, «Eliminar» y similares viven en la tarjeta a la que
   pertenecen (barra de edición abajo, separada por una línea fina), nunca sueltos debajo. Antes: «La uso para trabajar»
   fuera de la tarjeta → Después: dentro, a la izquierda, con «Eliminar» a la derecha a la misma altura. _(19-nov · garaje, modo Editar)_
5. **Lo que sobresale de una tarjeta acompaña su hover.** Chapas, sellos y etiquetas pegadas al borde se mueven con
   la tarjeta (mismo desplazamiento −2/−3 px y 0,2 s), también con foco. Antes: la chapa «Trabajo» quieta mientras la
   tarjeta subía → Después: se elevan juntas. _(19-nov · garaje)_
6. **Nada tapa nada.** Botones flotantes, WhatsApp, Chispa o la barra inferior no se montan sobre textos ni dibujos.
   Antes: el horario de la tarjeta de taller tapado por el botón de WhatsApp → Después: espacio reservado para el botón. _(19-nov · tarjeta de taller)_
7. **Pequeño y discreto antes que grande.** Píldoras, botones compactos, nada de filas de botones grandes ni barras
   fijas toscas en el celular. Antes: botones grandes «Pedir repuesto» y «Talleres», barra fija «Ver ficha» → Después: botones compactos en la ficha. _(15/16-nov · despiece)_

## Jerarquía
8. **El protagonista de cada página va primero.** En el detalle de la moto manda la moto (estado, agenda, dibujo); lo
   secundario (Ruta, plan de trabajo, promociones) va discreto y no de primero. Antes: tarjeta grande de Ruta arriba
   del detalle → Después: franja compacta dentro de la agenda. _(19-nov · detalle de moto)_
9. **Los sellos muestran solo lo positivo.** «Verificado por TallerYa» con lo que sí se revisó; nunca una lista de lo
   que falta, y sin verificación no hay sello. Antes: sección «02 Lo que revisó TallerYa» con guiones que parecían
   fallas → Después: sello junto al nombre con un desplegable «Identidad confirmada · Experiencia revisada». _(18-nov · ficha del mecánico)_
10. **Avisos legales discretos.** Una línea gris pequeña bajo las acciones, con «Más info» plegable; nunca una caja
    amarilla. Antes: caja amarilla en «Servicios» → Después: «TallerYa conecta; el acuerdo y el pago son con el mecánico. Más info». _(18-nov · ficha del mecánico)_
11. **Poco ruido.** Sin leyendas aparte, sin bloques de «Fuentes y certeza», sin sopas de números; la certeza va
    dentro del texto, discreta. _(15/16-nov · despiece)_ Las fuentes van dentro de su plegable y dichas una vez; un
    enlace de servicio va donde aporta, no suelto al pie. Antes: caja «De dónde sale…» + dos párrafos de origen
    repetidos + «¿Varado?» sueltos bajo ella → Después: una línea gris plegable y «¿Varado?» dentro de «Si falla». _(29-nov · lámina)_

## Textos
12. **Sin instrucciones obvias.** Si el componente se entiende solo, no se explica. Antes: «Toca uno para pedir la visita»
    → Después: chips con una flecha «›» que se mueve con el hover y `title` «Solicitar visita: frenos». _(18-nov · ficha del mecánico)_
13. **Mayúscula inicial siempre** en etiquetas, chips, botones y frases. Antes: «escáner básico, multímetro» → Después: «Escáner básico, Multímetro». _(18-nov · ficha del mecánico)_
14. **El nombre de la sección describe todo su contenido.** Si una sección mezcla cosas, se renombra o se separa.
    Antes: «Papeles de tu moto» con el diagnóstico adentro → Después: nombre que cubre lo que hay (o el diagnóstico en su sección). _(19-nov · garaje)_
15. **Un dato que falta es una acción, no un «—».** Antes: «—» en pico y placa sin placa → Después: «Agrega la placa
    para ver tu pico y placa de hoy y mañana» + botón «Agregar placa». _(19-nov · franja Moto de trabajo)_
16. **De tú, corto y práctico**, sin jerga del catálogo ni «(N)» en el texto. _(15/16-nov · despiece)_

## Dónde va cada cosa (29-nov)
17. **Cada acceso en su sección, sin repetirlo en el detalle de la moto.** El índice de todas las guías va en Talleres
    (menú y directorio), no en el garaje; en la moto solo lo de esa moto. Antes: «Guías de mantenimiento de todas las
    motos» en la agenda de la moto → Después: en el menú Talleres y en el directorio. _(29-nov · detalle de moto)_
18. **Un ajuste ocasional va discreto, junto al dato que afecta.** Antes: selector «¿Cómo la usas?» con botón, suelto en
    la agenda → Después: una línea «Uso: … Cambiar» al pie del tablero de kilometraje que se abre. _(29-nov · detalle de moto)_
19. **Una sola pregunta, un solo dato.** Si algo se elige en dos lugares, es el mismo dato y no hay dos controles en la
    misma página. Antes: «¿Cómo la usas?» y el interruptor «La uso para trabajar» sin conexión → Después: sincronizados
    y en la moto solo el selector. _(29-nov · detalle de moto)_

## Páginas públicas de motos (29-nov)
20. **Listas largas → lo esencial a la vista y el resto plegado.** Una tabla de un renglón por dato y una línea de
    tiempo con fichas cortas, con `{% pleg %}`. Antes: guía por kilometraje con un bloque por cada kilometraje y la misma
    tarea repetida 10 veces (4.800 px en el celular) → Después: «Cada cuánto» (12 renglones) + «Por kilometraje» plegado. _(29-nov · /motos/<moto>/kilometraje/)_
21. **Tarjetas de índice compactas.** Nombre, cilindraje y tipo, y como mucho un ícono de lo que tiene; nada de filas
    de chapas («Guía por km · Fallas · Despiece»). Antes: tarjetas altas con 3 chapas → Después: renglón de 56 px, 2 por fila en el celular y 5 en escritorio. _(29-nov · /motos/)_
22. **«Volver» lleva a donde estabas.** El botón de volver y Atrás del navegador hacen lo mismo; si llegaste desde otra
    página del sitio, vuelve a ella (no al índice). Antes: desde la moto, «Despiece» → «Todas las motos» → Después: «‹ AKT TT 125 DS» y `history.back()`. _(29-nov · despiece)_
23. **La acción abre lo relevante ahí mismo.** Un botón como «Hacer el diagnóstico» abre una ventana (hoja inferior
    en el celular) con lo de ese caso (¿puedo rodar?, qué revisar, la lámina, talleres de la marca) y el enlace a lo completo,
    en vez de mandar a otra página genérica. _(29-nov · falla pública)_
24. **Los interactivos sin ruido arriba.** En una herramienta (lámina, visor) el dibujo sale en la primera pantalla del
    celular: sin títulos repetidos, sin avisos en recuadro antes del dibujo, sin textos de prototipo («solo local») y sin Chispa encima. _(29-nov · lámina del esquema)_
25. **Grupos largos, plegados.** En un índice con muchos grupos (marcas), cada grupo es un desplegable cerrado que
    muestra cuántos tiene; el buscador abre los grupos donde hay coincidencias. _(29-nov · /motos/, pedido; ver relevo)_
26. **Secciones claras y pocas.** Una página con mucho contenido lleva títulos visibles, pocas secciones (p. ej.
    resumen, fallas, mantenimiento, cómo funciona, despiece, talleres), un índice corto o pestañas, y lo largo plegado.
    Antes: página de la moto donde «es muy fácil perderse». _(29-nov · /motos/<moto>/)_
27. **No sobreexplicar.** Si el título se explica solo, sin leyenda; los textos de ayuda y subtítulos, a lo esencial.
    Antes: botón «Despiece pieza por pieza» con una leyenda que repetía lo mismo. _(29-nov · página de la moto)_
    Tampoco botones que repiten el destino de la miga: «Fallas y mantenimiento» bajo el título del despiece, junto a
    «‹ AKT CR4 125» → se quitó. _(29-nov · /despiece/<moto>/)_
29. **Anterior y siguiente son tarjetas.** Etiqueta pequeña, nombre y miniatura; apiladas en el celular. El «Ver más»
    de una ficha abre una ventana con todo, sin salir del dibujo (regla 23). Antes: «← Caja de cambios» como texto
    suelto y «Ver más» que cambiaba de página. _(29-nov · /despiece/<moto>/<conjunto>/)_
30. **Filtros cortos y bloques que invitan.** Un filtro cabe en una fila (agrupa en familias); un destacado se ve con
    miniatura y entrada directa, bajo si hay pocos, y el resto plegado; sin secciones de relleno. Antes: 11 píldoras
    en dos filas, caja «Cómo funciona» casi vacía y «Más de eléctrico» → 4 familias, tarjetas (3 a la vista) y se
    quitó. _(29-nov · /despiece/<moto>/)_
28. **Nada de listas eternas ni fichas abiertas una tras otra.** Dibujo y lista lado a lado; lista compacta (número y
    nombre) que resalta la pieza; la ficha en un panel o plegable, una a la vez. _(29-nov · despiece de un conjunto)_
31. **Texto de consulta en bloques, no en títulos con párrafos sueltos.** Bloques con ícono, lo accionable destacado y
    en pasos; la gravedad con chip de color; fuentes y aclaraciones en una línea gris plegable, sin rutas de código.
    Antes: «Cómo lo notas / Causa usual / Qué hacer» planos, «Peligro» en gris y «garaje/diagnostico.py» a la vista →
    Después: tarjetas, pasos, chips y plegable. _(29-nov · falla pública)_
32. **Botones con jerarquía y sin doble borde.** Una principal por vista, secundarias sobrias, «volver» como enlace
    con flecha; en una tarjeta de taller solo WhatsApp es botón. Lo que continúa un flujo se abre en la misma ventana.
    Antes: píldoras iguales con aro naranja y dorado; «Describe la falla» saltaba a /diagnostico/ → Después: lo dicho.
    _(29-nov · ventana de diagnóstico)_
33. **Fichas de lectura: un solo margen, navegación en botones claros y nada fijo que tape.** Viñetas reales, etiquetas
    sobre su texto (no delante), insignias de certeza discretas pegadas a la última palabra; en celular el panel es un
    bloque aparte con título. Antes: «‹ anterior» diminuto y gris, sangrías distintas, lista corriendo bajo el dibujo
    fijo → Después: lo dicho. _(29-nov · ficha de la lámina)_
34. **Controles a la vista y navegación ligera.** Botones de ícono claros en una sola barra (no menús que los escondan);
    «Anterior · Lista · Siguiente» como texto sin borde; términos en acento suave que abren una tarjeta sin cambiar la
    vista; la acción principal de una ficha, botón al final. Antes: menú «Vista», píldoras con borde, punteado grueso,
    nombres cortados → Después: lo dicho. Reemplaza los «botones claros» de la regla 33. _(29-nov · ficha de la lámina)_
35. **Filtros en una sola cápsula.** Un filtro de pocas opciones es un control segmentado (o pestañas), sin borde
    por opción, en una fila que se desplaza en celular. Antes: píldoras con borde y la activa marrón con borde naranja →
    Después: cápsula `.dp-filtro` con la activa en acento. _(29-nov · portada del despiece)_
36. **El «ver más» va dentro de su lista.** Antes: píldora gris suelta «Guía por kilometraje ›» bajo la tabla →
    Después: fila final en acento «Ver la guía completa por kilometraje ›». _(29-nov · página pública de la moto; esa guía se quitó después por repetir la página)_
37. **El detalle se abre en ventana; la gravedad se ve.** Antes: tarjetas de falla con «Peligro · De este tipo de moto» en gris
    que llevaban a otra página → Después: chapa de color `.fp-grav`, sin repetir lo que dice el título del grupo, y ventana
    (`data-ventana` + `dx-falla.js`) con la página propia para Google. Botones de una caja, juntos. _(29-nov · página pública de la moto)_
38. **Los enlaces secundarios no son texto gris ni tarjetas grandes.** Antes: tarjeta «Mira la pieza» con borde dorado junto a la gravedad, y «Ver perfil ›» en gris flotando → Después: enlace de una línea en acento, tras lo importante. _(29-nov · ventana de diagnóstico)_
- (30-nov, lámina) Cambiar entre una vista y su detalle: interruptor segmentado «General | nombre» en cápsula dentro del dibujo (`.esq-seg`: activo en lava, 44 px, en franja propia sin tapar), no un botón «‹ Volver» suelto con borde.
