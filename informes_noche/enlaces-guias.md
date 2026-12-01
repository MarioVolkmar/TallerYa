# Enlaces a las guías y uso de la moto (29-nov, sin commit)

## Ronda 3 (29-nov): migración aplicada en local, sin commit
- `migrate domiciliarios` corrido en la base local (solo `0004`). Copia previa en el scratchpad de la sesión.
- Comparación contra la copia (43 motos, 2 perfiles de Ruta): cambian solo 2 filas, las previstas. La moto 3 (la que
  seguía Ruta, sin uso indicado) quedó en «trabajo»; el perfil 2 (sin moto) quedó con su moto de trabajo 38.
  Las otras 42 motos conservan su uso.
- Pruebas: `domiciliarios` 69 OK; completa `manage.py test -v 1` (en paralelo) 1276 OK en 269 s, sin fallas.
- Producción: ver `pendientes-proximo-despliegue.md` en la memoria.

## Ronda 2: ajustes del usuario (esto reemplaza lo que contradiga la ronda 1)
![Uso de la moto al pie del tablero, 375 px](enlaces-guias-uso-375.jpg)

**Guías.** Fuera de la ficha de la moto, de Mi garaje y de sus menús. Ahora: menú «Talleres» («Guías de mantenimiento»),
botón en el directorio de talleres (así se llega en celular) y la tarjeta de la portada. Se quitó el enlace suelto
«Mantenimiento» del menú sin sesión, que quedaba repetido. En la ficha sigue solo la guía de esa moto.

**«¿Cómo la usas?».** Opciones:
- **A (aplicada):** línea «Uso: Ciudad, a diario · Cambiar» al pie del tablero de kilometraje, que despliega el selector.
  Queda junto al km/día que ese dato afecta, usa el mismo papel y funciona sin JavaScript.
- B: volver pulsable la píldora «km/día» del encabezado y abrir una ventana. Ocupa menos, pero no se nota que se puede
  tocar y no muestra el uso actual.

**Un solo dato.** «La uso para trabajar» = `Moto.perfil_uso == "trabajo"`. `PerfilDomiciliario.moto` queda solo para
saber cuál moto de trabajo sigue TallerYa Ruta y se sincroniza solo (`domiciliarios/senales.py`): no se quitó el campo
porque Ruta (jornadas, comprobante, verificación) sigue una sola moto y puede haber varias de trabajo.
- Ficha, formulario de la moto, interruptor de Mi garaje, registro de Ruta y admin quedan de acuerdo.
- Se quitaron de la ficha los dos interruptores duplicados; apagar el de Mi garaje deja el uso sin indicar.
- Migración `domiciliarios/0004`: la moto que seguía Ruta queda como «Trabajo o domicilios» (si decía otro uso, gana
  Ruta, que ya le aplicaba el plan intensivo); quien tenía Ruta sin moto y una moto de trabajo queda con esa.
  **No se corrió en la base local ni en producción:** `venv/Scripts/python.exe manage.py migrate domiciliarios`.

**Pruebas.** Rápida: 1214 OK con `--parallel 1` (antes del último cambio de color en CSS). En paralelo se cortó dos veces
por `garaje.tests_velocidad` (una consulta de diferencia entre dos mediciones), como en la ronda 1; sin causa confirmada.
5 pruebas nuevas de sincronización y migración.

**revisar-ux** (375 y 1280, ficha NMAX y directorio): sin desbordes; se corrigió el contraste de «Cambiar/Elegir».
No se midió el formulario de la moto ni Mi garaje en esta ronda. Preferencias 17 a 19 anotadas.

---

## Ronda 1

![Portada sin sesión a 1280 px](enlaces-guias.png)

## Hecho
| Dónde | Qué |
|---|---|
| Ficha de la moto, al final de la agenda | «Ver la guía completa de mantenimiento de tu <modelo>» (solo si la guía existe y la línea está activa) y «Guías de mantenimiento de todas las motos» |
| Mi garaje (lista) | «Guías de mantenimiento de todas las motos» |
| Menú «Mi garaje» y menú de la cuenta en celular | «Guías de mantenimiento» |
| Menú de escritorio sin sesión | «Mantenimiento» (el título al pasar el cursor es la pregunta completa) |
| Portada (todos) | Tarjeta «¿Qué mantenimiento le toca a tu moto?» en «Resuelve sin salir de TallerYa» |

Archivos: `garaje/guias_publico.py` (`url_guia_de`), `garaje/views.py`, `garaje/templates/garaje/_agenda.html` y `garaje.html`,
`templates/base.html`, `talleres/templates/talleres/inicio.html`, `garaje.css`, `talleres.css`, `garaje/tests_motos_publico.py`.

## Verificado
- Focalizadas (motos públicas, velocidad del garaje, navegación): 33 OK. 3 pruebas nuevas.
- Rápida: 1204 OK en la segunda corrida. La primera se cortó: `test_mi_garaje_no_crece_con_las_motos` dio 14 consultas
  en vez de 13 y el modo paralelo no pudo serializar el error. Esa vista (la lista) no recibió consultas nuevas y la
  prueba pasó sola y en la repetición: parece intermitente.
- La ficha de la moto hace una consulta más (el catálogo de tareas, para saber si hay guía).
- revisar-ux: ficha de la moto y portada con sesión a 1280 y 375, sin desbordes; se corrigieron el borde punteado
  heredado y el icono que se encogía. Lista del garaje solo a 1280 y antes de quitarle el borde punteado.
  Sin sesión, a 1280, 1024, 375 y 320 se midieron cabecera y portada (sin desbordes), no con el script completo.

## Decisiones para revisar
- En el menú va la palabra corta «Mantenimiento»; el nombre completo ocupa demasiado junto a «¿Te varaste?».
- En celular sin sesión no hay menú: solo la barra inferior de 5 accesos, que no se cambió. Se llega por la tarjeta de
  la portada y el pie de página. Si se quiere en la barra, habría que quitar uno de los cinco.
- Visto de paso, sin tocar: «Ver los N» de la agenda mide 19 px de alto.
