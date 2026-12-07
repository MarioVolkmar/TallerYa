"""Zona aproximada de una moto usada: centro del barrio (comuna o corregimiento en Medellín) o del municipio, y un mapa
estático con un círculo. Nunca la dirección del vendedor: el formulario solo pide el barrio.

Los centros salieron de Nominatim (OpenStreetMap) el 6-dic-2026, una vez, con el nombre público de cada zona; un barrio
nuevo sin centro aquí usa el de su municipio con un círculo más grande. El mapa son 3×2 teselas de OpenStreetMap
(gratis con atribución, tile.openstreetmap.org) sin JS ni librerías; el círculo se pinta con CSS encima.
"""
import math

CENTROS = {
    ("Barbosa", "Centro"): (6.437, -75.3314),
    ("Bello", "Cabañas"): (6.3162, -75.5633),
    ("Bello", "Centro"): (6.335, -75.5583),
    ("Bello", "Fontidueño"): (6.3288, -75.5491),
    ("Bello", "La Madera"): (6.3115, -75.5567),
    ("Bello", "Niquía"): (6.3406, -75.5504),
    ("Bello", "Pachelly"): (6.3576, -75.5602),
    ("Bello", "París"): (6.3133, -75.5809),
    ("Bello", "Santa Ana"): (6.3266, -75.5665),
    ("Bello", "Zamora"): (6.3092, -75.5506),
    ("Caldas", "Centro"): (6.0919, -75.6357),
    ("Copacabana", "Centro"): (6.3461, -75.508),
    ("Envigado", "Alcalá"): (6.1702, -75.5935),
    ("Envigado", "Centro"): (6.1701, -75.5874),
    ("Envigado", "El Portal"): (6.1757, -75.5896),
    ("Envigado", "La Magnolia"): (6.1756, -75.5831),
    ("Envigado", "Obrero"): (6.1727, -75.5817),
    ("Envigado", "San Marcos"): (6.1758, -75.5859),
    ("Envigado", "Zúñiga"): (6.1864, -75.5804),
    ("Girardota", "Centro"): (6.3774, -75.446),
    ("Itagüí", "Calatrava"): (6.1807, -75.6063),
    ("Itagüí", "Centro"): (6.1724, -75.6093),
    ("Itagüí", "Ditaires"): (6.1686, -75.6284),
    ("Itagüí", "Santa María"): (6.1786, -75.6082),
    ("Itagüí", "Simón Bolívar"): (6.1785, -75.5989),
    ("Itagüí", "Suramérica"): (6.1609, -75.628),
    ("La Estrella", "Centro"): (6.1577, -75.6434),
    ("La Estrella", "La Tablaza"): (6.1182, -75.6351),
    ("La Estrella", "Pueblo Viejo"): (6.1372, -75.6399),
    ("Medellín", "Altavista"): (6.2274, -75.6355),
    ("Medellín", "Aranjuez"): (6.2777, -75.5626),
    ("Medellín", "Belén"): (6.2259, -75.6005),
    ("Medellín", "Buenos Aires"): (6.2302, -75.5569),
    ("Medellín", "Castilla"): (6.2937, -75.5683),
    ("Medellín", "Centro"): (6.2501, -75.568),
    ("Medellín", "Doce de Octubre"): (6.2976, -75.5776),
    ("Medellín", "El Poblado"): (6.2006, -75.5637),
    ("Medellín", "Guayabal"): (6.2061, -75.5879),
    ("Medellín", "La América"): (6.2507, -75.6079),
    ("Medellín", "Laureles"): (6.242, -75.5958),
    ("Medellín", "Manrique"): (6.2751, -75.5459),
    ("Medellín", "Palmitas"): (6.3175, -75.6916),
    ("Medellín", "Popular"): (6.2933, -75.5448),
    ("Medellín", "Robledo"): (6.2791, -75.5888),
    ("Medellín", "San Antonio de Prado"): (6.2211, -75.6772),
    ("Medellín", "San Cristóbal"): (6.2933, -75.6345),
    ("Medellín", "San Javier"): (6.2563, -75.6215),
    ("Medellín", "Santa Cruz"): (6.297, -75.5549),
    ("Medellín", "Santa Elena"): (6.2105, -75.498),
    ("Medellín", "Villa Hermosa"): (6.2585, -75.5513),
    ("Sabaneta", "Centro"): (6.1515, -75.6154),
    ("Sabaneta", "Holanda"): (6.147, -75.626),
    ("Sabaneta", "María Auxiliadora"): (6.1498, -75.5982),
    ("Sabaneta", "Prados de Sabaneta"): (6.1483, -75.6234),
}
MUNICIPIOS = {
    "Barbosa": (6.437, -75.3314),
    "Bello": (6.335, -75.5583),
    "Caldas": (6.0919, -75.6357),
    "Copacabana": (6.3461, -75.508),
    "Envigado": (6.1701, -75.5874),
    "Girardota": (6.3774, -75.446),
    "Itagüí": (6.1724, -75.6093),
    "La Estrella": (6.1577, -75.6434),
    "Medellín": (6.2501, -75.568),
    "Sabaneta": (6.1515, -75.6154),
}
ZOOM = 13
TESELA = 256
RADIO_BARRIO_M = 1200
RADIO_MUNICIPIO_M = 2500


def zona(barrio):
    """(lat, lng, radio_m, exacta_del_barrio) o None si no hay centro para el barrio ni su municipio."""
    if not barrio:
        return None
    c = CENTROS.get((barrio.ciudad, barrio.nombre))
    if c:
        return c[0], c[1], RADIO_BARRIO_M, True
    m = MUNICIPIOS.get(barrio.ciudad)
    return (m[0], m[1], RADIO_MUNICIPIO_M, False) if m else None


def mapa(barrio, ancho=640, alto=208):
    """Datos del mapa estático: solo las teselas que tocan una ventana de `ancho`×`alto` px alrededor del centro (4 a 6),
    con su desplazamiento en px respecto al centro, y el diámetro del círculo en px."""
    z = zona(barrio)
    if not z:
        return None
    lat, lng, radio_m, _ = z
    n = 2 ** ZOOM
    x = (lng + 180) / 360 * n
    y = (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n
    columnas = range(math.floor(x - ancho / 2 / TESELA), math.floor(x + ancho / 2 / TESELA) + 1)
    filas = range(math.floor(y - alto / 2 / TESELA), math.floor(y + alto / 2 / TESELA) + 1)
    teselas = [{"url": f"https://tile.openstreetmap.org/{ZOOM}/{tx}/{ty}.png",
                "x": round((tx - x) * TESELA), "y": round((ty - y) * TESELA)} for tx in columnas for ty in filas]
    metros_px = 156543.03392 * math.cos(math.radians(lat)) / n
    return {"teselas": teselas, "diametro": round(2 * radio_m / metros_px)}
