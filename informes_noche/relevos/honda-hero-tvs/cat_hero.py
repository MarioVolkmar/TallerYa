"""uso: cat_hero.py <clave> <p1,p2>: agrega la figura al catálogo hero-hunk150.json (Hero, ago-2012)."""
import fitz, re, json, sys, os
PDF=r"C:\dev\TallerYa\manual_despiece\hero-hunk-150\322778649-Catalogo-Despieces-Hero-Hunk.pdf"
CAT=r"C:\dev\TallerYa\informes_noche\piloto-esquema\motor\catalogo\hero-hunk150.json"
FIX={"PI\ufffdON":"PIÑÓN","\ufffdntem":"Ítem","N\ufffdmero":"Número","Descripci\ufffdn":"Descripción","CIGUE\ufffdAL":"CIGÜEÑAL","V\ufffdLVULA":"VÁLVULA","\ufffd":"Ñ"}
def arr(x):
    for a,b in FIX.items(): x=x.replace(a,b)
    return x
clave=sys.argv[1]; pags=[int(x) for x in sys.argv[2].split(",")]
d=fitz.open(PDF)
cat=json.load(open(CAT,encoding="utf8")) if os.path.exists(CAT) else {"moto":"hero-hunk150","fuente":os.path.basename(PDF),"figuras":{}}
partes=[]; titulo=""
for n in pags:
    t=" ".join(d[n-1].get_text().split())
    titulo=titulo or arr(re.match(r"\S+ (.+?) .ntem de",t).group(1))
    t=re.sub(r"^.*?Necesario ","",t)
    for r in re.finditer(r"(\d+[A-Z]?) ([0-9A-Z]{5}-[0-9A-Z]{3,5}(?:-[0-9A-Z]{2,5})?) (.+?) (\d+)(?= \d+[A-Z]? [0-9A-Z]{5}-| \d+$|$)",t):
        partes.append({"ref":r.group(1),"codigo":r.group(2),"descripcion":arr(r.group(3)),"cantidad":int(r.group(4))})
cat["figuras"][clave]={"titulo":titulo,"paginas":pags,"partes":partes}
json.dump(cat,open(CAT,"w",encoding="utf8"),ensure_ascii=False,indent=1)
print(clave,titulo,len(partes)); [print(" ",p["ref"],p["codigo"],p["descripcion"][:42],p["cantidad"]) for p in partes]
