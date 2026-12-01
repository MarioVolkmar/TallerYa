# Activar los esquemas interactivos (29-nov-2026)

**Quedó prendido en la base local.** Sin commit.

## URL para revisar (8001)
- Consola: http://127.0.0.1:8001/consola/?seccion=configuracion
- NMAX (18 láminas): http://127.0.0.1:8001/despiece/yamaha-nmax-155/
  - Lámina: http://127.0.0.1:8001/despiece/yamaha-nmax-155/esquema/variador-correa-y-clutch/
  - Dibujo con enlace: http://127.0.0.1:8001/despiece/yamaha-nmax-155/variador-correa-y-clutch/
- Crypton (13 láminas): http://127.0.0.1:8001/despiece/yamaha-crypton-fi-115/
  - Lámina: http://127.0.0.1:8001/despiece/yamaha-crypton-fi-115/esquema/freno-delantero/
- Garaje: abrir una NMAX o Crypton propia → «Piezas y repuestos» → elegir un sistema; el enlace «Esquema interactivo» sale bajo el título del dibujo. Requiere una cuenta con perfil de motociclista (la de superusuario sin celular no tiene garaje).

## Diagnóstico
- La integración y el botón funcionan: en una copia de la base, «…» › «Prender» deja el módulo prendido y aparecen sección y enlaces.
- En la base real no existía la fila `esquemas_activo`: ningún «Prender» llegó a guardarse.
- **Causa probable, no comprobada:** hay **dos servidores escuchando a la vez en el 8001** (Windows lo permite). Si uno tiene código viejo, el clic puede caer en él y responder «Ese módulo no existe». No pude identificar los procesos (permiso denegado). Si vuelve a pasar: cerrar todos los servidores del 8001 y abrir uno solo.
- La descripción vieja («Apagado: … no se enlazan en ningún lado») se prestaba a leerse como que no había enlaces. Reescrita.

## Cambios
- `consola/ajustes.py`: descripción del módulo.
- `garaje/esquemas.py`: no publicar `*.remap.json`. `nmax-fig21.remap` salía como «Rueda delantera» de la Crypton y tapaba `crypton-rueda-delantera`.
- `garaje/tests_esquemas.py`: caso del `.remap`.
- `garaje/static/garaje/esquemas/`: republicado (42 láminas; sin seguimiento en git, debe ir al repo para desplegar).

## Verificación
- Prendido: las 13 + 18 láminas responden 200 y están enlazadas (copia de la base); en el 8001, moto y lámina 200 con enlaces. Visor del garaje con enlace correcto (copia, 375 px).
- Apagado (copia): láminas 404; sin sección ni enlaces en moto, sistema ni garaje.
- `garaje.tests_esquemas` + `tests_despiece_publico`: 17 OK (ambos estados).
- Suite rápida: 1214 pruebas OK; el proceso salió con código 1 por un `FileNotFoundError` al borrar la base de pruebas `default_1.sqlite3` al final (posible choque con otra corrida simultánea, sin comprobar).
- revisar-ux: moto, lámina, sistema (1280) y moto y lámina (375), sin scroll horizontal ni hallazgos propios. Garaje: nada del enlace nuevo; lo demás es previo. La lámina a 1280 se miró; el enlace del garaje no se pudo ver a 1280 (su `href` sí es correcto).

## Pendientes (no tocados)
- `motor/datos/crypton-valvulas.json` trae `"intervalos": "yamaha_nmax_155"`: no sale en la Crypton hasta corregirlo (sesión de láminas).
- 375 px: Chispa flota sobre la pestaña «Cuándo» de la lámina según la posición del desplazamiento.
