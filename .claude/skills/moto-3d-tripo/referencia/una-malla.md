# Tripo de UNA malla → «modelo completo» (método combinado, 15 motos el 28-nov-2026)

Para los GLB de Tripo sin despiezar (una malla, ~1 MB, sin textura). `moto-3d-tripo` separa las piezas y deja pre-etiquetas;
`moto-3d-blender` arma el modelo completo. Piloto: CB 125F (~1 h 30); con la ficha de la moto parecida, ~30-40 min por moto.
Herramientas: `scripts/una_malla/` (todas con `venv/Scripts/python.exe -I`, `S` = `scripts/`, `T` = carpeta en el scratchpad).

## Pasos
1. **Copiar** el GLB a `FOTOS_MODELADO_TRIPO/<carpeta>/` y trabajar sobre la copia. Fotos en `referencia/`: `lateral_der.png`
   (espejar si la foto mira a la izquierda), `tres_cuartos.png`, `farola.jpg`; frente y atrás si se encuentran.
2. **Extraer y preparar**: `extraer.py <copia.glb> T` · `preparar.py T <entre ejes m> <giro>` · copiar `w_*.bin` a `s_*.bin` · `medir.py S T`.
   **Giro**: 90 si el manubrio está en +z de Tripo, 270 si en −z; si Tripo la dejó girada en planta, el giro sale de las huellas
   (las dos llantas en z≈0; FZ 73,2, GN 79, Crypton 56,63, Apache 52,6). Inclinada (DR 150, 8,6°): `una_malla/nivelar.py T grados`
   (rotación rígida de todo). Placas bajo las ruedas (Duke): corregir la distancia entre ejes que se pasa a `preparar.py`.
   Después de preparar: `una_malla/normal_llanta.py` (¿llanta ladeada?) y el centro en z por altura.
3. **Medir ruedas**: `una_malla/perfil.py` / `perfil3.py` (radio de llanta y rin, |z| por radio), `sectores.py` (radio máximo por
   sector de 15°: dónde hay restos de guardabarros), `circulo.py` (centro con la vuelta entera sin los sectores contaminados).
4. **Ficha de corte** `fichas/<moto>.py` copiando la más parecida (naked → `cb125f.py`/`hunk150.py`, scooter → `dio110.py`,
   underbone → `wave110s.py`/`crypton115.py`, enduro → `xr150l.py`/`dr150.py`, sport → `ktmrc200.py`). Orden: luces, ruedas, tren
   delantero, manubrio, carrocería, mecánica, `m.resto("chasis.chasis")`; `SOBRANTES = False`; `ETIQUETAS = {regla: (texto, pieza, acabado)}`.
   Comprobar textos con `una_malla/chequear_et.py`. Mirar el corte: `ciclo.py ... --hasta cortar --ver "der;600;None+izq;600;None+frente;700;None+atras;700;None"`.
5. **Ficha de armado** la primera vez: `una_malla/armar_json.py moto carpeta_fotos ejes desp.log '{"regla": "pieza/@material"}'`
   (lee los números de parte del log de `despiezar.py`). Agregar `rines_rayos` si los rines son de rayos o de brazos.
6. **Vuelta entera**: `bash scripts/una_malla/vuelta.sh <moto> <T> informes_noche/<carpeta>` = corte → `despiezar.py` (GLB
   despiezado en `privado/tripo/<moto>/` + pre-etiquetas en `garaje/etiquetas_3d/`) → renumera la ficha de armado → `correr.py`.
   Con `solo-armado` al final no toca las etiquetas.
7. **Conectar**: `MODELOS_TRIPO` en `garaje/static/garaje/js/moto3d/glb.js` (regex sin chocar con otra línea) y `?v=` nuevo;
   moto de prueba de `usuario@prueba.com` y revisión con la skill `revisar-3d`.

## Trampas
- **`despiezar.py` sobreescribe las etiquetas** que el usuario haya corregido. Antes de re-despiezar, mirar si el JSON de etiquetas
  cambió después del GLB despiezado (fechas); si cambió, solo `solo-armado`.
- **Los números de parte cambian** al agregar o mover una regla: `vuelta.sh` renumera la ficha de armado por «regla» (`renumerar_ficha.py`).
- **Orden de reglas = prioridad**: una regla detrás de otra que cubre la misma zona queda vacía (Raider: la agarradera detrás del
  colín salía del color de la moto). Si una pieza de la ficha no aparece en el log, está tapada.
- **Llanta**: tope de la regla en R + 1 cm (con R + 3 cm se lleva guardabarros y vecinos); más bajo en los sectores con restos.
  Guardabarros pegado (Hunk 150, Apache): regla antes de la llanta con `banda(az, 0.052, 0.12)` y `y > eje + 0.05`.
- **`m.rueda` usa la mitad de abajo** y Tripo la achata abajo: centro alto o radio errado. Centro a mano con `circulo.py`.
- **Rin**: no más ancho que el aro (|z| ≤ 0,04-0,05): con más se lleva cadena o botella de la horquilla y deja de ser de revolución.
- **Mordaza que se come la horquilla**: excluirla por distancia al eje de la horquilla. Nombre repetido (mordaza deducida como
  disco): `forzar` con pieza propia (`caliper/@oscuro`).
- **Lado de corona y disco trasero**: no se adivina (RC: corona en −z); confirmar con una vista de cerca.
- **Pieza flotando** (direccional suelta de Tripo): `m.desplazar` en la ficha de corte (arreglo permitido).
- **Colores que las etiquetas no dan**: `forzar` con `@oscuro`, `@rojo`, `@dorado`, `@negro_brillo`. El `forzar` no aplica a las
  ruedas: el color del rin de fábrica va por línea en `moto3d/rasgos.js` (`rinColor`).
- **Basura de Tripo** (placas bajo las ruedas, Duke): parte propia pre-etiquetada «basura» → acabado `oculta`.
- **Calcas que Tripo esculpió** (GN 125: bulto del tanque y tapas): se dejan tal cual (pedido del usuario).
- **Ruedas torcidas o deformes**: ningún giro de toda la moto las arregla. No se tocan (regla del usuario): se anotan con su
  opción (enderezado rígido si solo están torcidas; regenerar en Tripo si están achatadas, fundidas o con huecos).
