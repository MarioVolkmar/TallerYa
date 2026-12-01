# Faros, stop y direccionales de los 3D de Tripo (30-nov, sin commit)

**Antes:** el faro era una placa gris plana; las direccionales, bultos naranja mate; encendidas, todo se quemaba en
manchas blancas o crema (faro) y salmón (stop).

**Ahora (las 19 motos `modelo_completo`):**
- Faro: carcasa oscura (negro brillante) en el borde y los lados, reflector cromado hundido como un tazón y un lente
  transparente delante. Encendido brilla blanco cálido sin quemarse.
- Stop: mica roja brillante; encendido, rojo (no salmón).
- Direccionales: mica ámbar brillante; el parpadeo es naranja, no crema.

Imágenes: `luces_antes_despues.jpg` (CB, Gixxer, Dio, Duke por filas; izquierda antes, derecha después; en cada una, arriba apagada y abajo
encendida) y `luces_otras15.jpg` (13 de las otras 15 de frente, apagadas; Aerox y XR 190L sin moto de prueba en la base).

## Cómo
- `.claude/herramientas/pulir3d/luces.py entrada.glb salida.glb` (después de `pulir.py`; parte siempre del GLB
  pulido de `privado/respaldo_glb_30nov_pulido/`). Parte el faro de Tripo (`luz_reflector.*`, o `luz.*` si la moto no
  tiene reflector aparte: GN 125, XR 190L) en `negro_brillo.carcasa_*`, `luz_reflector.*` y `vidrio_oscuro.mica_*`, y
  pone extras de acabado y brillo a luz, stop y ámbar.
- Visor (`moto3d/glb.js`): extra nuevo `brillo` (la pieza sigue el encendido del material común por ese factor) y las
  direccionales con tono propio siguen parpadeando. Solo cambia en los GLB que traen el extra: las motos que no son de
  Tripo quedan igual.
- Peso: +0,8 MB entre las 19 (~+43 KB por moto).

## Pendiente
- Eco Deluxe: el faro no se pudo partir (forma rara); solo tomó el acabado.
- En faros con el lente muy arrugado (Dio) el borde de la carcasa queda algo dentado.
- El validador de glTF marca normales en cero; ya venían del GLB pulido (caras degeneradas de Tripo), no de este paso.

# Bordes de la pintura (30-nov, tarde, sin commit)

**Antes:** el borde entre la pintura y sus vecinas (asiento, plástico, chasis) seguía los triángulos de Tripo: zigzag y
manchitas negras sueltas dentro del azul (y al revés).

**Ahora (las 19):** `pulir.py ... --islas 0.0012 --bordes 20` (receta en `LEEME.md`, código en `bordes.py`):
1. `--islas`: las manchitas de menos de 12 cm² rodeadas por una sola pieza pasan a esa pieza (unas 40 por moto).
2. `--bordes`: después del pulido, la frontera se alisa como curva y los triángulos del borde se cortan por ella (cada
   parte a la pieza de su lado; el corte se comparte por arista, sin huecos). Las luces no se tocan.
- Mejora más clara en la Dio (colín y asiento sin dientes) y el colín de la CB; en Gixxer y Duke es más sutil.
  Imagen: `bordes_antes_despues.jpg` (filas CB, Gixxer, Dio, Duke; izquierda antes, derecha después, capturadas seguidas).
- Peso: +0,8 a +3,9 % de triángulos; +1 MB entre las 19 (~+52 KB por moto) sobre la versión con luces.
- Descartado: mover los vértices del borde (los triángulos de Tripo son gruesos: se aplastan y el guardia los frena) y
  cortar antes del pulido (el Taubin tuerce las astillas y sus normales se marcan).
- Trampa al evaluar: dos capturas de la misma moto salen con luz algo distinta; una primera lectura me hizo creer que
  el tanque se arrugaba. Comparar siempre antes y después tomados seguidos.

## Bordes, segunda vuelta (30-nov, noche, sin commit)
Pedido: el borde pintura/negro de Gixxer, Duke y el tanque de la CB seguía con lenguas y entrantes grandes (la forma
de la etiqueta, no los dientes de los triángulos).
- Nuevo `--mayoria 0.05` (`filtro_mayoria` en `bordes.py`), aplicado a las 19: receta `--islas 0.0012 --mayoria 0.05 --bordes 20`.
- Imagen: `bordes2_antes_despues.jpg` (filas CB, Gixxer, Duke, Dio; izquierda la versión anterior, derecha la nueva,
  capturadas seguidas).
- Resultado, con franqueza: mejora en la Dio (asiento y frente) y algo en Gixxer (frente del tanque) y Duke (mancha azul y
  borde negro del tanque); la CB casi igual. **No** quedan líneas limpias del todo: las zonas negras grandes de la
  Gixxer y la Duke son la forma de la etiqueta de Tripo, más anchas que 5 cm; quitarlas sería redibujar el recorte.
  Para eso haría falta comparar contra la foto (no se intentó) o corregir la etiqueta en `/garaje/etiquetar-3d/`.
- Descartado: ventana larga en el corte (astillas negras en Duke y Dio; azul en el asiento de la CB).
