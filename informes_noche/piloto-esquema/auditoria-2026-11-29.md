**AJUSTAR**: siete láminas son corregibles, pero `crypton-rueda-delantera` tiene los lados invertidos (se cerró con 4,6 y la duda anotada) y no debe publicarse así.

# Auditoría externa del esquema · 29-nov-2026

8 láminas (fig. 19 fuera, la cierra otra sesión). En negrita, diferencias de más de 0,3 con la revisión integrada.

| lámina | UX | integr. | mec. | integr. | lo principal |
|---|---|---|---|---|---|
| crypton-rueda-delantera | **3,5** | 4,6 | **2,5** | 4,6 | **Grave:** lados al revés (ver 1) |
| cb125f-culata | **3,6** | 4,2 | **3,5** | 4,0 | **Grave de orden** que sigue desde el 28-nov (ver 2) |
| crypton-embrague | **3,5** | 4,5 | 4,3 | 4,3 | Píldoras que apuntan a piezas que no se ven |
| crypton-culata | **3,6** | 4,3 | 4,1 | 4,4 | El dibujo no se reconoce como culata y cilindro |
| crypton-admision | **4,1** | 4,5 | 4,3 | 4,3 | Sin hallazgos graves |
| crypton-bomba-freno | 4,1 | 4,3 | 4,3 | 4,2 | Sin hallazgos graves |
| crypton-horquilla | 4,0 | 4,0 | **4,5** | 4,0 | Orden y cifras coinciden con el manual |
| crypton-rueda-trasera | 4,0 | 4,0 | 4,1 | 4,0 | Falta reapretar contratuercas (ver 5) |

Promedio: UX 3,80 (integrada 4,30) · mecánica 3,95 (4,23).

## Hallazgos
1. **Rueda delantera, grave.** En la foto del fabricante (`yamaha-crypton-fi-115/fotos/CryptonFinn26-10.jpg`) disco y cáliper van a la **derecha**; en el plano fig. 24 y el manual (PDF p. 86) la cabeza del eje, el collar 7, el retén 3 y el disco van del mismo lado, y la caja 11, la arandela 10 y la tuerca 9 del opuesto. Entonces: eje, collar y retén a la derecha; **caja del velocímetro y tuerca a la izquierda**. Cambiar `fichas.3/7/8/9/11.que`, `textos.laminaAria` («vista desde la derecha»), `textoArmado`, `fuentes.aproximado.0` y borrar el pendiente. Además, el manual lista quitar el disco antes del collar, retén y rodamientos; el paso 3 no lo dice.
2. **CB culata, paso 3 antes del 4:** afloja las 4 tuercas del portalevas y después suelta el tensor y el piñón de levas. Debe soltarse primero la distribución (como hace la Crypton culata, paso 3). Es práctica de taller: no hay manual de servicio Honda en la carpeta. Sí se corrigió quitar la tapa antes de ver las marcas.
3. **Embrague:** «Zapatas», «Unidireccional» y «Varillas» flotan sin pieza visible a 1280 (el validador y la creadora lo anotan para Discos, Unidireccional y Zapatas). La medición quedó sin las notas a ojo (`--ojo`). Por la compuerta, UX ≤ 3,5. Orden, 6 N·m y secuencia de armado coinciden con el manual (PDF p. 27-35).
4. **Las dos culatas (dibujo):** bloques con aletas casi iguales; cuesta distinguir culata, portalevas o tapa y cilindro. Desarmada a 375 px (Crypton), pasadores, tuercas y empaques quedan diminutos.
5. **Rueda trasera:** «Cómo funciona» 5 afloja las contratuercas y nunca las vuelve a apretar. El paso 5 no da torque de las tuercas de la corona: el manual (PDF p. 94) trae 16 y 30 N·m; asignarlos mirando esa figura. A 1280 el rótulo «(fig. 19)» queda tapado por la cadena.
6. Menores: Crypton culata, la cadena «Holgura sin revisar» pone la tapa como causa y salta al cilindro. Bomba: el manual (PDF p. 114) pide quitar también carenado, faro e instrumentos, no solo las cubiertas del manubrio.

## Tendencia
Las notas integradas suben (4,0 → 4,3-4,6) y las mías no: la mejora real está en horquilla, admisión y bomba (4,0-4,5), no en las notas altas.
Tiempos 11-18 min (horquilla 29), cerca de la meta de 10-15.
Se repiten: pendiente que es defecto y se cierra igual (rueda delantera, píldoras del embrague) y culatas poco legibles.

## Cambios propuestos (sin aplicar)
1. Compuerta automática: `metricas.py` no cierra una lámina con un pendiente que diga «lado», «no se ve», «no se puede tocar» o «confirmar … dibujo».
2. `guia-revision-rapida.md`, punto 8: lado izquierdo/derecho se comprueba con una foto de la moto además del plano; la flecha FWD sola no se deja como duda.
3. Validador: el aviso «píldora que apunta a piezas que no se ven» pasa a error.
4. Prompt de la revisora UX: «¿alguien reconoce la pieza sin leer los rótulos?»; si no, claridad ≤ 3.
5. Corregir ya los hallazgos 1, 2 y 5.

## Alcance
Contra PDF: manual de taller Crypton (embrague, bomba, horquilla, ruedas, inyector, válvulas), cuadro del propietario p. 41-44 (filtro, drenaje, manguera) y planos fig. 1 y 24. No verifiqué los km de horquilla, holgura, bujía, aceite y rodamientos, ni la CB contra PDF. Capturas a 1280 de las 8; a 375 solo rueda delantera y Crypton culata (el panel del navegador quedó oculto y las demás capturas fallaron). Sin probar fichas, toques ni 3D. No sorteé 2: revisé las 8. No ejecuté `metricas.py auditoria` ni borré `auditoria-pendiente.md` (quedan láminas fuera de esta auditoría).
