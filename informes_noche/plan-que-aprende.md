# Plan de mantenimiento que aprende de los servicios reales (29-nov-2026)

**Estado:** hecho, sin commit. Está detrás del interruptor **Consola › Configuración › «Plan de mantenimiento que aprende
de los servicios reales»** (`plan_aprende`), **apagado por defecto**. No toca precios ni costos.

## Qué hace
En la ficha de cada tarea del plan (al desplegarla, **debajo** del intervalo del fabricante) y en los recordatorios, cuando hay datos:

> 5 motos como la tuya suelen hacerlo antes, hacia los 13.300 km.
> El plan del fabricante manda: cada 6.000 km. Ellas lo hacen cada ~3.300 km (uso: ciudad a diario). Datos anónimos de servicios verificados por talleres.

Recordatorio: «Cambio de aceite (5 motos como la tuya suelen hacerlo hacia los 13.300 km)».

**Regla del usuario (29-nov): «no podemos caer en recomendaciones falsas o ir por encima de lo que dice el fabricante».**
- El manual siempre manda: colores, estados y avisos del plan salen del manual; la predicción es información secundaria.
- El dato real **solo se muestra si es más corto que el intervalo del manual en km** (solo adelanta). Igual o más largo,
  o sin intervalo en km del manual con qué comparar: no se muestra nada y queda solo el manual.
- Por eso en frenos, llantas, suspensión/dirección y arrastre (cadena o correa) nunca aparece algo que sugiera esperar más.

## 1. Datos
Ya estaban estructurados: cada servicio verificado es un `RegistroServicio(verificado=True)` ligado a un
`Mantenimiento` (tarea del plan, km, fecha); el taller o mecánico lo verifica con el código/PIN del dueño
(`garaje/servicio_taller.aplicar`, `hoja_vida.registrar_verificado`). Faltaba:
- **`RegistroServicio.perfil_uso`**: copia del uso de la moto al guardar el servicio (si el dueño cambia el uso después,
  el histórico no se mueve). Los registros que ya existían toman el uso actual de su moto (migración, `RunPython`).
- **`IntervaloReal`**: caché con solo cifras agregadas (línea, uso, tarea, km redondeados a 100, número de motos).
- Migración `garaje/migrations/0044_plan_que_aprende.py` (depende de `0043_apache_rtr_160_4v`, que está sin commit de
  otra sesión: van juntas). Aplicada en la base local.

## 2. Intervalo real (`garaje/intervalo_real.py`)
- Intervalo = km entre dos servicios **verificados** seguidos de la misma tarea en la misma moto.
- Fuera: < 100 km o > 60.000 km, el mismo día, o > 400 km/día entre los dos (odómetro mal escrito).
- Cada moto aporta un solo valor (mediana de los suyos); luego se quitan las motos fuera de las vallas de Tukey
  (1,5 × rango intercuartílico). Valor = mediana, redondeado a 100 km.
- Grupos: **línea + uso** y, de respaldo, **línea con todos los usos** («5 motos de tu misma línea»).
- **Mínimo 5 motos distintas de 5 dueños distintos** (un dueño con 5 motos no basta). Sin eso: nada, como hoy.
- Ley 1581: no se guarda ni se muestra qué motos, dueños, talleres o fechas; solo la cifra y el número de motos.

## 3. Cálculo periódico (nunca en una visita)
- Comando `manage.py calcular_intervalos_reales` (`--forzar` para calcular con el interruptor apagado).
- Corre solo una vez al día dentro de `avisar_vencimientos` (cron de las 5:30 a. m. y `POST /tareas/avisos/`), y también como
  `POST /tareas/intervalos/` (`garaje/vista_tareas.py`). Apagado no hace nada.
- Lectura: una consulta por línea, guardada en la caché 1 h (con Redis la versión se invalida al recalcular).

## Archivos
Nuevos: `garaje/intervalo_real.py`, `garaje/management/commands/calcular_intervalos_reales.py`,
`garaje/migrations/0044_plan_que_aprende.py`, `garaje/tests_intervalo_real.py`.
Cambiados (solo lo de esta función): `garaje/models.py` (campo + `save` + modelo), `garaje/plan.py` (`calcular_plan`
llama a `anotar`; campo `prediccion`), `garaje/templates/garaje/_tarea.html` (una línea), `garaje/vista_tareas.py`,
`garaje/management/commands/avisar_vencimientos.py`, `notificaciones/servicios.py` (`_con_prediccion`),
`consola/ajustes.py` (una entrada en `PRESENTACION`; el archivo ya tenía cambios de otra sesión),
`talleres/static/talleres/css/secciones/garaje.css` (`.tarea-prediccion`), `.claude/skills/revisar-ux/anexo-guia.md`
(fila de `.parte-ayuda`, con respaldo).

## Pruebas
- `garaje.tests_intervalo_real`: 19 pruebas (incluye: un dato real más largo o igual que el manual nunca se muestra, ni en el plan, ni en la página, ni en el recordatorio; tareas de seguridad nunca sugieren esperar más) con datos sintéticos: 4 motos → nada; 5 → mediana redondeada; valor raro
  (19.000 km) fuera sin cambiar la cifra; raro que deja 4 → nada; sin verificar no cuentan; un dueño con 5 motos no basta;
  saltos imposibles y mismo día fuera; uso guardado al registrar; respaldo por línea; otra línea sin datos; texto con km
  antes que el manual; página de la moto; interruptor apagado (ni muestra ni calcula); comando; recordatorio. **OK**.
- Focalizadas `garaje.tests_intervalo_real consola.tests_ajustes notificaciones`: 52 OK.
- **Suite completa** (`--parallel 1`, porque el corredor paralelo de Python 3.14 se cae al serializar una falla): 1242
  pruebas, **2 fallas ajenas a este cambio**: `tests_colores_fabrica` (la línea nueva «AKT Special 110 2024» sin colores
  de fábrica) y `tests_fallas.test_cada_linea_del_catalogo_tiene_archivo` (líneas del catálogo sin archivo de fallas:
  pulsar 180, CB 110 y otras). Las dos vienen del trabajo de catálogo y fallas de otras sesiones. Ninguna prueba de plan,
  hoja de vida, notificaciones ni consola falla.

## revisar-ux (/garaje/62/ con datos de prueba, 1280 y 375 px)
Cero hallazgos del componente nuevo (sin desborde, contraste AA, dentro de la tarjeta). Primero tenía un estilo propio;
se cambió a la nota `.parte-ayuda` que ya existe en la base (mismo fondo, borde y radio 10 px) y se anotó en la guía.
Se quitó una repetición del texto («se hace cada ~3.200 km. Ellas lo hacen cada ~3.200 km»). Los hallazgos que salen
en la página (borde punteado en «Lo que más les pasa», toques < 44 de los interruptores de pico y placa, «—» en un
`strong`) son anteriores: no se tocaron.

## optimizar-velocidad (/garaje/62/, servidor 8024 sin autorrecarga)
| Medida | Apagado | Prendido | Nota |
|---|---|---|---|
| Consultas (servidor) | 41–42 | 41 | la consulta de la línea va a la caché |
| HTML gzip | 33,9 KB | 34,2 KB | +0,3 KB con 14 tareas con predicción |
| ms servidor (2 corridas) | 715 / 613 | 671 / 298 | ruido de otras sesiones |
| FCP fría 375/4G×4 | 4,02 s | 4,01 s | sin JS ni pedidos nuevos |
| load fría 375/4G×4 | 7,24 s | 7,14 s | |
Sin impacto medible. La máquina estaba cargada por otras sesiones (la carga tibia varió de 2,2 a 3,4 s sin relación con el cambio).

## Pendientes / para decidir
- Al prender el interruptor en producción, correr una vez `manage.py calcular_intervalos_reales`.
- Hoy no hay servicios verificados suficientes en ninguna línea: la función no mostrará nada hasta que haya 5 motos
  con dos servicios verificados de la misma tarea en una línea.
- No se mostró en los recordatorios que los talleres mandan a sus clientes (`talleres/herramientas.py`): solo en los
  del motero. Fácil de sumar si se quiere.
- Sin admin para `IntervaloReal` (se puede consultar con el shell); sumarlo si la consola lo necesita.
