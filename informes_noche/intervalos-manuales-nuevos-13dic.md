# Intervalos con los manuales nuevos (13-dic-2026)

Solo `garaje/intervalos/*.json`. Sin commit, despiece sin tocar, PDF solo leídos. Cada dato quedó con manual, fila y página; consultado 13-dic.

## Por moto
| Moto | Manual | Qué cambió (km) |
|---|---|---|
| Boxer CT 100 | UMA 2026 ES CBS, pp. 31-33 | Reemplaza el indio. Horquilla 30.000→15.000; amortiguadores salen de `sin_dato` (5.000, revisión); bujía, filtro, válvulas, aceite y bandas confirmados. Batería sigue aproximada (no está) |
| Boxer CT 125 | Sport CBS 2026, p. 34 | Horquilla 30.000 (indio)→20.000 |
| Discover 125 | UMA 2026, pp. 30-32 | Ahora con plazo en días (4 meses = 5.000); horquilla 15.000 y amortiguadores 5.000 salen de `sin_dato` |
| Pulsar 180 | 180 Neon FI Colombia, pp. 32-34 | Reemplaza el de exportación: bujía 15.000, filtro 15.000, horquilla 15.000, amortiguadores 5.000. Bandas traseras y batería siguen aproximadas |
| NS 160 | Colombia 2022 (base) + FI ABS 2026 (versión desde 2026) | Base: filtro 15.000, bujía 30.000, válvulas 5.000, horquilla 15.000. 2026: filtro 20.000, bujía 15.000, válvulas 15.000, horquilla 30.000 |
| NS 200 | FI ABS 2022 (base) + 2026 (versión) | Base: filtro 15.000, válvulas 5.000, horquilla 15.000, amortiguadores 5.000. 2026: filtro 20.000, válvulas 15.000, horquilla 30.000. Refrigerante sigue aproximado (no fija cambio) |
| RS 200 | FI 2022, pp. 40-42 | Válvulas 20.000→5.000; horquilla 15.000 y amortiguadores 5.000 salen de `sin_dato` |
| Eco Deluxe 100 | Hero Colombia, pp. 25-26 | Válvulas, batería y bandas confirmadas (3.000 o 90 días) |
| Hunk 150 | Hero Colombia, Xtec, pp. 39-41 (+ Perú p. 32 para bandas) | Deja de usar la Hunk 125R. Base aproximada (es de la Xtec); versión «Xtec» desde 2025 sin marca |
| CB 110 | Honda 2010, copia de tercero, pp. 42-43 | Deja el plan de la CB 125F: aceite 6.000, filtro 15.000, bujía 9.000, válvulas 6.000, frenos y suspensión 6.000, batería 3.000, cadena 1.000. Solo bandas delanteras aproximada |
| Duke 200 / RC 200 | Auteco 2023 / MY22 | Mismos valores; ya no aproximados (salvo cadena) |
| Apache RTR 160 | Auteco 2V, pp. 13 y 31-32 | Aceite 3.000→5.000, bujía y filtro 12.000→10.000, válvulas 6.000→5.000, horquilla 18.000→20.000, líquido 21.000→20.000 (aprobado por Mario); llantas. Las revisiones que quedan (frenos, batería, amortiguador) siguen en 3.000 del manual anterior |
| FZ 3.0 | Incolmotos BGK, pp. 7-2 a 7-5 | Deja el argentino: ya no aproximados; bujía 13.000→12.000 |
| Special 110 | AKT 110 Special X | Cadena 500, aceite SAE 20W-50 API SN, llantas (aprox.). **No trae cuadro** (remite al de garantía): el resto sigue con el plan de la Wave |

**Cadena:** se respetó la regla de 600 km (15-nov) donde ya estaba, con nota del plazo del manual. CB 110 quedó en 1.000 (manual).

## Para decidir
1. **Versiones por año:** el corte 2026 (NS 160/200) y 2025 (Hunk Xtec) es supuesto. La Pulsar 180 base ahora es la Neon FI; una carburada vieja puede diferir.
2. **Manual de garantía de la Special 110**: resuelto en la segunda pasada (abajo).

## No usado
- YBR125 Custom (Libero): otra moto que la de la ficha.
- Hunk 160R 4V Guatemala: ya está el colombiano.
- NS 200 UG/SC/México: se usaron 2022 y 2026.

## Revisión mecánica
Pasada propia con la skill `mecanico` (cifras contra las tablas vistas como imagen, notas viejas de India/125R, regla de cadena). No fue una sesión revisora aparte.

## Segunda pasada: AKT y NMAX (13-dic)
Fuentes: manual de garantías AKT (oficial, general; cupones PDF pp. 16-34) y manual de usuario AKT 110 Special X 2025, que **sí trae cupones propios** (pp. 61-79 impresas; sustituye al «no trae cuadro» de arriba). Revisiones: 500, 3.000, 5.500 km y luego cada 2.500.

| Moto | Qué cambió (km) | Sigue aproximado |
|---|---|---|
| Special 110 | Deja el plan de la Wave: aceite 2.000→2.500; filtro 18.000→2.500 (lavar; se cambia a 20.500); bujía 12.000→10.500; válvulas 6.000→2.500; frenos, amortiguadores y batería 6.000→2.500 (sin plazo de 1 año); barras 13.000; líquido 13.000 | líquido (el plazo de 1 año es de la copia de tercero), llantas |
| NKD 125 | Sin cambios de cifras: aceite, filtro, bujía, válvulas, frenos, suspensión, batería y líquido confirmados | cadena 500 |
| CR4 125 | Sin cambios de cifras: bujía, válvulas, frenos, amortiguadores, batería, líquido confirmados | barras 13.000 (su manual de garantías no marca el cambio) |
| Dynamic Pro 125 | Igual que CR4; aceite de la transmisión 6.000 confirmado (se cambia a 5.500, 10.500 y 18.000) | barras 13.000 |
| TT 125 DS | Bujía y líquido confirmados; barras según su manual; amortiguador trasero nuevo (revisar cada 2.500, salía de `sin_dato`) | cadena 600 (regla TallerYa) |

Se cambió `garaje/tests_fichas_mantenimiento.py` (daba por aproximada la bujía de la NKD). Suite rápida: 1313 en verde.

### NMAX: manual Colombia 2024 (BBE, pp. 76-82 del PDF) — cargado como versión «BBE Colombia, desde 2024» (aprobado por Mario)
| Tarea | Base (Argentina 2022, hasta 2023) | Versión desde 2024 |
|---|---|---|
| Aceite | 6.000 | 4.000 (indicador OIL: 1.000, 3.000 y luego cada 4.000; p. 48) |
| Bujía (cambio) | 10.000 / 1 año | 8.000 |
| Válvulas (revisar) | 6.000 / 6 meses | 8.000 |
| Filtro de aire | 15.000 | 16.000 |
| Correa (cambio) | 18.000 | 25.000 (revisar a 8.000 y luego cada 4.000) |
| Refrigerante | 24.000 / 2 años | cada 3 años |
| Frenos (revisar) | 6.000 / 6 meses | 4.000 / 1 año |
| Amortiguadores (revisar) | 6.000 / 6 meses | 4.000 |
| Transmisión y líquido de frenos | 12.000; 2 años | igual |

Además la versión trae batería (4.000 / 3 meses), que la base no tiene. Son 10 tareas; solo cambió el JSON. Sin año registrado, la moto usa la base. El corte 2024 es el año del manual, no un dato de Yamaha.

### Para confirmar
- La Special 110 usa el manual de la **110 Special X**; una Special 110 anterior puede diferir.

### Revisión mecánica
Pasada propia con `mecanico`: celdas de la rejilla extraídas con script y comprobadas a la vista; no fue una sesión revisora aparte. En el cupón general de 10.500 km la holgura de válvulas sale marcada «Cambiar» (errata probable); se dejó «verificar y ajustar», como en los demás.
