"""Informe PDF de la inspección (reportlab): puntajes por categoría, hallazgos, fotos, revisión legal, QR a la página
pública de verificación y el descargo. Sin precio de la moto: el informe se limita al peritaje."""
from io import BytesIO

from django.utils import timezone
from reportlab.graphics import renderPDF
from reportlab.graphics.barcode.qr import QrCodeWidget
from reportlab.graphics.shapes import Drawing
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (Flowable, Image, KeepTogether, Paragraph, SimpleDocTemplate, Spacer, Table,
                                TableStyle)

from .models import DESCARGO, Resultado

TINTA = colors.HexColor("#1c2022")
LAVA = colors.HexColor("#d9480f")
VERDE = colors.HexColor("#2b8a3e")
AMBAR = colors.HexColor("#e8a317")
ROJO = colors.HexColor("#c92a2a")
GRIS = colors.HexColor("#868e96")


def _color(puntaje):
    return VERDE if puntaje >= 80 else AMBAR if puntaje >= 60 else ROJO


class Barra(Flowable):
    def __init__(self, puntaje, ancho=70 * mm, alto=4 * mm):
        super().__init__()
        self.puntaje, self.width, self.height = puntaje, ancho, alto

    def draw(self):
        c = self.canv
        c.setFillColor(colors.HexColor("#e9ecef"))
        c.roundRect(0, 0, self.width, self.height, 2, stroke=0, fill=1)
        c.setFillColor(_color(self.puntaje))
        c.roundRect(0, 0, self.width * self.puntaje / 100, self.height, 2, stroke=0, fill=1)


def _qr(url, lado=30 * mm):
    widget = QrCodeWidget(url)
    x1, y1, x2, y2 = widget.getBounds()
    dibujo = Drawing(lado, lado, transform=[lado / (x2 - x1), 0, 0, lado / (y2 - y1), 0, 0])
    dibujo.add(widget)
    return dibujo


def _foto(campo, ancho=55 * mm):
    """Imagen del almacén privado reducida al ancho dado (None si no se puede leer)."""
    try:
        campo.open("rb")
        datos = BytesIO(campo.read())
        campo.close()
        img = Image(datos)
        escala = ancho / img.imageWidth
        img.drawWidth, img.drawHeight = ancho, img.imageHeight * escala
        return img
    except Exception:
        return None


def generar(inspeccion, url_verificar):
    salida = BytesIO()
    doc = SimpleDocTemplate(salida, pagesize=A4, leftMargin=16 * mm, rightMargin=16 * mm, topMargin=14 * mm,
                            bottomMargin=16 * mm, title=f"Inspección TallerYa {inspeccion.codigo}",
                            author="TallerYa")
    base = getSampleStyleSheet()
    normal = ParagraphStyle("n", parent=base["Normal"], fontName="Helvetica", fontSize=9.5, leading=13, textColor=TINTA)
    chico = ParagraphStyle("c", parent=normal, fontSize=8, leading=10.5, textColor=GRIS)
    h1 = ParagraphStyle("h1", parent=normal, fontName="Helvetica-Bold", fontSize=18, leading=22)
    h2 = ParagraphStyle("h2", parent=normal, fontName="Helvetica-Bold", fontSize=12, leading=16, spaceBefore=10,
                        spaceAfter=4, textColor=LAVA)
    negrita = ParagraphStyle("b", parent=normal, fontName="Helvetica-Bold")
    e = []

    # Encabezado: título, datos y QR
    terminada = timezone.localtime(inspeccion.terminada) if inspeccion.terminada else None
    datos = [
        Paragraph("Informe de inspección", h1),
        Paragraph(f"<b>{inspeccion.nombre_moto}</b>", normal),
        Paragraph(" · ".join(x for x in [
            f"Placa {inspeccion.placa}" if inspeccion.placa else "",
            f"{inspeccion.km:,} km".replace(",", ".") if inspeccion.km else "",
            f"VIN {inspeccion.vin}" if inspeccion.vin else "",
            f"Motor {inspeccion.numero_motor}" if inspeccion.numero_motor else ""] if x), normal),
        Paragraph(f"{inspeccion.paquete} · Código {inspeccion.codigo}"
                  + (f" · Protocolo de peritaje v{inspeccion.protocolo_version}" if inspeccion.protocolo_version else ""), chico),
        Paragraph((f"Hecha el {terminada:%d/%m/%Y}" if terminada else "") +
                  (f" · vigente hasta el {inspeccion.vence:%d/%m/%Y}" if inspeccion.vence else ""), chico),
    ]
    qr = Table([[_qr(url_verificar)], [Paragraph("Verifica este informe", chico)]], colWidths=[34 * mm])
    cabeza = Table([[datos, qr]], colWidths=[doc.width - 36 * mm, 36 * mm])
    cabeza.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("ALIGN", (1, 0), (1, 0), "CENTER")]))
    e += [cabeza, Spacer(1, 4 * mm)]

    # Puntajes
    if inspeccion.puntaje is not None:
        sello = " · Moto certificada TallerYa" if inspeccion.certificada else ""
        if inspeccion.criticos_mal:
            sello = f" · Sin sello: {inspeccion.criticos_mal} punto{'s' if inspeccion.criticos_mal > 1 else ''} crítico{'s' if inspeccion.criticos_mal > 1 else ''} en «Mal»"
        tono = "#" + _color(inspeccion.puntaje).hexval()[2:]
        e.append(Paragraph(f"Puntaje general: <font color='{tono}'>{inspeccion.puntaje}/100</font>{sello}", h2))
        filas = [[Paragraph(p["seccion"], normal), Barra(p["puntaje"]), Paragraph(f"<b>{p['puntaje']}</b>", normal)]
                 for p in inspeccion.puntajes]
        if filas:
            t = Table(filas, colWidths=[60 * mm, 75 * mm, 15 * mm])
            t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]))
            e.append(t)

    # Revisión legal
    legal = getattr(inspeccion, "legal", None) if inspeccion.paquete.incluye_legal else None
    if legal:
        e.append(Paragraph("Revisión legal (consulta manual)", h2))
        for dato, texto, _tono in legal.resumen():
            e.append(Paragraph(f"<b>{_esc(dato)}:</b> {_esc(texto)}", normal))
        for nombre, notas in (("Notas del RUNT", legal.runt_notas), ("Notas del SIMIT", legal.simit_notas)):
            if notas:
                e.append(Paragraph(f"<b>{nombre}:</b> {_esc(notas)}", normal))
        capturas = [x for x in (_foto(legal.runt_captura, 80 * mm), _foto(legal.simit_captura, 80 * mm)) if x]
        if capturas:
            e += [Spacer(1, 2 * mm), Table([capturas], colWidths=[85 * mm] * len(capturas))]

    # Hallazgos
    resultados = list(inspeccion.resultados.all())
    if resultados:
        hallazgos = [r for r in resultados if r.estado in (Resultado.Estado.MAL, Resultado.Estado.REGULAR)]
        e.append(Paragraph("Hallazgos", h2))
        if hallazgos:
            for r in sorted(hallazgos, key=lambda r: r.estado != Resultado.Estado.MAL):
                marca = "<font color='#c92a2a'>Urgente</font>" if r.estado == Resultado.Estado.MAL else "<font color='#b7791f'>Pronto</font>"
                critico = " <font color='#c92a2a'>(crítico)</font>" if r.critico and r.estado == Resultado.Estado.MAL else ""
                e.append(Paragraph(f"{marca} · <b>{_esc(r.seccion)}:</b> {_esc(r.codigo)} {_esc(r.texto)}{critico}" + (f" · {_esc(r.nota)}" if r.nota else ""), normal))
        else:
            e.append(Paragraph("No se encontraron puntos para atender.", normal))
        e.append(Paragraph("Lista completa", h2))
        actual = None
        filas = []
        for r in resultados:
            if r.seccion != actual:
                actual = r.seccion
                filas.append([Paragraph(f"<b>{_esc(r.seccion)}</b>", normal), ""])
            filas.append([Paragraph((f"{_esc(r.codigo)} " if r.codigo else "") + _esc(r.texto) + (f" <font color='#868e96'>· {_esc(r.nota)}</font>" if r.nota else ""), normal),
                          Paragraph(r.get_estado_display(), negrita if r.estado == Resultado.Estado.MAL else normal)])
        t = Table(filas, colWidths=[doc.width - 40 * mm, 40 * mm], repeatRows=0)
        t.setStyle(TableStyle([("LINEBELOW", (0, 0), (-1, -1), 0.25, colors.HexColor("#dee2e6")),
                               ("VALIGN", (0, 0), (-1, -1), "TOP")]))
        e.append(t)

    # Conclusión
    if inspeccion.conclusion:
        e += [Paragraph("Conclusión del inspector", h2), Paragraph(_esc(inspeccion.conclusion).replace("\n", "<br/>"), normal)]

    # Fotos (las de llegada primero)
    con_foto = [r for r in resultados if r.foto]
    llegada = list(inspeccion.fotos_llegada.all())
    if con_foto or llegada:
        e.append(Paragraph("Fotos", h2))
        celdas = []
        for f in llegada:
            img = _foto(f.foto)
            if img:
                celdas.append([img, Paragraph(_esc(f.get_vista_display()), chico)])
        for r in con_foto:
            img = _foto(r.foto)
            if img:
                celdas.append([img, Paragraph(_esc(r.texto), chico)])
        filas = [celdas[i:i + 3] for i in range(0, len(celdas), 3)]
        for fila in filas:
            fila += [""] * (3 - len(fila))
            e.append(KeepTogether(Table([fila], colWidths=[doc.width / 3] * 3,
                                        style=[("VALIGN", (0, 0), (-1, -1), "TOP")])))

    e += [Spacer(1, 6 * mm), Paragraph(f"<b>Descargo.</b> {DESCARGO}", chico),
          Paragraph(f"Verifica que este informe es auténtico y está vigente en {url_verificar}", chico)]
    doc.build(e)
    return salida.getvalue()


def _esc(texto):
    return (texto or "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def generar_protocolo(protocolo):
    """PDF del protocolo de peritaje (una versión publicada) para el perito: cómo se califica y cada punto."""
    from .models import PESOS, PUNTAJE_SELLO, AplicaPunto
    salida = BytesIO()
    doc = SimpleDocTemplate(salida, pagesize=A4, leftMargin=14 * mm, rightMargin=14 * mm, topMargin=14 * mm,
                            bottomMargin=16 * mm, title=f"Protocolo de peritaje TallerYa v{protocolo.version}", author="TallerYa")
    base = getSampleStyleSheet()
    normal = ParagraphStyle("n", parent=base["Normal"], fontName="Helvetica", fontSize=9, leading=12, textColor=TINTA)
    chico = ParagraphStyle("c", parent=normal, fontSize=7.5, leading=9.5, textColor=GRIS)
    centro = ParagraphStyle("ce", parent=normal, alignment=1)
    h1 = ParagraphStyle("h1", parent=normal, fontName="Helvetica-Bold", fontSize=18, leading=22)
    h2 = ParagraphStyle("h2", parent=normal, fontName="Helvetica-Bold", fontSize=12, leading=16, spaceBefore=10, spaceAfter=3, textColor=LAVA)
    cuentas = protocolo.cuentas
    fecha = timezone.localtime(protocolo.publicado)
    e = [Paragraph("Protocolo de peritaje de motos usadas", h1),
         Paragraph(f"TallerYa · versión {protocolo.version} del {fecha:%d/%m/%Y}" + (f" · {_esc(protocolo.nota)}" if protocolo.nota else ""), chico),
         Paragraph(f"{cuentas['secciones']} secciones · {cuentas['puntos']} puntos · {cuentas['criticos']} críticos · "
                   f"{cuentas['fotos']} con foto obligatoria", normal),
         Paragraph("Cómo se califica", h2)]
    for linea in [
        "Cada punto: <b>Bien</b> (100) · <b>Regular</b> (50) · <b>Mal</b> (0) · <b>No aplica</b> (no cuenta). La nota se escribe en Regular o Mal.",
        "Peso del punto: " + " · ".join(n for _, n in PESOS) + ". Puntaje total = promedio ponderado de todos los puntos; la sección solo agrupa y muestra su subtotal.",
        f"<b>Crítico</b>: si sale en «Mal», el informe no lleva sello, sin importar el puntaje. Sello: {PUNTAJE_SELLO} puntos o más y ningún crítico en «Mal».",
        "<b>Foto obligatoria</b>: sin ella la sección no se cierra. El perito puede subir fotos y notas en cualquier punto.",
        "Al llegar, sin calificar: fotos de los 4 costados, el tablero con el kilometraje y la moto completa con la placa.",
        "Aplica: el punto sale solo si la ficha de la línea lo indica; lo que la ficha no dice (inyección, ABS, radios, patada) sale siempre y se marca «No aplica».",
        "Revisión remota: solo las secciones marcadas «remota». A domicilio: todo.",
    ]:
        e.append(Paragraph("• " + linea, normal))
    aplica = dict(AplicaPunto.choices)
    ancho = doc.width
    for n, s in enumerate(protocolo.contenido, start=1):
        cabeza = [Paragraph(f"{n}. {_esc(s['nombre'])}" + (" <font size=8 color='#868e96'>· va en la remota</font>" if s["en_remota"] else ""), h2)]
        if s["descripcion"]:
            cabeza.append(Paragraph(_esc(s["descripcion"]), chico))
        filas = [[Paragraph(f"<b>{t}</b>", chico) for t in ("#", "Punto y qué se mira", "Peso", "Foto", "Crítico", "Aplica")]]
        for p in s["puntos"]:
            filas.append([Paragraph(p["codigo"], normal),
                          Paragraph(f"<b>{_esc(p['texto'])}</b><br/><font color='#495057'>{_esc(p['ayuda'])}</font>", normal),
                          Paragraph(str(p["peso"]), centro), Paragraph("Sí" if p["foto_obligatoria"] else "", centro),
                          Paragraph("<font color='#c92a2a'><b>Sí</b></font>" if p["critico"] else "", centro),
                          Paragraph(_esc(aplica.get(p["aplica"], p["aplica"])), chico)])
        t = Table(filas, colWidths=[10 * mm, ancho - 72 * mm, 11 * mm, 11 * mm, 13 * mm, 27 * mm], repeatRows=1)
        t.setStyle(TableStyle([("LINEBELOW", (0, 0), (-1, -1), 0.25, colors.HexColor("#dee2e6")),
                               ("VALIGN", (0, 0), (-1, -1), "TOP"), ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#f1f3f5"))]))
        e.append(KeepTogether(cabeza + [Spacer(1, 1 * mm), t]))

    def pie(canvas, documento):
        canvas.saveState()
        canvas.setFont("Helvetica", 7.5)
        canvas.setFillColor(GRIS)
        canvas.drawString(14 * mm, 9 * mm, f"Protocolo de peritaje TallerYa v{protocolo.version}")
        canvas.drawRightString(A4[0] - 14 * mm, 9 * mm, f"Página {documento.page}")
        canvas.restoreState()

    doc.build(e, onFirstPage=pie, onLaterPages=pie)
    return salida.getvalue()
