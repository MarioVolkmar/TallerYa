"""Rehace datos/crypton-embrague-arte.js desde la copia de la CB 125F (correr desde motor/). Idempotente si se parte de la copia."""
import pathlib
p = pathlib.Path("datos/crypton-embrague-arte.js")
s = p.read_text(encoding="utf-8")
if "arteTambor" in s:
    s = s[:s.index("/* ---------- tambor centrífugo (2)")]
    head = s[:s.index("/* ---------- campana")]
    campana = s[s.index("/* ---------- campana"):]
else:
    head = s[:s.index("/* ---------- campana (1)")]
    campana = s[s.index("/* ---------- campana (1)"):s.index("/* ---------- placa de presión (7)")]
head = head.replace("/* Arte de la figura E-6-1 de la Honda CB 125F GLH125SH (clutch en el eje de la caja): dibujos propios de TallerYa.",
                    "/* Arte de la figura 12 de la Yamaha Crypton FI 115 (BF24): embrague centrífugo en el cigüeñal y multidisco en el eje de la caja.\n   Dibujos propios de TallerYa; campana y cubo adaptados del clutch de la CB 125F.")
campana = campana.replace("campana (1): canasta abierta hacia ti y la corona de 67 dientes atrás, que mueve el piñón del cigüeñal",
                          "campana (13): canasta abierta hacia ti y la corona atrás, que mueve el piñón del tambor centrífugo")
campana = campana.replace("dentado(gx,gy,67,100,110)", "dentado(gx,gy,60,100,110)").replace("manzana (3): disco", "cubo (14): disco")

nuevo = (pathlib.Path(__file__).parent / "arte_embrague_nuevo.js").read_text(encoding="utf-8")
p.write_text(head + campana + nuevo, encoding="utf-8")
print("escrito", p, len(head + campana + nuevo))
