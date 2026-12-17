# Auditoría mecánica de fichas e intervalos (13-dic-2026)

36 fichas y los intervalos y fallas de las motos sin ficha, cotejados contra los PDF. Sin commit.
**No fue cifra por cifra en todo:** pares y límites se cotejaron casi completos; eléctricos, códigos de falla y árboles de falla de las fichas, por muestra o sin revisar. Páginas detalladas por moto en las notas de cada grupo (carpeta compartida de la sesión, `auditoria/`).

## Pruebas
Rápidas (`--exclude-tag=lenta`): 1347, todas pasan. No corrí las lentas ni revisé las páginas en el navegador (cambiaron textos de datos, no plantillas).

## Por moto
| Moto | Comprobado | Corregido (manual, p.) | Sin verificar |
|---|---|---|---|
| AKT NKD 125 | 39 pares, límites, usuario | cadena cada 500 km ya confirmada (usuario p. 48) | cupones |
| AKT TT 125 DS | 44 pares | líquido de frenos anual (usuario p. 6 PDF) | manual es TTR 2013 |
| AKT Dynamic Pro / CR4 / Special 110 | intervalos y usuario | CR4: es carburada (p. 30) | CR4 sin manual de servicio |
| Pulsar NS 160 | 34 pares, 16 límites | llantas FI, campana solo carburada, plazos de válvulas, filtro, bujía | eléctricos por muestra |
| Pulsar NS 200 | 44 pares | refrigerante 30.000 km/2 años, mangueras 35.000/3 años | bujía VR5NE (propietario) vs YR5NE (catálogo y servicio) |
| Pulsar RS 200 | 46 pares | válvulas cada 5.000, filtro, separación bujía 0,7-0,8 | eléctricos |
| Pulsar 180 | 36 de 37 pares | aceite Neon FI 1,0 L, bujía 0,7-0,8 | par de pastillas 18 N·m |
| Boxer CT 100 / CT 125 | pares (CT100), propietario 2026 | 1.ª revisión de válvulas 450-700 km; CT125 aceite 20W-50 | CT125 sin ficha |
| Discover 125 | pares y límites (servicio 2007) | aceite SN/MA2, cadena 15-25 mm, 28 psi, varios plazos (propietario 2026 p. 20-32) | **motor 2026 es otro** (ver decisiones) |
| Victory One | pares, límites | resorte de clutch contradictorio quitado (p. 51); líquido 2 años (p. 34) | caja y eléctricos por muestra |
| Eco Deluxe | 31 pares | aceite 0,85 L en cambio, no 1,05 (p. 18); cada 6 meses | eléctricos |
| Hunk 150 | 46 pares | presiones 29/29 (33); llantas Xtec (p. 12, 66) | Xtec sin manual de taller |
| Hunk 160R 4V | pares de chasis (2V) | filtro de aire 12.000 km, no 24.000 (p. 57) | ABS y límites |
| Hunk 125R | propietario Perú | todo marcado aproximado | copia «CO» sin confirmar |
| Dio 110 | 39 pares, programa | API SJ (p. 53, 89); sin pastillas (lleva tambor, p. 67) | árboles de falla |
| CB 125F / CB 110 | tablas completas | JASO MA2 (p. 54); viscosidad en CB 110 (p. 46) | fallas tomadas de CBF125M 2009 |
| Wave 110S / XR 150L / XR 190L | todos los pares y límites | Wave y XR150L aproximados (propietario argentino); DOT 3/4 en Wave | códigos PGM-FI |
| Best 125 / DR 150 / Gixxer 150 / GN 125 | pares, límites | Gixxer carburador aproximado (manual India); cita falsa de líquido en GN 125 | Gixxer FI ABS sin manual |
| Apache 160 2V | 40 pares | revisiones 5.000 km, líquido 20.000 (p. 32) | fuente de 3.000 km no está en disco |
| Apache 160 4V | 55 pares | **aceite de barras 242 cc** (p. 57), fusibles, cadena 20-25 mm, plazos (venían de India) | sensores, ABS |
| Raider / Sport 100 / Duke 200 / RC 200 | pares y cronogramas | Raider: clutch 8-13 mm, batería, fusibles | resistencias, códigos |
| NMAX 155 | 59 pares, 30 límites | **aceite de caja 10W-30 SE u 85W GL-3** y tareas de caja (12.000 km) y líquido (2 años) en BBE (p. 10-5, 10-7, 12-1); base argentina aproximada | solenoide VVA, grasa de polea |
| Aerox 155 | 44 pares | cargar batería bajo 12,4 V (p. 10-6) | filtro CVT |
| BWS 125 | 52 pares | fallas: freno trasero tambor o disco; válvulas 3.000 | sin propietario colombiano |
| Crypton FI | pares y límites | nada | eléctricos |
| FZ 2.0 / FZ 25 / MT-03 | pares y límites por muestra | **FZ 25: filtro de aceite en cada cambio, no cada 10.000** (p. 7-7); marcados aproximados | falta propietario colombiano |
| FZ 3.0 | todos los intervalos (Colombia) | bujía 12.000, filtro de aire revisar cada 3.000 | sin ficha |
| XTZ 125 / XTZ 150 / Libero | pares, límites, cuadros | Libero: fallas contradecían el manual; XTZ125 aproximado; bujía XTZ150 CPR8EA-9 confirmada (p. 6-10) | Libero sin manual de Colombia |

## Textos compartidos y láminas
- Láminas NMAX (BBE4): plazos y aceite de caja ahora son los de Colombia (antes, argentinos); inspecciones cada 4.000 km (BBE p. 10-4 a 10-8).
- Fichas de pieza que salían en el sistema equivocado (maniguetas, balineras, retenes, cilindros) y 8 láminas sin prueba final de frenos: corregidas. Diagnóstico y fallas generales: avisos de motor apagado y uso de frenos.
- Plazos de láminas Apache y CB 125F alineados con los intervalos.
- Sin revisar: torques y procedimientos de las láminas NMAX (siguen citando B6Y4), resto de láminas CB 125F, lectura completa de las láminas.
- Cambié dos pruebas en `garaje/tests_fichas_mantenimiento.py` porque esperaban las fuentes anteriores.

## Decisiones tuyas
1. **Discover 125 (resuelto):** se dejan los límites y holguras de motor (27 cifras: motor, clutch, caja y válvulas) con la nota pequeña y gris «Referencia de motor anterior» (clave `referencia` en el JSON). Se ve en /datos-taller/ y la consola a 375 px sin desbordes; ficha de pieza y diagnóstico usan la misma clase, sin revisión visual.
2. **XTZ 150, tuerca del vástago:** el manual de Brasil dice 90 N·m en una página y 110 en otra. Quedó 90 «confirmar».
3. **Bujía NS200:** mirar la bujía real o preguntar a Auteco.
4. NMAX anteriores a 2024, XTZ125, FZ 2.0, FZ 25, MT-03, Wave, XR150L y Hunk 125R muestran «≈ aprox.» en la página (manual de otro país).
5. GN 125 líquido de frenos: se deja 2 años (servicio) aunque el propietario dice 4.
6. Apache 2V: frenos, batería y suspensión siguen avisando a 3.000 km (el propietario dice 5.000).
7. FZ 25 trae ABS en Colombia y la FZ 2.0 cambia tambor/disco por año: el plan no lo separa (requiere código). La ficha FZ 25 puede no traer datos de ABS.
8. Cadena CT125 y Victory: el manual dice 500 km, la regla actual 600.
9. Motos de tambor: ocultar la tarea «líquido de frenos» requiere código.
