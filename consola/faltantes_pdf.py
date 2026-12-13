"""Infográfico PDF «Qué le falta a cada moto» (reportlab, ya en requirements): resumen, barras por categoría,
matriz de todas las líneas y una ficha por moto con lo que falta y su prioridad."""
from io import BytesIO

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (BaseDocTemplate, Flowable, Frame, KeepTogether, NextPageTemplate, PageBreak, PageTemplate,
                                Paragraph, Spacer, Table, TableStyle)

from garaje import auditoria_lineas as aud

TINTA = colors.HexColor("#1c2022")
CARBON = colors.HexColor("#111517")
LAVA = colors.HexColor("#d9480f")
CREMA = colors.HexColor("#f4efe3")
PAPEL = colors.HexColor("#fffdf7")
BORDE = colors.HexColor("#d8cfbb")
SUAVE = colors.HexColor("#5c6366")
COLOR = {aud.COMPLETO: colors.HexColor("#2b8a3e"), aud.PARCIAL: colors.HexColor("#e8a317"),
         aud.FALTA: colors.HexColor("#c92a2a"), aud.NA: colors.HexColor("#adb5bd")}
PRIO = {"alta": COLOR[aud.FALTA], "media": colors.HexColor("#b07800"), "baja": SUAVE}
CORTA = aud.CORTA
ANCHO = A4[0] - 28 * mm

normal = ParagraphStyle("n", fontName="Helvetica", fontSize=8.5, leading=11, textColor=TINTA)
chico = ParagraphStyle("c", parent=normal, fontSize=7.2, leading=9.2, textColor=SUAVE)
h2 = ParagraphStyle("h2", parent=normal, fontName="Helvetica-Bold", fontSize=13, leading=16, spaceBefore=4, spaceAfter=6)
nombre_moto = ParagraphStyle("nm", parent=normal, fontName="Helvetica-Bold", fontSize=10, leading=12)


def _hex(c):
    return c.hexval()[2:]


class Dona(Flowable):
    """Anillo de avance con el porcentaje al centro."""

    def __init__(self, pct, lado=34 * mm):
        super().__init__()
        self.pct, self.width, self.height = pct, lado, lado

    def draw(self):
        c, r = self.canv, self.width / 2
        c.setLineWidth(5 * mm)
        c.setStrokeColor(colors.HexColor("#ece5d3"))
        c.circle(r, r, r - 2.5 * mm, stroke=1, fill=0)
        c.setStrokeColor(LAVA)
        c.arc(2.5 * mm, 2.5 * mm, 2 * r - 2.5 * mm, 2 * r - 2.5 * mm, 90, -360 * self.pct / 100)
        c.setFillColor(TINTA)
        c.setFont("Helvetica-Bold", 17)
        c.drawCentredString(r, r - 1 * mm, f"{self.pct} %")
        c.setFont("Helvetica", 7)
        c.setFillColor(SUAVE)
        c.drawCentredString(r, r - 5.5 * mm, "avance promedio")


class Barras(Flowable):
    """Una barra apilada (completo · parcial · falta) por categoría."""

    def __init__(self, columnas, ancho=ANCHO):
        super().__init__()
        self.columnas, self.width = columnas, ancho
        self.fila = 8.2 * mm
        self.height = self.fila * len(columnas) + 8 * mm

    def draw(self):
        c = self.canv
        x0, xn = 40 * mm, self.width - 16 * mm
        largo = xn - x0
        y = self.height - 8 * mm
        # leyenda
        lx = x0
        for est, texto in ((aud.COMPLETO, "Completo"), (aud.PARCIAL, "Parcial"), (aud.FALTA, "Falta")):
            c.setFillColor(COLOR[est])
            c.roundRect(lx, y + 3 * mm, 3 * mm, 3 * mm, 0.8, stroke=0, fill=1)
            c.setFillColor(SUAVE)
            c.setFont("Helvetica", 7.5)
            c.drawString(lx + 4.5 * mm, y + 3.6 * mm, texto)
            lx += 24 * mm
        for col in self.columnas:
            y -= self.fila
            c.setFillColor(TINTA)
            c.setFont("Helvetica-Bold", 8.5)
            c.drawString(0, y + 2.2 * mm, col["etiqueta"])
            total = col["medibles"] or 1
            c.setFillColor(colors.HexColor("#ece5d3"))
            c.roundRect(x0, y + 1 * mm, largo, 5 * mm, 2.5 * mm, stroke=0, fill=1)
            x = x0
            for est in (aud.COMPLETO, aud.PARCIAL, aud.FALTA):
                n = col[est]
                if not n:
                    continue
                w = largo * n / total
                c.setFillColor(COLOR[est])
                c.rect(x, y + 1 * mm, w, 5 * mm, stroke=0, fill=1)
                if w > 6 * mm:
                    c.setFillColor(colors.white)
                    c.setFont("Helvetica-Bold", 7)
                    c.drawCentredString(x + w / 2, y + 2.6 * mm, str(n))
                x += w
            c.setFillColor(SUAVE)
            c.setFont("Helvetica", 7.5)
            c.drawRightString(self.width, y + 2.4 * mm, f"{col['pct_completo']} %")


class Avance(Flowable):
    """Barrita de avance de una moto."""

    def __init__(self, pct, ancho=40 * mm, alto=2.6 * mm, color=LAVA):
        super().__init__()
        self.pct, self.width, self.height, self.color = pct, ancho, alto, color

    def draw(self):
        c = self.canv
        c.setFillColor(colors.HexColor("#ece5d3"))
        c.roundRect(0, 0, self.width, self.height, self.height / 2, stroke=0, fill=1)
        if self.pct:
            c.setFillColor(self.color)
            c.roundRect(0, 0, max(self.width * self.pct / 100, self.height), self.height, self.height / 2, stroke=0, fill=1)


def _kpi(valor, texto, color=TINTA):
    return [Paragraph(f'<font size="20" color="#{_hex(color)}"><b>{valor}</b></font>', ParagraphStyle("k", parent=normal, leading=22)),
            Paragraph(texto, chico)]


def _portada(fichas, resumen, fecha):
    e = []
    kpis = Table([[_kpi(resumen["motos"], "líneas en el catálogo"),
                   _kpi(resumen["alta"], "con prioridad alta", PRIO["alta"]),
                   _kpi(resumen["media"], "con prioridad media", PRIO["media"]),
                   _kpi(resumen["baja"], "con prioridad baja", PRIO["baja"]),
                   _kpi(resumen["pendientes"], "pendientes en total")]],
                 colWidths=[(ANCHO - 38 * mm) / 5] * 5)
    kpis.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0)]))
    cabeza = Table([[Dona(resumen["promedio"]), kpis]], colWidths=[38 * mm, ANCHO - 38 * mm])
    cabeza.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("LEFTPADDING", (0, 0), (-1, -1), 0)]))
    e += [cabeza, Spacer(1, 6 * mm)]

    t = resumen["tareas"]
    total_t = sum(t.values()) or 1
    e.append(Paragraph("Por categoría", h2))
    e.append(Paragraph("Cuántas de las líneas tienen cada parte completa, parcial (aproximada o tomada de otra "
                       "referencia de la misma línea) o sin nada. El porcentaje de la derecha es lo completo.", chico))
    e += [Spacer(1, 2 * mm), Barras(resumen["columnas"]), Spacer(1, 5 * mm)]

    e.append(Paragraph("Tareas de los intervalos", h2))
    filas = [[Paragraph(f'<font size="15"><b>{t["exactas"]}</b></font><br/>exactas del manual', normal),
              Paragraph(f'<font size="15" color="#{_hex(COLOR[aud.PARCIAL])}"><b>{t["aprox"]}</b></font><br/>aproximadas: confirmar', normal),
              Paragraph(f'<font size="15" color="#{_hex(SUAVE)}"><b>{t["sin_dato"]}</b></font><br/>sin dato en el manual', normal)]]
    tabla = Table(filas, colWidths=[ANCHO / 3] * 3)
    tabla.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0)]))
    e += [tabla, Spacer(1, 2 * mm),
          Avance(round(100 * t["exactas"] / total_t), ANCHO, 3 * mm, COLOR[aud.COMPLETO]), Spacer(1, 6 * mm)]

    e.append(Paragraph("Por dónde empezar", h2))
    primeras = fichas[:8]
    filas = [[Paragraph(f"<b>{f.nombre}</b>", normal), Avance(f.porcentaje, 60 * mm, 2.6 * mm, PRIO[f.prioridad]),
              Paragraph(f"<b>{f.porcentaje} %</b>", normal),
              Paragraph(", ".join(c.etiqueta for c, p in f.pendientes if p == "alta" or c.estado == aud.FALTA)[:70]
                        or "detalles", chico)] for f in primeras]
    tabla = Table(filas, colWidths=[46 * mm, 64 * mm, 14 * mm, ANCHO - 124 * mm])
    tabla.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                               ("LINEBELOW", (0, 0), (-1, -2), 0.4, BORDE)]))
    e += [tabla, Spacer(1, 6 * mm)]

    return e


def _matriz(fichas):
    claves = [c for c, _, _ in aud.COLUMNAS]
    cab = [Paragraph("<b>Moto</b>", chico)] + [Paragraph(f"<b>{CORTA[c]}</b>", ParagraphStyle("m", parent=chico, alignment=1)) for c in claves] \
        + [Paragraph("<b>%</b>", ParagraphStyle("m2", parent=chico, alignment=2))]
    datos, estilo = [cab], [
        ("FONTSIZE", (0, 0), (-1, -1), 7), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 1), (-1, -1), 1.2), ("BOTTOMPADDING", (0, 1), (-1, -1), 1.2),
        ("LINEBELOW", (0, 0), (-1, 0), 0.6, TINTA), ("ALIGN", (-1, 1), (-1, -1), "RIGHT"),
        ("LEFTPADDING", (1, 0), (-1, 0), 1), ("RIGHTPADDING", (1, 0), (-1, 0), 1),
    ]
    for i, f in enumerate(fichas, start=1):
        datos.append([Paragraph(f.nombre, ParagraphStyle("mn", parent=normal, fontSize=7.2, leading=8.6))]
                     + ["" for _ in claves] + [f"{f.porcentaje}"])
        for j, c in enumerate(claves, start=1):
            estilo.append(("BACKGROUND", (j, i), (j, i), COLOR[f.por_clave[c].estado]))
        estilo.append(("TEXTCOLOR", (-1, i), (-1, i), PRIO[f.prioridad]))
        estilo.append(("FONTNAME", (-1, i), (-1, i), "Helvetica-Bold"))
    estilo.append(("GRID", (1, 1), (-2, -1), 1.2, colors.white))
    ancho_celda = 12.5 * mm
    tabla = Table(datos, colWidths=[ANCHO - ancho_celda * len(claves) - 10 * mm] + [ancho_celda] * len(claves) + [10 * mm],
                  repeatRows=1)
    tabla.setStyle(TableStyle(estilo))
    return [Paragraph("Todas las motos de un vistazo", h2),
            Paragraph("Verde completo · ámbar parcial · rojo falta · gris sin datos. Ordenadas de la que más le falta "
                      "a la más completa; a la derecha, el avance.", chico), Spacer(1, 3 * mm), tabla]


class Chips(Flowable):
    """Las categorías de una moto como pastillas de color (5 por fila)."""

    def __init__(self, columnas, ancho):
        super().__init__()
        self.columnas, self.width = columnas, ancho
        self.alto, self.sep = 4.6 * mm, 1.4 * mm
        self.height = 2 * self.alto + self.sep

    def draw(self):
        c = self.canv
        w = (self.width - 4 * self.sep) / 5
        for i, col in enumerate(self.columnas):
            fila, pos = divmod(i, 5)
            x, y = pos * (w + self.sep), (1 - fila) * (self.alto + self.sep)
            c.setFillColor(COLOR[col.estado])
            c.roundRect(x, y, w, self.alto, self.alto / 2, stroke=0, fill=1)
            c.setFillColor(colors.white)
            c.setFont("Helvetica-Bold", 6.6)
            c.drawCentredString(x + w / 2, y + 1.5 * mm, CORTA[col.clave])


def _ficha(f, ancho):
    util = ancho - 7 * mm  # ancho útil de la tarjeta (sin el relleno)
    estados = Chips(f.columnas, util)
    filas = [
        [Paragraph(f.nombre, nombre_moto),
         Paragraph(f'<para alignment="right"><font color="#{_hex(PRIO[f.prioridad])}"><b>Prioridad {f.prioridad}</b></font></para>', chico)],
        [Table([[Avance(f.porcentaje, util - 16 * mm), Paragraph(f'<para alignment="right"><b>{f.porcentaje} %</b></para>', normal)]],
               colWidths=[util - 14 * mm, 14 * mm],
               style=[("LEFTPADDING", (0, 0), (-1, -1), 0), ("VALIGN", (0, 0), (-1, -1), "MIDDLE")]), ""],
        [estados, ""],
    ]
    pend = f.pendientes
    if pend:
        for c, prio in pend[:5]:
            filas.append([Paragraph(f'<font color="#{_hex(PRIO[prio])}"><b>{prio.capitalize()}</b></font> · '
                                    f'<b>{c.etiqueta}.</b> {c.falta}', chico), ""])
        if len(pend) > 5:
            filas.append([Paragraph(f"y {len(pend) - 5} más.", chico), ""])
    else:
        filas.append([Paragraph("Nada pendiente.", chico), ""])
    tabla = Table(filas, colWidths=[ancho - 36 * mm, 36 * mm])
    estilo = [("BACKGROUND", (0, 0), (-1, -1), PAPEL), ("BOX", (0, 0), (-1, -1), 0.6, BORDE),
              ("LINEBEFORE", (0, 0), (0, -1), 2.5, PRIO[f.prioridad]),
              ("LEFTPADDING", (0, 0), (-1, -1), 4 * mm), ("RIGHTPADDING", (0, 0), (-1, -1), 3 * mm),
              ("TOPPADDING", (0, 0), (-1, -1), 1.3), ("BOTTOMPADDING", (0, 0), (-1, -1), 1.3),
              ("TOPPADDING", (0, 0), (-1, 0), 3 * mm), ("BOTTOMPADDING", (0, -1), (-1, -1), 3 * mm),
              ("VALIGN", (0, 0), (-1, -1), "TOP"), ("TOPPADDING", (0, 3), (-1, 3), 2.5 * mm)]
    for i in range(1, len(filas)):
        estilo.append(("SPAN", (0, i), (1, i)))
    tabla.setStyle(TableStyle(estilo))
    return tabla


def _fichas(fichas):
    ancho = (ANCHO - 5 * mm) / 2
    filas = [[_ficha(fichas[i], ancho), _ficha(fichas[i + 1], ancho) if i + 1 < len(fichas) else ""]
             for i in range(0, len(fichas), 2)]
    e = [Paragraph("Ficha por moto", h2),
         Paragraph("Lo que falta de cada una, lo de más prioridad primero. El color del borde es la prioridad de la moto.", chico),
         Spacer(1, 3 * mm)]
    for fila in filas:
        t = Table([fila], colWidths=[ancho + 5 * mm, ancho], spaceAfter=4 * mm)
        t.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (0, -1), 5 * mm),
                               ("RIGHTPADDING", (1, 0), (1, -1), 0), ("VALIGN", (0, 0), (-1, -1), "TOP")]))
        e.append(KeepTogether(t))
    e.append(Spacer(1, 2 * mm))
    pesos = " · ".join(f"{et} {p:g}" for _, et, p in aud.COLUMNAS)
    e.append(KeepTogether([Paragraph("Cómo se calcula la prioridad", h2), Paragraph("El avance de cada moto pondera sus categorías (completo = 1, parcial = ½, falta = 0) con estos "
                       f"pesos: {pesos}. Prioridad alta: menos de 50 %; media: de 50 a 79 %; baja: 80 % o más. "
                       "En cada ficha, lo que falta en intervalos, fallas o despiece va primero. «Sin datos» = carpeta "
                       "solo local (fotos o manuales) que no está en este servidor; no cuenta.", chico)]))
    return e


def generar(fichas, resumen, fecha):
    salida = BytesIO()
    doc = BaseDocTemplate(salida, pagesize=A4, leftMargin=14 * mm, rightMargin=14 * mm, topMargin=18 * mm,
                          bottomMargin=14 * mm, title="Qué le falta a cada moto · TallerYa", author="TallerYa")
    texto_fecha = fecha.strftime("%d/%m/%Y %H:%M")

    def primera(c, d):
        c.saveState()
        c.setFillColor(CREMA)
        c.rect(0, 0, A4[0], A4[1], stroke=0, fill=1)
        c.setFillColor(CARBON)
        c.rect(0, A4[1] - 30 * mm, A4[0], 30 * mm, stroke=0, fill=1)
        c.setFillColor(LAVA)
        c.rect(0, A4[1] - 31.2 * mm, A4[0], 1.2 * mm, stroke=0, fill=1)
        c.setFont("Helvetica-Bold", 9)
        c.drawString(14 * mm, A4[1] - 10 * mm, "TALLERYA · CATÁLOGO DE MOTOS")
        c.setFillColor(CREMA)
        c.setFont("Helvetica-Bold", 22)
        c.drawString(14 * mm, A4[1] - 19.5 * mm, "Qué le falta a cada moto")
        c.setFont("Helvetica", 9)
        c.setFillColor(colors.HexColor("#c9bfa7"))
        c.drawString(14 * mm, A4[1] - 25.5 * mm, f"Informe de seguimiento del contenido · {texto_fecha}")
        _pie(c, d)
        c.restoreState()

    def siguientes(c, d):
        c.saveState()
        c.setFillColor(CREMA)
        c.rect(0, 0, A4[0], A4[1], stroke=0, fill=1)
        c.setFillColor(CARBON)
        c.rect(0, A4[1] - 12 * mm, A4[0], 12 * mm, stroke=0, fill=1)
        c.setFillColor(LAVA)
        c.setFont("Helvetica-Bold", 8)
        c.drawString(14 * mm, A4[1] - 7.5 * mm, "TALLERYA")
        c.setFillColor(CREMA)
        c.setFont("Helvetica", 8)
        c.drawString(32 * mm, A4[1] - 7.5 * mm, "Qué le falta a cada moto")
        _pie(c, d)
        c.restoreState()

    def _pie(c, d):
        c.setFillColor(SUAVE)
        c.setFont("Helvetica", 7)
        c.drawString(14 * mm, 7 * mm, "Generado desde la consola de TallerYa · Contenido › Qué le falta a cada moto")
        c.drawRightString(A4[0] - 14 * mm, 7 * mm, f"Página {d.page}")

    alto = A4[1] - 14 * mm
    doc.addPageTemplates([
        PageTemplate("portada", [Frame(14 * mm, 14 * mm, ANCHO, alto - 36 * mm, 0, 0, 0, 0)], onPage=primera),
        PageTemplate("resto", [Frame(14 * mm, 14 * mm, ANCHO, alto - 18 * mm, 0, 0, 0, 0)], onPage=siguientes),
    ])
    e = _portada(fichas, resumen, fecha) + [NextPageTemplate("resto"), PageBreak()] + _matriz(fichas) + [PageBreak()] + _fichas(fichas)
    doc.build(e)
    return salida.getvalue()
