"""uso: cat_tvs.py <fig> <p1,p2> : reescribe la figura en tvs-apache160-4v.json desde el texto (ref código desc cant sap)."""
import fitz, re, json, sys
PDF=r"C:\dev\TallerYa\manual_despiece\tvs-apache-rtr-160\tvs-apache-rtr160-4v-2026-colombia-catalogo-partes.pdf"
CAT=r"C:\dev\TallerYa\informes_noche\piloto-esquema\motor\catalogo\tvs-apache160-4v.json"
FIX={"PIST�N":"PISTÓN","TAP�N":"TAPÓN","V�LVULA":"VÁLVULA","VERSI�N":"VERSIÓN","M�NIM":"MÍNIM","RALENT�":"RALENTÍ","CAMI�N":"CAMIÓN","DI�METRO":"DIÁMETRO","PL�STIC":"PLÁSTIC","CADENA":"CADENA","EXPANSI�N":"EXPANSIÓN","SE�AL":"SEÑAL","PI�ON":"PIÑÓN"}
def arreglar(x):
    for a,b in FIX.items(): x=x.replace(a,b)
    return x
fig=sys.argv[1]; pags=[int(x) for x in sys.argv[2].split(",")]
d=fitz.open(PDF); cat=json.load(open(CAT,encoding="utf8"))
partes=[]; titulo=""
for n in pags:
    t=" ".join(d[n-1].get_text().split())
    m=re.search(r"FIGURA ?N\S*\s*\d+\s*:\s*(.+?)(?: \(\d/\d\))?$",t); titulo=titulo or (m.group(1) if m else "")
    t=re.sub(r"^.*?CANT\. SAP ","",t); t=re.sub(r" \d+ FIGURA ?N.*$","",t)
    for r in re.finditer(r"(\d+[A-Z]?) (\S+) (.+?) (\d+)(?: (\d{8}))?(?= \d+[A-Z]? \S+ |$)",t):
        partes.append({"ref":r.group(1),"codigo":r.group(2) if r.group(2)!="-----" else "","descripcion":arreglar(r.group(3)),"cantidad":int(r.group(4))})
old=cat["figuras"].get(fig,{})
cat["figuras"][fig]={"titulo":titulo or old.get("titulo",""),"paginas":pags,"partes":partes}
json.dump(cat,open(CAT,"w",encoding="utf8"),ensure_ascii=False,indent=1)
print(fig,titulo,len(partes)); [print(" ",p["ref"],p["codigo"],p["descripcion"][:40],p["cantidad"]) for p in partes]
