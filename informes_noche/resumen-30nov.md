# Resumen de la noche del 30-nov (coordinadora de las 3 a. m.)

Estado a las 3:15 a. m. (preliminar; se actualiza al cierre). Todo **sin commit**.

## Lo que ya estaba adelantado (1-3 a. m., sesión Ejecutivo)
- **NMAX fig. 9: cerrada** (medición 4,8; revisión 4,5/4,5 sin graves). Siguen figs. 25, 27, 30, 14-16, 19-20.
- **Faros 3D: hechos en las 15 motos** (DR 150 y Duke rehechas, 9 nuevas). Falta mirar de cerca el primer plano y la hoja del visor (`revisar-3d`).
- **Fila de tornillería: terminada** en el generador (máx. 5 filas, antes 9), números sueltos y piezas repetidas corregidos; 447 pruebas de `garaje` OK. Queda la culata de la Apache 160 con 5 filas.
- Crypton fig. 15, Victory One carburador y NS 200 clutch se cortaron a la 1:52 por el **límite de uso**.

## Cerradas entre las 3:10 y las 3:35
- **Crypton fig. 15** (eje de cambio): 4,8; revisión 4,6/4,5 sin graves. La fig. 14 (ref. 7, «palanca de tope» mal nombrada) pide ronda propia: no es solo el nombre.
- **NS 200 clutch:** 4,8; revisión 4,6/4,6 sin graves.
- **Hunk 150 freno:** 4,93; 4.ª revisión 4,6/4,5 sin graves.
- **CB 125F rueda trasera:** 4,8; revisión 4,7/4,7 sin graves (cadena a 500 km, como el manual).
- Avisos: `\1` de `comun_armar` puede quedar como carácter invisible U+0001 (conviene un control en `--rapido`); auditoría externa de las láminas sigue pendiente (56).

## En marcha desde las 3:35
- Victory One carburador: 3.ª revisora y cierre (medición 4,75).
- XTZ 150: medición pendiente, bomba, arrastre, clutch, inyección (agente opus).
- Apache 160 freno delantero (43 números) y arreglo «600 → 500 km» en la suspensión de la CB 125F (agente opus).
- 3D: `revisar-3d` a las 16 motos de Tripo → `3d-tripo-entero/revision-30nov.md` (agente opus).

## 3D: revisión de las 16 motos de Tripo (hecha; `3d-tripo-entero/revision-30nov.md`)
- Sin fallas corregibles: todas con luces, sin piezas flotando ni placas fuera de sitio. Solo las fallas de ruedas de siempre.
- Único cambio: a la **GN 125** se le quitó el `recorte` (faro redondo; la tira salía como casquete) y se rearmó (`?v=3`).
- **Para el usuario, regenerar en Tripo:** Crypton 115, FZ 2.0 y GN 125 (llantas rotas o fundidas; prioridad alta) y DR 150 (sin silenciador; media).
- **Para la página de etiquetas (decide el usuario):** chasis naranja de la Duke, stop de la Hunk 125R, direccional de la Crypton, islitas bajo el faro y agarradera de la Raider, calcas de Best, DR y RC 200.
- La moto de prueba Apache (pk 83, base local) quedó en azul vivo.
- Lanzado después: NMAX figs. 25, 27 y 30 (agente opus).

## Apache 160 freno delantero (fig. 39, 43 números): cerrada
- Medición 4,67 sin bloqueantes (no se repitió tras las últimas correcciones, solo de texto); revisión 4,5/4,5 sin graves. Torques sin dato (no hay manual de servicio); refs. 2-6 y 37 con función aproximada (plano chico).
- La cadena «600 km» de la suspensión de la CB 125F ya estaba corregida a 500.
- Avisos para el motor: `aplicar_hallazgos` no aplica rutas tipo `pasos[11]`; «Desarmar» queda fuera de pantalla al entrar a un grupo en escritorio; auditoría externa pendiente (60 láminas).
- Lanzado después: Apache rueda trasera y carburadores de Apache y CB 125F (agente opus).

## NMAX figs. 25 y 30: cerradas
- Fig. 25 (manubrio y cable del acelerador): 4,8; revisión 4,5/4,5 sin graves (4 rondas, por orden y acceso del desarme).
- Fig. 30 (generador de arranque): 4,8; revisión 4,6/4,6 sin graves.
- Torques sin dato en ambas (falta manual de servicio). Fig. 27 (58 números) lanzada aparte; luego 14-16 y 19-20.
- Fallo del motor para Auxiliares: `medir_lamina.py` se cae con `KeyError: 'toques'` (línea 647) si la CPU está saturada y las marcas de grupo tardan más de 20 s.
- Victory One carburador: 3.ª revisión 4,0/4,3; su sesión llegó al tope y se relevó a un agente (4.ª revisión + Sport 100 freno de tambor).

## Apache 160 rueda trasera (fig. 28): cerrada
- Medición 4,8 (antes de correcciones solo de texto); revisión 4,5/4,5 sin graves. Pendientes: torques, ubicación del 2.º retén (ref. 12), refs. 25 y 28 aproximadas, contenido del kit 30, espesor mínimo del disco.
- Tardó 35 min contra la meta de 10 (plano, manual sin índice, dos revisoras).
- Lanzado después: carburador de la Apache (fig. 14); luego el de la CB 125F.

## XTZ 150: tres láminas cerradas
- Freno re-medido: 4,52. **Bomba de freno** (fig. 29): 4,61; 4,6/4,6. **Rueda trasera y arrastre** (fig. 27): 4,61; 4,6/4,5. **Clutch** (fig. 12): 4,61; 4,5/4,5. Todas sin graves; torques y límites a «manual de servicio».
- Falta la inyección (figs. 6 y 7), lanzada aparte con un menor del clutch.
- Dato: `garaje/intervalos/yamaha_xtz_150.json` no tiene la tarea «manguera del freno cada 4 años» (decide el usuario si se agrega).
- Fallas del motor para Auxiliares: `plantillas_ficha.py --hermana` llena piezas nuevas con síntomas de otra pieza; `aplicar_hallazgos --reaplicar` ubica los pasos por índice y se rompe si el script los reordena.

## Apache 160 carburador (fig. 14, de vacío): cerrada
- Medición 4,75; revisión 4,7/4,6 sin graves. Decisiones del agente: ref. 36 = taza; refs. 15, 16, 17, 41 y 51 marcadas «aprox.» (el catálogo no dice su función). El manual de usuario disponible es de la versión de inyección: chiclés, aguja y ralentí a «manual de servicio».
- Lanzado después: carburador de la CB 125F (E-17-1).

## NMAX fig. 27 (caballetes, pisaderas, tapetes; 58 números): cerrada
- Medición 4,72; revisión 4,5/4,5 sin graves (la 1.ª halló un error real del resorte del caballete central, corregido). Pendientes: torques y lugar exacto de tapetes y topes. 40 min contra meta de 10.
- Lanzado después: NMAX fig. 14 (chasis y soporte del motor).

## Victory One carburador y dos de la Sport 100: cerradas
- **Victory One carburador:** 4,75; 5.ª revisión 4,5/4,5 sin graves. Sigue pendiente confirmar en una moto que la ref. 37 es el grifo.
- **Sport 100 rueda delantera y freno de tambor** (fig. 28): 4,8; 4,5/4,6. Primer «Cómo funciona» de tambor del piloto.
- **Sport 100 rueda trasera con corona** (fig. 30): 4,8; 4,5/4,5.
- A mano en `motor/catalogo/tvs-sport100.json` (con nota): filas que el parser saltaba, y se quitaron llantas de otra marca (refs. 30 y 32) y la leva sin SBT.
- Lanzado después: Victory One clutch (fig. 7) y arrastre.

## XTZ 150 admisión (fig. 6, con el cuerpo del acelerador de la fig. 7 como contexto): cerrada
- Medición 4,8; 3.ª revisión 4,5/4,5 sin graves. Menor: marcas 22 y 25 muy juntas en el armado transparente. Presión de gasolina, ralentí y solenoide a «manual de servicio».
- Clutch de la XTZ: menor aplicado y arte limpio. Con esto la XTZ 150 tiene freno, bomba, rueda trasera, clutch y admisión.
- Dato: limpieza del filtro cada 3.000 km y tubo de drenaje no son tareas propias en `garaje/intervalos` (decide el usuario).
- Lanzado después: revisoras de las tres láminas NKD del 16-nov y siguientes de NKD/CR4.

## NMAX fig. 14 (chasis y soporte del motor, trabajo de taller): cerrada
- Medición 4,8; revisión 4,5/4,5 sin graves tras corregir acceso (fig. 27 antes del soporte) y cauchos/buje/perno según el plano. Pendiente: qué une cada perno del soporte y torques (sin manual de servicio).
- Lanzado después: NMAX figs. 15 y 16.

## CB 125F carburador (E-17-1, Keihin de vacío con calentador): cerrada
- Medición 4,75; revisión 4,5/4,5 sin graves. Con fuente Honda: chiclés #108/#38, ralentí 1.400 ± 100 rpm, uso del estrangulador. A «manual de servicio»: nivel del flotador, tornillo de mezcla, aprietes. Pendiente: función del collar 21.
- Lanzado después: Hunk 150 rueda trasera (F11) y clutch (E6).

## (anterior) En marcha desde las 3:10
- Crypton fig. 15 (aplicar la 3.ª revisión y cerrar; corregir nombre de la ref. 7 en la fig. 14).
- Victory One carburador (aplicar revisora y cerrar).
- NS 200 clutch (medición final + 3.ª revisora).
- Hunk 150 freno (3.ª revisión) y CB 125F rueda trasera (agente opus).
- Búsqueda en línea de catálogos de NS 160, Pulsar 180 y Hunk 160R (solo informar URL; no se descarga nada).

## En cola
- XTZ 150: bomba, arrastre, clutch, inyección.
- CB 125F: 7 láminas restantes; luego motos sin láminas en tandas de 3.
- 3D: `revisar-3d` a las 15 motos (solo placa, piezas flotando y ruedas).

## Catálogos que faltaban (búsqueda en línea; nada descargado, enlaces sin abrir ni verificar)
- **NS 160:** todomecanica.com/manuales/21946-bajaj-catalogo-de-piezas-bajaj-pulsar-ns160-2020.html · scribd.com/document/584257452 (BS VI 2020).
- **Pulsar 180:** es.scribd.com/document/427112754 (manual de partes 180 GT) · scribd.com/document/717085877 (180 UG5).
- **Hunk 160R:** accesoparts.com.bo/Catalogos/Catalogo_de_Partes_de_Hunk_160_Apr_2020.pdf (distribuidor boliviano, FI BS VI) · scribd.com/document/572319562.
- Auteco tiene un PDF de códigos OEM 2022 (media.autecomobility.com/…/INDIAN-SPARE-Catalogo-de-Repuestos-OEM-2022_Marzo-F.pdf): lista de referencias, no despiece con planos.
- **Decisión del usuario:** cuáles bajar a `manual_despiece/<moto>/` (la coordinadora no descarga sin permiso) y si sirve la versión BS VI de India para las de Colombia.

## Nota
- Esta sesión no tiene `start_session`: las tres láminas cortadas se retomaron con un mensaje a su misma sesión y lo nuevo va en agentes (opus, medium) de esta sesión.
