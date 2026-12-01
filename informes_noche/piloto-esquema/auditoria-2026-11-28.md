**AJUSTAR**: la forma y el diseño sirven, pero la revisión integrada está siendo blanda y hay errores de orden de desarme que no deben publicarse.

# Auditoría externa del esquema · 28-nov-2026

12 láminas (`crypton-rueda-trasera` quedó fuera). Sorteadas a fondo: `nkd-freno` y `cb125f-clutch`.

## Notas (auditoría frente a revisión integrada)
| lámina | UX | integr. | mec. | integr. | lo principal |
|---|---|---|---|---|---|
| cb125f-freno | 4,1 | 4,2 | **3,5** | 4,0 | El plano F-10 muestra **2 pasadores y 2 tapones**; el desarme saca uno y dice que las pastillas caen. Quedan notas «(manual)» |
| cb125f-culata | **3,4** | 4,2 | **3,4** | 4,0 | Nunca se quita la tapa de válvulas, pero pide ver las marcas; afloja las tuercas antes de soltar el piñón de levas (práctica de taller, sin manual de servicio). Dibujo apretado; medición NO APRUEBA |
| cb125f-clutch ★ | 3,8 | 4,0 | 3,7 | 4,0 | ver abajo |
| cb125f-horquilla | **4,0** | 4,4 | **3,5** | 4,3 | Paso 4 «suéltalo con la barra cerrada», pero tapón y resorte salieron en 2-3. Pasos 1-2: afloja la tijera y luego pide la barra apretada en ella |
| crypton-freno | **4,1** | 3,6 | 4,2 | 3,9 | Sólida; orden y límites coherentes |
| nkd-transmision | 3,7 | 4,0 | 4,0 | 4,0 | En celular el dibujo queda pequeño, con la parte baja vacía |
| nmax-horquilla | 3,6 | 3,9 | 3,4 | 3,5 | Mismo «barra cerrada» heredado; fichas 10 y 26 dicen «del amortiguador del amortiguador»; 53 referencias pesan mucho |
| boxer-carburador | 4,0 | 4,3 | 3,8 | 4,0 | «Cuándo» trae filtro 15.000 y bujía 30.000 km de otra versión (India), ajenos o dudosos; función del imán 13 supuesta |
| cb125f-suspension-trasera | **3,7** | 4,3 | **3,2** | 4,0 | **Saca la rueda (paso 2) antes de soltar el brazo del freno (paso 3)**. «600 km» sale como Seguro citando una fila de 500 km |
| nkd-freno ★ | **3,9** | 4,4 | **3,6** | 4,2 | ver abajo |
| apache-clutch | 4,2 | 4,4 | 3,9 | 3,8 | «Slipper (antirrebote)» y «resorte antibrinco» se confunden; posiciones aprox. bien marcadas |
| crypton-horquilla | 3,7 | 4,0 | 4,3 | 4,0 | La medición dice que retén 3 y seguro 4 **no se pueden tocar** a 1024/1280 y se cerró así. 65 cm³ y 23 N·m comprobados en el manual |

Promedio: UX 3,85 (integrada 4,14) · mecánica 3,71 (3,98). En negrita, diferencias de más de 0,3.

## Las 2 sorteadas
**nkd-freno** (UX 3,9/4,4 · mec. 3,6/4,2)
- El paso 2 suelta la manguera del cáliper y el 3 dice «si solo cambias pastillas (sin soltar la manguera)»: siguiendo el orden, un cambio de pastillas obliga a purgar. Va cáliper → pastillas → manguera.
- «Cómo funciona» nombra el cable CBS, pero el dibujo no lo muestra; rotula «DOT 3/4» aunque la creadora lo deja sin confirmar.
- Cáliper: pide revisar sellos cada 2 años y el catálogo solo vende el conjunto. A 375 px los rótulos de contexto no se leen.
- Números, nombres y cantidades coinciden con la F-5.

**cb125f-clutch** (UX 3,8/4,0 · mec. 3,7/4,0)
- Dice que el puesto de los dos discos de fricción solo está en el manual de servicio; el plano E-6-1 lo muestra (5-6-4-6-4-6-5: los tipo B en los extremos). Falta decirlo como aproximado.
- Arandela 13: el texto (y el plano) la ponen entre campana y placa/manzana; la creadora anota que el dibujo la saca detrás de la campana. Quedó sin corregir.
- Medición NO APRUEBA (criterio 6: 3,5). Aceite y juego libre 10-20 mm comprobados en el manual (PDF p. 70 y 83-84).

## Tendencia
Las notas integradas se quedan en ~4 desde el 16-nov y no separan una lámina buena de una con orden mal; mis notas sí (3,2 a 4,3).
Tiempos 14-17 min (meta 10); `crypton-horquilla` 33 de reloj, 20 de ellos en mediciones.
Se repiten (170 hallazgos): dato técnico 25, claridad 25, rastro de la hermana 15, seguridad 13, desarme 8+; lo heredado propaga errores.

## Cambios propuestos (sin aplicar)
1. `guia-revision-rapida.md`, punto 2: «Simula el desarme paso a paso: cada paso solo usa lo que sigue puesto y nada sale con algo aún sujeto. Una contradicción = hallazgo grave y mecánica ≤ 3,5».
2. Revisar lo «(heredado)» cuando toca el desarme: mostrar completos los pasos heredados en `autocontrol.py` y corregir ya «barra cerrada» en las horquillas CB y NMAX.
3. Mirar siempre el plano del catálogo (1 imagen): cantidades dibujadas, posiciones y piezas repetidas frente a pasos y dibujo.
4. Compuerta: con «Medible NO APRUEBA» o un pendiente que sea defecto (no se puede tocar, texto contra dibujo), UX/mecánica ≤ 3,5 y no se cierra.
5. Validador: «Seguro» prohibido si el valor difiere de la fuente citada (600 vs 500 km); avisar palabras repetidas.

## Alcance
Mecánica sobre los textos de `motor/revision/*.md`; contra PDF solo parte (planos CB F-10 y E-6-1 y NKD F-5, manual CB, manual de taller Crypton). El manual NKD es escaneado y no se revisó. UX sobre capturas a 1280 y una carga a 375 px en Chrome sin ventana, más «Cómo funciona» de las 2 sorteadas; **no probé toques, desarme animado ni 3D**, ni las láminas dentro del sitio (en :8001 la ruta del esquema da 404 y no cambié el interruptor).
No registré la auditoría en `metricas.py`: borra `auditoria-pendiente.md` y la marcaría sobre la lámina excluida. Cuando cierre esa lámina: `venv/Scripts/python.exe informes_noche/piloto-esquema/motor/metricas.py auditoria crypton-rueda-trasera ajustar`.
