# Regla de la máscara de pintura (la carga armar_textura.py). Recibe los mapas del atlas y devuelve (mascara, sombra).
# mascara: 1 donde el color de Personalizar reemplaza al de la textura. sombra: claroscuro de la textura (1 = tono medio).
# Calca = píxel de un triángulo de pintura con color vivo (saturado), o claro Y delgado (logos y letras blancas).
# Una zona clara ANCHA no es calca: Tripo hornea paneles enteros en blanco o gris del lado iluminado de la foto (Aerox:
# el frente derecho salió blanco y el izquierdo negro); esos paneles son pintura.
# El claroscuro es LOCAL (luminancia / su promedio alrededor): conserva pliegues y líneas de panel y descarta el tono de
# base, así un panel horneado en blanco y otro en negro quedan del mismo color al pintar.
import numpy as np
from PIL import Image, ImageFilter

def f8(a): return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))
def de8(im): return np.asarray(im).astype(np.float32) / 255
def suave(a, r): return de8(f8(a).filter(ImageFilter.GaussianBlur(r)))

def regla(I, grueso=11, radio=8, limite=0.08):
    pint, rgb, lum, ref = I["pint"], I["rgb"], I["lum"], I["ref"]
    mx, mn = rgb.max(2), rgb.min(2)
    croma = (mx - mn) - float(ref.max() - ref.min())          # color vivo por encima del tinte propio de la pintura
    vivo = np.clip((croma - 0.10) / 0.08, 0, 1)
    claro = ((mx > max(0.42, float(ref.max()) + 0.2)) & (pint > 0.5)).astype(np.float32)
    # Parte con mucho blanco entre su pintura = brillo horneado por Tripo (vetas y manchones del lado iluminado), no
    # calcas: se pinta entera y sin claroscuro (su moteado no es relieve). Con poco blanco, lo claro y delgado es logo.
    brillo = np.zeros_like(claro)
    for x, y, l in I["casillas"]:
        c, q = claro[y:y + l, x:x + l], pint[y:y + l, x:x + l] > 0.5
        if q.sum() and c.sum() / q.sum() > limite: brillo[y:y + l, x:x + l] = 1
    lleno = f8(claro).filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.MinFilter(7))
    ancho = np.maximum(de8(lleno.filter(ImageFilter.MinFilter(grueso)).filter(ImageFilter.MaxFilter(grueso + 8))), brillo)
    calca = np.maximum(vivo, claro * (1 - ancho))
    calca = de8(f8(calca).filter(ImageFilter.MaxFilter(3)))   # (1 px más: el borde suavizado del JPEG no se pinta)
    m = suave(I["pint_ancho"] * (1 - calca), 0.8)
    # claroscuro local, solo con píxeles de pintura (sin calcas ni el negro de fuera de las islas)
    w = (pint > 0.5) * (1 - calca)
    lg = np.sqrt(np.clip(lum, 0, 1))                          # (en raíz: el ruido del JPEG en lo oscuro pesa menos)
    medio = suave(lg * w, radio) / np.maximum(suave(w, radio), 1e-3)
    s = (lg + 0.06) / (medio + 0.06)
    s = 1 + 0.6 * (suave(np.clip(s, 0, 2) / 2, 1.0) * 2 - 1)   # (a medias: el moteado de la textura de Tripo no es relieve)
    sombra = np.where(brillo > 0, 1.0, np.clip(s, 0.72, 1.25))
    # (fuera de la isla, el claroscuro del píxel de pintura más cercano: se propaga con un máximo y un promedio)
    dentro = suave(w, 2.0)
    fuera = suave(np.where(w > 0, sombra, 0) / 2, 2.0) * 2 / np.maximum(dentro, 1e-3)
    return m, np.where(w > 0, sombra, np.where(dentro > 0.02, np.clip(fuera, 0.72, 1.25), 1.0))
