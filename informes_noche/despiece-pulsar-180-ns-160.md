# Despiece Pulsar 180 y NS 160 (13-dic-2026)

Importado en la base **local** (sin commit). Fuente de los catálogos: **upmotos.com, una tienda de repuestos, no Auteco** (el texto es de Auteco/Bajaj).

| Línea | Versiones | Láminas · partes | Traducción | Tareas |
|---|---|---|---|---|
| Pulsar 180 | Neon 2021 (disco atrás) y UG 2014 (tambor) | 47 · 874 | 100 % | 14/14 |
| Pulsar NS 160 | FI 2019-2025 | 25 · 351 | 100 % | 14/14 |

## Archivos
- `garaje/despiece_mapas/bajaj_pulsar180_neon_2021.json`, `bajaj_pulsar180_ug_2014.json`, `bajaj_pulsar_ns160_2019.json`
- `garaje/management/commands/importar_despiece.py`: el catálogo NS 160 FI tiene cajas de texto muy altas en el encabezado y se perdían las primeras filas de cada lámina (544 leídas; ahora 775). En los otros 15 catálogos Auteco la lectura no cambió.

## Freno trasero de la Pulsar 180 (resuelto)
- Una sola línea «Pulsar 180» con su ficha como estaba (tambor). La versión Neon del despiece pone disco a las motos modelo 2021 en adelante; las anteriores usan UG (tambor).
- `garaje/intervalos/auteco_bajaj_pulsar_180.json`: agregado `pastillas-tras` (15.000 km, manual Neon FI p. 33).
- Pendiente menor: el catálogo Neon es de carburador y los intervalos salen del manual Neon FI.
- Suite rápida: 1313 pruebas bien.

## No hecho
- NS 160 carburada 2017-2021 (catálogo bajado, sin importar).
- Catálogo boliviano Hunk 160R: es de 2 válvulas, no se importó.
- Sin láminas pedagógicas y sin revisión visual del despiece en el navegador.
- Sin prueba nueva para el arreglo del lector (`garaje/tests.py` tiene cambios de otra sesión).
- Producción: las piezas viven solo en la base local.
