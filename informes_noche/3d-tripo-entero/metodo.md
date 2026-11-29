# 3D «modelo completo» desde un Tripo de UNA malla (piloto: Honda CB 125F, 28-nov-2026)

Para las motos que Tripo entregó sin despiezar (una sola malla, ~1,1 MB, sin textura). Une los dos métodos:
`moto-3d-tripo` separa las piezas y `moto-3d-blender` arma el modelo completo desde etiquetas.
Tiempo del piloto: ~1 h 30 (la mayoría en mirar el modelo y escribir la ficha); una vuelta completa ~1 min.

## Pasos
1. **Copiar** el GLB a `FOTOS_MODELADO_TRIPO/<moto>/` y trabajar sobre la copia.
   Fotos: `referencia/` con `lateral_der.png` (de `1_lateral.jpg` si la moto mira a la derecha), `tres_cuartos.png`,
   `farola.jpg`, y frente/atrás si se encuentran (Galgo casi nunca tiene frente ni atrás).
2. **Extraer y preparar** (scratchpad `T`):
   `venv/Scripts/python.exe -I .claude/skills/moto-3d-tripo/scripts/extraer.py <copia.glb> T`
   `... preparar.py T <entre ejes m> 90` (giro 90 si el manubrio está en +z de Tripo; 270 si en −z), copiar `w_*.bin` a `s_*.bin`, `medir.py S T`.
3. **Mirar** el crudo una vez (der/izq/frente/atrás, `rend.vista`) y medir radios de llanta y rin (perfil de |z| por radio)
   y dónde están disco, corona y tambor (histograma de z por radio).
4. **Ficha de corte** `moto-3d-tripo/scripts/fichas/<moto>.py` copiando `cb125f.py`: reglas por zona (luces primero,
   ruedas, tren delantero, manubrio, carrocería, mecánica, `m.resto("chasis.chasis")`), `SOBRANTES = False` (en este
   modo no se quita nada) y `ETIQUETAS = {regla: (texto, pieza, acabado)}`. Comprobar que cada texto se deduce a esa
   pieza y acabado con `garaje/deduccion_3d.deducir` (si no, cambiar el texto o usar `forzar` en el armado).
   Corte: `ciclo.py S T fichas/<moto>.py T/x.glb --hasta cortar --ver "der;600;None+izq;600;None+frente;700;None+atras;700;None"`.
5. **Despiezar** (nuevo): `despiezar.py S T fichas/<moto>.py privado/tripo/<moto>/modelo-3d-despiece-<moto>.glb garaje/etiquetas_3d/modelo-3d-despiece-<moto>.json`
   = GLB igual al de Tripo despiezado (nodos `tripo_part_N`, ejes de Tripo, float32) + pre-etiquetas. Ya aparece en
   `/garaje/etiquetar-3d/` (solo staff) para que el usuario corrija.
6. **Armar** con `moto-3d-blender`: `fichas/<moto>.json` (copiar `cb125f.json`: ruedas, luces y placa por número de
   parte, `forzar` para colores que las fotos piden) y
   `python -I .claude/skills/moto-3d-blender/scripts/correr.py .claude/skills/moto-3d-blender/fichas/<moto>.json informes_noche/<carpeta>`.
7. **Conectar**: `MODELOS_TRIPO` en `garaje/static/garaje/js/moto3d/glb.js` con `?v=`; capturas con `capturar.py`
   (moto de `usuario@prueba.com` con esa línea) y pruebas `manage.py test garaje --exclude-tag=lenta`.

Una vuelta entera (corte → despiece → armado) se puede encadenar en un script (el del piloto: `vuelta_cb125f.sh` en esta carpeta; cambiar la ruta `T` del scratchpad).

## Lo que falló en el piloto y cómo se arregló
- **Nombre repetido** (`metal.disco_del`): la mordaza se deducía como disco. → `forzar` con pieza propia (`caliper/@dorado`).
- **Pieza flotando**: Tripo dejó una direccional delantera suelta a 3,8 cm. → `m.desplazar` en la ficha de corte (arreglo permitido).
- **Llanta no redonda** (10-12 mm): la regla de la llanta llegaba a R + 3 cm y se llevaba restos del guardabarros y de
  piezas vecinas. → tope R + 1 cm, y más bajo en el sector donde había restos (medir el radio máximo por sector de 15°).
- **Mordaza que se comía la botella de la horquilla** (salía dorada): excluir la horquilla por distancia a su eje (`df`).
- Colores que las etiquetas no dan (motor y escape negros, resortes rojos): `forzar` con `@oscuro`, `@rojo`, `@dorado`.

## Para la tanda
- Lo que más cuesta es la ficha de corte (polígonos por moto). Reutilizar la de la moto más parecida: naked → `cb125f.py`,
  scooter → `aerox155.py`/`nmax155_cortar.py`, enduro → `xtz150.py`.
- Las pre-etiquetas dejan una pieza por parte (sin zonas): si el usuario quiere dos acabados en una parte, los pinta en la página.
- GN125: obviar la protuberancia del tanque y de ciertas tapas (Tripo las sacó de las calcas de Suzuki).
