# -*- coding: utf-8 -*-
import os, datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as L
from openpyxl.formatting.rule import CellIsRule, FormulaRule, ColorScaleRule
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.drawing.image import Image as XLImage
import data, crm_data
from content_common import TOP15

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAVY, BLUE, GREEN, SAND, GOLD, GREY = "0E2A47", "2B63C6", "6FAE3B", "F4F1EA", "C8A24A", "5B6770"
HF = Font(name="Calibri", bold=True, color="FFFFFF", size=10)
TF = Font(name="Cambria", bold=True, color=NAVY, size=15)
BF = Font(name="Calibri", size=10); BOLD = Font(name="Calibri", size=10, bold=True)
thin = Side(style="thin", color="D0D5DB"); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
EUR = '#,##0 "€";-#,##0 "€"'; MADF = '#,##0 "MAD"'; PCT = "0.0%"
INPUT = PatternFill("solid", fgColor="FFF7D6")

def fill(c): return PatternFill("solid", fgColor=c)

def title(ws, t, sub=None, width=None):
    ws["A1"] = t; ws["A1"].font = TF
    if sub: ws["A2"] = sub; ws["A2"].font = Font(name="Calibri", italic=True, color=GREY, size=9)
    ws.sheet_view.showGridLines = False

def header(ws, row, cols, color=NAVY, widths=None):
    for j, h in enumerate(cols, 1):
        c = ws.cell(row=row, column=j, value=h); c.font = HF; c.fill = fill(color)
        c.alignment = Alignment(wrap_text=True, vertical="center"); c.border = BOX
    if widths:
        for j, w in enumerate(widths, 1): ws.column_dimensions[L(j)].width = w
    ws.row_dimensions[row].height = 30
    ws.freeze_panes = ws.cell(row=row + 1, column=1)

def put(ws, r, c, v, fmt=None, bold=False, inp=False, wrap=False):
    x = ws.cell(row=r, column=c, value=v); x.font = BOLD if bold else BF; x.border = BOX
    if fmt: x.number_format = fmt
    if inp: x.fill = INPUT
    if wrap: x.alignment = Alignment(wrap_text=True, vertical="top")
    return x

def table_rows(ws, start, rows, wrap=True):
    for i, row in enumerate(rows):
        for j, v in enumerate(row, 1): put(ws, start + i, j, v, wrap=wrap)

# ======================================================== BUDGET MODEL
def budget():
    wb = Workbook(); ws = wb.active; ws.title = "Leeme"
    title(ws, "EUROAFRICA BRIDGE 2027 · Presupuesto maestro y modelo financiero", "Fundación EuroÁfrica · v1.0 · diciembre 2026 · celdas amarillas = supuestos editables")
    notes = ["Estructura: Parámetros → Presupuesto (costes unitarios × cantidades) → resúmenes por eje y categoría → Mensual → Financiación → Tesorería → Sensibilidad → Coste por resultado.",
             "Todas las cifras se recalculan con fórmulas al modificar costes unitarios, cantidades, tipo de cambio o porcentajes.",
             "Financiación: ninguna fuente está confirmada a fecha de elaboración. Cambie el 'Estado' a 'Confirmada' solo con documento firmado.",
             data.FX_NOTE,
             "Escenarios: P = Piloto (lanzamiento mínimo viable) · S = Estratégico (recomendado) · I = Internacional.",
             "Recalculo frente a la propuesta inicial (~50/110/190 k€): los costes directos coinciden; los totales aumentan por indirectos (7 %), contingencia (5 %) y dirección profesional."]
    for i, n in enumerate(notes): ws.cell(row=4 + i, column=1, value="• " + n).font = BF
    ws.column_dimensions["A"].width = 160
    # Parameters
    pm = wb.create_sheet("Parámetros"); title(pm, "Parámetros")
    params = [("Tipo de cambio (MAD por EUR)", data.FX, "0.00"), ("Costes indirectos (% s/ directos)", data.INDIRECT, PCT),
              ("Contingencia (% s/ directos + indirectos)", data.CONTINGENCY, PCT), ("Fecha del tipo de cambio", "08/12/2026 (planificación)", None),
              ("Beneficiarios únicos · Piloto", sum(data.BENEF["P"].values()), "0"), ("Beneficiarios únicos · Estratégico", sum(data.BENEF["S"].values()), "0"),
              ("Beneficiarios únicos · Internacional", sum(data.BENEF["I"].values()), "0")]
    header(pm, 3, ["Parámetro", "Valor"], widths=[45, 22])
    for i, (k, v, f) in enumerate(params):
        put(pm, 4 + i, 1, k); put(pm, 4 + i, 2, v, f, inp=True)
    FXC, INDC, CONTC = "Parámetros!$B$4", "Parámetros!$B$5", "Parámetros!$B$6"
    # Budget lines
    b = wb.create_sheet("Presupuesto"); title(b, "Presupuesto detallado por línea y escenario (EUR)")
    cols = ["Código", "Bloque", "Eje", "Concepto", "Categoría", "Unidad", "Coste unitario €", "Cant. P", "Cant. S", "Cant. I", "Total P €", "Total S €", "Total I €", "Total S MAD", "Nota"]
    header(b, 3, cols, widths=[7, 24, 11, 50, 13, 12, 12, 8, 8, 8, 12, 12, 12, 14, 40])
    r0 = 4
    for i, ln in enumerate(data.BUDGET):
        r = r0 + i
        for j, v in enumerate([ln[0], ln[1], ln[2], ln[3], ln[9], ln[4]], 1): put(b, r, j, v)
        put(b, r, 7, ln[5], EUR, inp=True)
        for j in range(3): put(b, r, 8 + j, ln[6 + j], "0.0", inp=True)
        for j, q in enumerate("HIJ"): put(b, r, 11 + j, f"=$G{r}*{q}{r}", EUR)
        put(b, r, 14, f"=L{r}*{FXC}", MADF); put(b, r, 15, ln[10], wrap=True)
    rl = r0 + len(data.BUDGET) - 1
    rd = rl + 2
    labels = [("TOTAL COSTES DIRECTOS", lambda c: f"=SUM({c}{r0}:{c}{rl})"),
              ("Costes indirectos", lambda c: f"={c}{rd}*{INDC}"),
              ("Contingencia", lambda c: f"=({c}{rd}+{c}{rd+1})*{CONTC}"),
              ("TOTAL PRESUPUESTO", lambda c: f"={c}{rd}+{c}{rd+1}+{c}{rd+2}")]
    for i, (lab, fn) in enumerate(labels):
        put(b, rd + i, 4, lab, bold=True)
        for c in "KLM": put(b, rd + i, " KLM".index(c) + 10, fn(c), EUR, bold=True)
        put(b, rd + i, 14, f"=L{rd+i}*{FXC}", MADF, bold=True)
    put(b, rd + 4, 4, "TOTAL PRESUPUESTO (MAD)", bold=True)
    for c in "KLM": put(b, rd + 4, " KLM".index(c) + 10, f"={c}{rd+3}*{FXC}", MADF, bold=True)
    for i in range(5):
        for c in range(1, 16): b.cell(row=rd + i, column=c).fill = fill(SAND)
    TOT = {"P": f"Presupuesto!$K${rd+3}", "S": f"Presupuesto!$L${rd+3}", "I": f"Presupuesto!$M${rd+3}"}
    DIR = {"P": f"Presupuesto!$K${rd}", "S": f"Presupuesto!$L${rd}", "I": f"Presupuesto!$M${rd}"}
    rng = lambda col: f"Presupuesto!${col}${r0}:${col}${rl}"
    # By axis
    a = wb.create_sheet("Por eje"); title(a, "Resumen por eje")
    header(a, 3, ["Eje", "Piloto €", "Estratégico €", "Internacional €", "% Estratégico"], widths=[38, 15, 15, 15, 14])
    axes = ["Cyber", "Venture", "Talent", "Transversal"]
    for i, ax in enumerate(axes):
        r = 4 + i; put(a, r, 1, ax)
        for j, col in enumerate("KLM"): put(a, r, 2 + j, f"=SUMIF({rng('C')},$A{r},{rng(col)})", EUR)
        put(a, r, 5, f"=C{r}/C$10", PCT)
    put(a, 8, 1, "Indirectos + contingencia", bold=True)
    for j, col in enumerate("KLM"): put(a, 8, 2 + j, f"=Presupuesto!{col}{rd+1}+Presupuesto!{col}{rd+2}", EUR)
    put(a, 8, 5, "=C8/C$10", PCT)
    put(a, 10, 1, "TOTAL", bold=True)
    for j in range(3): put(a, 10, 2 + j, f"=SUM({L(2+j)}4:{L(2+j)}8)", EUR, bold=True)
    put(a, 11, 1, "Control (debe ser 0)")
    for j, col in enumerate("KLM"): put(a, 11, 2 + j, f"={L(2+j)}10-Presupuesto!{col}{rd+3}", EUR)
    # By category
    cg = wb.create_sheet("Por categoría"); title(cg, "Resumen por categoría de gasto")
    cats = ["Personal", "Viajes", "Logística", "Seguros", "Formación", "Honorarios", "Equipamiento", "Comunicación", "Eventos", "Premios", "Evaluación", "Auditoría", "Jurídico"]
    header(cg, 3, ["Categoría", "Piloto €", "Estratégico €", "Internacional €"], widths=[30, 15, 15, 15])
    for i, c in enumerate(cats):
        r = 4 + i; put(cg, r, 1, c)
        for j, col in enumerate("KLM"): put(cg, r, 2 + j, f"=SUMIF({rng('E')},$A{r},{rng(col)})", EUR)
    r = 4 + len(cats); put(cg, r, 1, "Costes indirectos"); put(cg, r + 1, 1, "Contingencias")
    for j, col in enumerate("KLM"):
        put(cg, r, 2 + j, f"=Presupuesto!{col}{rd+1}", EUR); put(cg, r + 1, 2 + j, f"=Presupuesto!{col}{rd+2}", EUR)
        put(cg, r + 2, 2 + j, f"=SUM({L(2+j)}4:{L(2+j)}{r+1})", EUR, bold=True)
    put(cg, r + 2, 1, "TOTAL", bold=True)
    put(cg, r + 4, 1, "Dirección y coordinación ejecutiva (A1+A2)", bold=True)
    for j, col in enumerate("KLM"): put(cg, r + 4, 2 + j, f"=Presupuesto!{col}{r0}+Presupuesto!{col}{r0+1}", EUR)
    # Monthly (strategic)
    mo = wb.create_sheet("Mensual S"); title(mo, "Presupuesto mensual 2027 · escenario estratégico", "Distribución % editable por línea (amarillo); importes = total S × %")
    months = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"]
    header(mo, 3, ["Código", "Concepto", "Total S €"] + [f"% {m}" for m in months] + ["Σ%"] + [f"{m} €" for m in months],
           widths=[7, 40, 12] + [6.5] * 12 + [6] + [10] * 12)
    def pattern(code):
        if code.startswith("A"): return [1 / 12] * 12
        m = {"B1": [0,0,0,0,0,0,0,0,.5,.5,0,0], "B2": [0,0,0,0,.2,.3,0,0,0,.5,0,0], "B8": [0,0,0,0,0,0,0,0,0,0,.5,.5],
             "C1": [0,0,0,0,0,.5,.5,0,0,0,0,0], "C2": [0,0,0,0,0,0,.25,.15,.3,.3,0,0], "C3": [0,0,0,0,0,0,.3,.1,.3,.3,0,0],
             "C4": [0,0,0,0,0,0,0,1,0,0,0,0], "C5": [0,0,0,0,0,0,0,0,0,1,0,0], "C6": [0,0,0,0,0,0,0,0,1,0,0,0], "C7": [0,0,0,0,0,0,0,0,0,0,1,0],
             "C8": [0,0,0,0,0,0,0,0,0,0,0,1], "D1": [0,0,0,0,0,0,0,0,.35,.4,.25,0], "D2": [0,0,0,0,0,0,0,0,1,0,0,0],
             "D3": [0,0,0,0,0,0,0,0,.35,.4,.25,0], "D4": [0,0,0,0,0,0,0,0,.3,.3,.2,.2], "D5": [0,0,1/3,0,0,0,0,0,0,1/3,1/3,0],
             "D6": [0,0,0,0,0,0,0,0,0,0,1,0], "D7": [0,0,0,0,0,0,0,0,0,.5,.5,0], "E1": [0,.3,.2,.2,0,0,.3,0,0,0,0,0],
             "E2": [.1,.2,.1,.15,.05,.1,.05,0,.05,.1,.1,0], "E3": [0,.2,0,0,0,0,0,0,0,.3,.5,0], "E4": [0,0,0,0,0,0,0,0,0,.2,.8,0],
             "E5": [0,0,0,.25,0,0,.25,0,0,.25,0,.25], "E6": [0,0,0,0,0,0,0,0,0,0,0,1], "E7": [.3,.3,.1,.1,0,.1,0,0,0,.1,0,0]}
        return m.get(code, [0,0,0,0,0,0,0,0,0,1,0,0] if code.startswith("B") else [1 / 12] * 12)
    for i, ln in enumerate(data.BUDGET):
        r = 4 + i; put(mo, r, 1, ln[0]); put(mo, r, 2, ln[3]); put(mo, r, 3, f"=Presupuesto!L{r0+i}", EUR)
        for j, p in enumerate(pattern(ln[0])): put(mo, r, 4 + j, round(p, 4), "0%", inp=True)
        put(mo, r, 16, f"=SUM(D{r}:O{r})", "0%")
        for j in range(12): put(mo, r, 17 + j, f"=$C{r}*{L(4+j)}{r}", EUR)
    rm = 4 + len(data.BUDGET)
    put(mo, rm, 2, "Directos", bold=True); put(mo, rm + 1, 2, "Indirectos + contingencia (prorrata)", bold=True); put(mo, rm + 2, 2, "TOTAL MENSUAL", bold=True)
    put(mo, rm, 3, f"=SUM(C4:C{rm-1})", EUR, bold=True)
    for j in range(12):
        c = L(17 + j)
        put(mo, rm, 17 + j, f"=SUM({c}4:{c}{rm-1})", EUR, bold=True)
        put(mo, rm + 1, 17 + j, f"={c}{rm}*(Presupuesto!$L${rd+1}+Presupuesto!$L${rd+2})/Presupuesto!$L${rd}", EUR)
        put(mo, rm + 2, 17 + j, f"={c}{rm}+{c}{rm+1}", EUR, bold=True)
    MONTHLY_ROW = rm + 2
    # Funding
    fu = wb.create_sheet("Financiación"); title(fu, "Fuentes de financiación por escenario", "Estado: Confirmada / Potencial / Pendiente / En especie · solo 'Confirmada' con documento firmado")
    header(fu, 3, ["Fuente", "Tipo", "Estado", "Piloto €", "Estratégico €", "Internacional €", "Nota"], widths=[52, 18, 30, 14, 14, 14, 40])
    dv = DataValidation(type="list", formula1='"Confirmada,Potencial,Pendiente (aprobación Patronato),Pendiente"', allow_blank=True); fu.add_data_validation(dv)
    for i, f in enumerate(data.FUNDING):
        r = 4 + i; put(fu, r, 1, f[0]); put(fu, r, 2, f[1]); c = put(fu, r, 3, f[2], inp=True); dv.add(c)
        for j in range(3): put(fu, r, 4 + j, f[3 + j], EUR, inp=True)
        put(fu, r, 7, f[6], wrap=True)
    rf = 4 + len(data.FUNDING) - 1; R = rf + 2
    rows = [("Presupuesto total", lambda sc, c: f"={TOT[sc]}"),
            ("Caja potencial (excl. especie)", lambda sc, c: f'=SUMIF($B$4:$B${rf},"<>En especie",{c}4:{c}{rf})'),
            ("Financiación CONFIRMADA", lambda sc, c: f'=SUMIF($C$4:$C${rf},"Confirmada",{c}4:{c}{rf})'),
            ("Financiación POTENCIAL", lambda sc, c: f'=SUMIFS({c}4:{c}{rf},$C$4:$C${rf},"Potencial",$B$4:$B${rf},"<>En especie")'),
            ("Financiación PENDIENTE", lambda sc, c: f'=SUMIF($C$4:$C${rf},"Pendiente*",{c}4:{c}{rf})'),
            ("Aportaciones en especie (no caja)", lambda sc, c: f'=SUMIF($B$4:$B${rf},"En especie",{c}4:{c}{rf})'),
            ("NECESIDAD DE FINANCIACIÓN (total − confirmada)", lambda sc, c: f"={c}{R}-{c}{R+2}"),
            ("DÉFICIT sobre plan potencial (total − caja potencial)", lambda sc, c: f"={c}{R}-{c}{R+1}"),
            ("% cubierto por caja potencial", lambda sc, c: f"={c}{R+1}/{c}{R}")]
    for i, (lab, fn) in enumerate(rows):
        put(fu, R + i, 1, lab, bold=True)
        for j, (sc, c) in enumerate(zip("PSI", "DEF")): put(fu, R + i, 4 + j, fn(sc, c), PCT if "%" in lab else EUR, bold=True)
    fu.conditional_formatting.add(f"D{R+7}:F{R+7}", CellIsRule(operator="greaterThan", formula=["0"], fill=fill("F8D7DA")))
    # Treasury (strategic)
    tr = wb.create_sheet("Tesorería S"); title(tr, "Tesorería mensual 2027 · escenario estratégico", "Calendario de cobros (amarillo) = supuesto de negociación")
    header(tr, 3, ["Concepto"] + months + ["Total"], widths=[46] + [11] * 13)
    inflow = [("Fondos propios EuroÁfrica", 0, [1,0,0,0,0,0,0,0,0,0,0,0]), ("Fundación Tanger Med", 1, [0,0,0,.4,0,0,.4,0,0,0,0,.2]),
              ("Patrocinio empresarial", 2, [0,0,.2,.3,.2,.2,.1,0,0,0,0,0]), ("Cooperación Illes Balears", 3, [0,0,0,0,0,0,.5,0,0,.5,0,0]),
              ("AECID innovación", 4, [0,0,0,0,0,0,0,0,0,.8,0,.2]), ("Erasmus+", 5, [0] * 12)]
    for i, (lab, fi, pat) in enumerate(inflow):
        r = 4 + i; put(tr, r, 1, "Cobro · " + lab)
        for j in range(12): put(tr, r, 2 + j, f"=Financiación!$E${4+fi}*{pat[j]}", EUR, inp=True)
        put(tr, r, 14, f"=SUM(B{r}:M{r})", EUR)
    ri = 4 + len(inflow); put(tr, ri, 1, "TOTAL COBROS", bold=True)
    for j in range(13): put(tr, ri, 2 + j, f"=SUM({L(2+j)}4:{L(2+j)}{ri-1})", EUR, bold=True)
    put(tr, ri + 1, 1, "TOTAL PAGOS (Mensual S)", bold=True)
    for j in range(12): put(tr, ri + 1, 2 + j, f"='Mensual S'!{L(17+j)}{MONTHLY_ROW}", EUR, bold=True)
    put(tr, ri + 1, 14, f"=SUM(B{ri+1}:M{ri+1})", EUR, bold=True)
    put(tr, ri + 2, 1, "Saldo del mes", bold=True); put(tr, ri + 3, 1, "Saldo acumulado", bold=True)
    for j in range(12):
        c = L(2 + j); put(tr, ri + 2, 2 + j, f"={c}{ri}-{c}{ri+1}", EUR)
        put(tr, ri + 3, 2 + j, f"={c}{ri+2}" if j == 0 else f"={L(1+j)}{ri+3}+{c}{ri+2}", EUR, bold=True)
    put(tr, ri + 5, 1, "Necesidad máxima de tesorería (mínimo acumulado)", bold=True); put(tr, ri + 5, 2, f"=MIN(B{ri+3}:M{ri+3})", EUR, bold=True)
    put(tr, ri + 6, 1, "Saldo final (= déficit si negativo)", bold=True); put(tr, ri + 6, 2, f"=M{ri+3}", EUR, bold=True)
    tr.conditional_formatting.add(f"B{ri+3}:M{ri+3}", CellIsRule(operator="lessThan", formula=["0"], fill=fill("F8D7DA")))
    # Sensitivity
    se = wb.create_sheet("Sensibilidad"); title(se, "Análisis de sensibilidad · escenario estratégico", "Variación (amarillo) aplicada a la categoría; efecto incluye indirectos y contingencia")
    header(se, 3, ["Variable", "Variación", "Base categoría €", "Impacto total €", "Nuevo total €", "Δ %"], widths=[46, 12, 16, 16, 16, 10])
    k = f"(1+{INDC})*(1+{CONTC})"
    sens = [("Viajes", .2), ("Personal", .1), ("Honorarios", .15), ("Logística", .2), ("Formación", .1), ("Eventos", .25), ("Viajes", -.2)]
    for i, (cat, v) in enumerate(sens):
        r = 4 + i; put(se, r, 1, f"Coste de {cat.lower()}"); put(se, r, 2, v, "+0%;-0%", inp=True)
        put(se, r, 3, f'=SUMIF({rng("E")},"{cat}",{rng("L")})', EUR); put(se, r, 4, f"=C{r}*B{r}*{k}", EUR)
        put(se, r, 5, f"={TOT['S']}+D{r}", EUR); put(se, r, 6, f"=D{r}/{TOT['S']}", PCT)
    r = 4 + len(sens) + 1
    put(se, r, 1, "Tipo de cambio: MAD se aprecia un % (encarece costes en Marruecos)", bold=True); put(se, r, 2, .05, "+0%;-0%", inp=True)
    put(se, r + 1, 1, "Peso estimado de costes pagados en MAD"); put(se, r + 1, 2, .4, "0%", inp=True)
    put(se, r + 2, 1, "Impacto en EUR"); put(se, r + 2, 4, f"={TOT['S']}*B{r+1}*B{r}", EUR)
    put(se, r + 4, 1, "Escenarios de financiación", bold=True)
    header(se, r + 5, ["Supuesto", "", "Caja disponible €", "Déficit €", "Escenario ejecutable", ""])
    fs = [("Plan potencial completo", f"=Financiación!E{R+1}"), ("Sin Fundación Tanger Med", f"=Financiación!E{R+1}-Financiación!E5"),
          ("Sin AECID ni Baleares", f"=Financiación!E{R+1}-Financiación!E7-Financiación!E8"), ("Patrocinio al 50 %", f"=Financiación!E{R+1}-Financiación!E6*0.5")]
    for i, (lab, f) in enumerate(fs):
        rr = r + 6 + i; put(se, rr, 1, lab); put(se, rr, 3, f, EUR); put(se, rr, 4, f"={TOT['S']}-C{rr}", EUR)
        put(se, rr, 5, f'=IF(C{rr}>={TOT["S"]}*0.6,"Estratégico (Go)",IF(C{rr}>={TOT["P"]}*0.6,"Piloto (Go reducido)","No-Go"))')
    # Cost per result
    cr = wb.create_sheet("Coste por resultado"); title(cr, "Coste por beneficiario y por resultado")
    header(cr, 3, ["Indicador", "Piloto", "Estratégico", "Internacional", "Unidad"], widths=[48, 14, 14, 14, 24])
    res = [("Beneficiarios únicos", [sum(data.BENEF[s].values()) for s in "PSI"], "personas"),
           ("Participantes Talent", [25, 40, 60], "personas"), ("Participantes Cyber", [40, 60, 80], "personas"),
           ("Startups aceleradas", [5, 8, 10], "startups"), ("Prototipos presentados", [4, 6, 8], "prototipos"),
           ("Reuniones B2B cualificadas", [20, 40, 60], "reuniones"), ("Pilotos / LOI", [2, 6, 9], "documentos"),
           ("Ofertas de prácticas", [5, 10, 15], "ofertas")]
    for i, (lab, vals, u) in enumerate(res):
        r = 4 + i; put(cr, r, 1, lab)
        for j, v in enumerate(vals): put(cr, r, 2 + j, v, "0", inp=True)
        put(cr, r, 5, u)
    r = 4 + len(res) + 1; put(cr, r, 1, "COSTE POR …", bold=True)
    for i, (lab, vals, u) in enumerate(res):
        rr = r + 1 + i; put(cr, rr, 1, f"€ por {lab.lower()}")
        for j, sc in enumerate("PSI"): put(cr, rr, 2 + j, f"={TOT[sc]}/{L(2+j)}{4+i}", EUR)
    put(cr, r + len(res) + 2, 1, "Nota: el coste por resultado imputa el presupuesto total a cada resultado; no son costes sumables.")
    # In-kind
    ik = wb.create_sheet("En especie"); title(ik, "Aportaciones en especie previstas (valoración orientativa · escenario estratégico)")
    header(ik, 3, ["Aportación", "Aportante potencial", "Valor €", "Estado"], widths=[46, 40, 14, 16])
    items = [("Espacio bootcamp 48 h", "Socio académico/tecnológico (1337 MED / ENSA)", 4000), ("Aulas Talent Bridge", "Socio territorial / CMC", 4000),
             ("Mentoría pro bono (≈ 150 h)", "Empresas y profesionales", 7500), ("Licencias y cyber range", "Socio tecnológico", 2000),
             ("Espacio Summit", "Socio anfitrión", 2500)]
    for i, (a_, b_, v) in enumerate(items):
        r = 4 + i; put(ik, r, 1, a_); put(ik, r, 2, b_); put(ik, r, 3, v, EUR, inp=True); put(ik, r, 4, "Potencial")
    put(ik, 4 + len(items), 1, "TOTAL", bold=True); put(ik, 4 + len(items), 3, f"=SUM(C4:C{3+len(items)})", EUR, bold=True)
    try:
        ch = wb.create_sheet("Gráfico"); title(ch, "Presupuesto por escenario y eje")
        ch.add_image(XLImage(os.path.join(os.path.dirname(__file__), "img", "budget_axis.png")), "A3")
    except Exception: pass
    p = os.path.join(ROOT, "07_FUNDING_AND_FINANCE", "PRESUPUESTO_MAESTRO_MODELO_FINANCIERO_2027.xlsx"); wb.save(p); return p

# ======================================================== RADAR
def radar():
    wb = Workbook(); ws = wb.active; ws.title = "Radar"
    title(ws, "Radar de financiación y convocatorias · EUROAFRICA BRIDGE", f"Consulta {data.CONSULT} · fechas de fuentes secundarias deben confirmarse en el portal oficial")
    cols = ["Oportunidad", "Organismo", "Convocatoria", "Presupuesto", "Fecha límite", "Países elegibles", "Requisitos jurídicos", "Consorcio", "Cofinanciación",
            "Gastos elegibles", "Adecuación", "Esfuerzo", "Barreras", "Probabilidad", "Enlace oficial", "Próximos pasos", "Decisión"]
    header(ws, 3, cols, widths=[38, 22, 28, 22, 22, 26, 26, 22, 18, 22, 18, 12, 28, 14, 40, 34, 18])
    table_rows(ws, 4, data.RADAR)
    for i in range(len(data.RADAR)): ws.row_dimensions[4 + i].height = 75
    ws.conditional_formatting.add(f"Q4:Q{3+len(data.RADAR)}", FormulaRule(formula=['ISNUMBER(SEARCH("DESCARTADA",Q4))'], fill=fill("F8D7DA")))
    ws.conditional_formatting.add(f"Q4:Q{3+len(data.RADAR)}", FormulaRule(formula=['OR(ISNUMBER(SEARCH("PRIORITARIA",Q4)),ISNUMBER(SEARCH("ANCLA",Q4)))'], fill=fill("D4EDDA")))
    c = wb.create_sheet("Calendario 2027"); title(c, "Calendario de plazos y decisiones")
    header(c, 3, ["Fecha", "Hito", "Responsable", "Estado"], widths=[14, 70, 24, 16])
    cal = [("22/01/2027", "Decisión interna: ¿consorcio para Erasmus+ CB Youth?", "Dirección ejecutiva", "Pendiente"),
           ("02/03/2027", "Erasmus+ CB Youth SMC – cierre (confirmar)", "Dirección ejecutiva", "Condicional"),
           ("09/03/2027", "Erasmus+ KA2 Cooperation Partnerships Youth – cierre (confirmar)", "—", "Descartada 2027"),
           ("31/03/2027", "Go/No-Go 1", "Comité estratégico", "Programado"),
           ("Q2 2027", "AECID acciones de innovación – publicación prevista", "Dirección ejecutiva", "Vigilar"),
           ("12/05/2027", "Erasmus+ CB VET SMC – cierre (confirmar)", "Dirección ejecutiva", "Prioritaria"),
           ("S1 2027", "Convocatorias cooperación Illes Balears / Fons Mallorquí", "Dirección ejecutiva", "Vigilar"),
           ("30/06/2027", "Go/No-Go 2", "Comité estratégico", "Programado")]
    table_rows(c, 4, cal)
    p = os.path.join(ROOT, "07_FUNDING_AND_FINANCE", "RADAR_FINANCIACION_CONVOCATORIAS.xlsx"); wb.save(p); return p

# ======================================================== TIMELINE
def timeline():
    wb = Workbook(); ws = wb.active; ws.title = "WBS"
    title(ws, "Cronograma y plan de ejecución 2027 · Work Breakdown Structure")
    header(ws, 3, ["ID", "Fase / paquete", "Eje", "Inicio", "Fin", "Días", "Responsable", "Entregable / hito", "Línea presupuestaria", "Dependencia", "Estado", "% avance"],
           widths=[6, 24, 12, 12, 12, 7, 22, 56, 12, 12, 12, 9])
    deps = {"1.8": "1.2;1.3", "2.2": "2.1", "2.3": "2.2", "2.4": "2.3;5.1", "2.5": "2.4", "3.2": "3.1", "3.3": "3.2", "3.4": "3.3", "3.5": "3.3",
            "4.2": "4.1", "4.3": "4.2", "4.4": "4.3", "4.5": "4.4", "5.1": "1.8", "5.2": "3.3;4.4", "5.3": "5.2", "5.4": "5.3"}
    dv = DataValidation(type="list", formula1='"No iniciado,En curso,Completado,Bloqueado"'); ws.add_data_validation(dv)
    for i, t in enumerate(data.TASKS):
        r = 4 + i
        vals = [t[0], t[1], t[2], dt.date.fromisoformat(t[3]), dt.date.fromisoformat(t[4]), f"=E{r}-D{r}+1", t[5], t[6], t[7], deps.get(t[0], "—"), "No iniciado", 0]
        for j, v in enumerate(vals, 1):
            c = put(ws, r, j, v, "dd/mm/yyyy" if j in (4, 5) else ("0%" if j == 12 else None), inp=j in (11, 12))
            if j == 11: dv.add(c)
    # Gantt weekly
    g = wb.create_sheet("Gantt"); title(g, "Diagrama de Gantt semanal (dic 2026 – ene 2028)")
    start = dt.date(2026, 12, 14); weeks = [start + dt.timedelta(weeks=w) for w in range(60)]
    put(g, 3, 1, "ID", bold=True); put(g, 3, 2, "Tarea", bold=True)
    g.column_dimensions["A"].width = 6; g.column_dimensions["B"].width = 52
    for w, d in enumerate(weeks):
        c = g.cell(row=3, column=3 + w, value=d); c.number_format = "dd/mm"; c.font = Font(size=7, bold=True, color="FFFFFF"); c.fill = fill(NAVY)
        c.alignment = Alignment(text_rotation=90); g.column_dimensions[L(3 + w)].width = 3
    colmap = {"Transversal": GREY, "Cyber": NAVY, "Venture": BLUE, "Talent": GREEN}
    for i, t in enumerate(data.TASKS):
        r = 4 + i; put(g, r, 1, t[0]); put(g, r, 2, t[6])
        s, e = dt.date.fromisoformat(t[3]), dt.date.fromisoformat(t[4])
        for w, d in enumerate(weeks):
            if d <= e and d + dt.timedelta(days=6) >= s:
                g.cell(row=r, column=3 + w).fill = fill(GOLD if "Go/No-Go" in t[1] else colmap.get(t[2], GREY))
    g.freeze_panes = "C4"
    m = wb.create_sheet("Hitos"); title(m, "Hitos y condiciones")
    header(m, 3, ["Fecha", "Hito", "Condición de aprobación", "Responsable"], widths=[12, 50, 50, 22])
    hitos = [("29/01/2027", "Ronda de 30 días cerrada", "≥ 8 reuniones celebradas", "Presidencia"),
             ("26/02/2027", "MoU con ≥ 1 socio ancla marroquí", "Firma", "Dirección ejecutiva"),
             ("31/03/2027", "Go/No-Go 1", "≥ 60 % del escenario con compromiso escrito", "Comité estratégico"),
             ("09/05/2027", "Cierre convocatoria Venture", "≥ 15 candidaturas válidas", "Coord. Venture"),
             ("30/06/2027", "Go/No-Go 2", "≥ 80 % de financiación firmada", "Comité estratégico"),
             ("15/09/2027", "Go/No-Go 3 (operativo)", "Seguros, espacios y entorno validados", "Dirección ejecutiva"),
             ("22–24/10/2027", "Bootcamp Cyber Bridge", "Plan de seguridad aprobado", "Coord. Cyber"),
             ("25–26/11/2027", "Summit + Demo Day + Awards", "Resultados verificados", "Dirección ejecutiva"),
             ("17/12/2027", "Informe anual de impacto", "Evaluación externa", "Evaluador externo")]
    table_rows(m, 4, hitos)
    p = os.path.join(ROOT, "09_OPERATIONAL_PLANNING", "CRONOGRAMA_PLAN_EJECUCION_2027.xlsx"); wb.save(p); return p

# ======================================================== CRM
def crm():
    wb = Workbook(); ws = wb.active; ws.title = "Entidades"
    title(ws, f"CRM de socios y contactos estratégicos · {len(crm_data.CRM)} entidades", "Los nombres de responsables, correos y teléfonos NO se han inventado: completar solo con datos verificados en fuente oficial")
    cols = ["ID", "Nombre", "País", "Sector", "Categoría", "Responsable institucional pertinente (rol)", "Cargo actualizado / nombre", "Correo profesional público",
            "Teléfono institucional", "Web", "Proyectos relacionados", "Interés potencial", "Valor que aporta", "Beneficio que recibe", "Modalidad propuesta",
            "Capacidad de financiación (evidencia pública)", "Prioridad", "Fuente y fecha de verificación", "Próximo paso", "Estado", "Último contacto", "Notas"]
    header(ws, 3, cols, widths=[6, 38, 7, 20, 20, 32, 26, 24, 18, 30, 36, 28, 28, 26, 22, 24, 9, 22, 30, 16, 12, 24])
    dv = DataValidation(type="list", formula1='"Sin contacto,Contactado,Reunión fijada,En negociación,Carta de adhesión,MoU firmado,Convenio firmado,Declinado"'); ws.add_data_validation(dv)
    for i, e in enumerate(crm_data.CRM):
        r = 4 + i
        vals = [f"C{i+1:03d}", e[0], e[1], e[2], e[3], e[4], "Pendiente de verificación", "Pendiente (no inventar)", "Pendiente (no inventar)", e[5], e[6], e[7], e[8], e[9], e[10],
                "Sin evidencia pública verificada", e[11], f"{e[13]} · {data.CONSULT}", e[12], "Sin contacto", None, ""]
        for j, v in enumerate(vals, 1):
            c = put(ws, r, j, v, wrap=j in (6, 11, 12, 13, 14, 19), inp=j in (7, 8, 9, 20, 21))
            if j == 20: dv.add(c)
    n = 3 + len(crm_data.CRM)
    ws.conditional_formatting.add(f"Q4:Q{n}", CellIsRule(operator="equal", formula=['"A"'], fill=fill("D4EDDA")))
    ws.auto_filter.ref = f"A3:V{n}"
    t = wb.create_sheet("TOP 15"); title(t, "TOP 15 interlocutores prioritarios y estrategia de aproximación")
    header(t, 3, ["#", "Entidad", "País", "A quién contactar", "Qué ofrecer / pedir", "Compromiso concreto a solicitar", "Quién contacta", "Documento a enviar", "Ola / fecha", "Objeción previsible", "Respuesta"],
           widths=[4, 34, 7, 32, 36, 30, 18, 24, 16, 30, 36])
    who = ["Presidente", "Presidente (vía FTM)", "Dirección ejecutiva", "Presidente", "Presidente", "Dirección ejecutiva", "Dirección ejecutiva", "Dirección ejecutiva",
           "Presidente", "Presidente", "Presidente", "Presidente", "Dirección ejecutiva", "Dirección ejecutiva", "Presidente"]
    docs = ["Dossier FR + resumen FR", "Dossier empresas FR", "Resumen FR", "Dossier académico", "Dossier académico", "Resumen FR + plan CB VET", "Resumen FR",
            "Resumen FR", "Convenio específico Talent", "Concept note", "Executive summary EN", "Concept note", "Dossier empresas", "Dossier académico", "Propuesta patrocinio"]
    olas = ["Ola 1 · 21/12–08/01", "Ola 1", "Ola 2 · 04–12/01", "Ola 2", "Ola 2", "Ola 2", "Ola 3 · 07–15/01", "Ola 3", "Ola 1", "Ola 4 · 08–15/01", "Ola 4", "Ola 4", "Ola 4", "Ola 4", "Ola 3"]
    obj = [("Duplicidad con programas propios", "Complementariedad: inserción, internacionalización, movilidad"), ("Prioridad operativa", "Reto anonimizado de bajo esfuerzo; prototipos útiles"),
           ("Saturación de proyectos", "Retos reales y mentores internacionales para estudiantes"), ("Falta de convenio previo", "Carta de adhesión no vinculante"),
           ("Procesos lentos", "Empezar con ENSA y escalar a convenio marco"), ("Encaje institucional", "Candidatura Erasmus+ que financia su internacionalización"),
           ("Competencia con su incubación", "Servicio complementario de acceso a mercado español"), ("Agenda saturada", "Misión inversa con empresas cualificadas"),
           ("Capacidad limitada", "Presupuesto de coordinación local incluido"), ("Sin convocatoria abierta", "Orientación y alineamiento previo"),
           ("Escala pequeña", "Piloto demostrativo para Talent Partnership"), ("Requisitos de registro", "Verificar registro autonómico de ONGD"),
           ("Prioridades propias", "Soft Landing atrae startups al ecosistema balear"), ("Prioridad nacional", "Proyección mediterránea y mentores"),
           ("Coste para socios", "Niveles de patrocinio modulares")]
    for i, r_ in enumerate(TOP15):
        r = 4 + i
        for j, v in enumerate([r_[0], r_[1], r_[2], r_[3], r_[4], r_[5], who[i], docs[i], olas[i], obj[i][0], obj[i][1]], 1): put(t, r, j, v, wrap=True)
    s = wb.create_sheet("Resumen"); title(s, "Resumen por categoría y prioridad")
    cats = sorted(set(e[3] for e in crm_data.CRM))
    header(s, 3, ["Categoría", "Nº entidades", "Prioridad A", "Prioridad B", "Prioridad C"], widths=[28, 14, 12, 12, 12])
    for i, cat in enumerate(cats):
        r = 4 + i; put(s, r, 1, cat); put(s, r, 2, f'=COUNTIF(Entidades!$E$4:$E${n},A{r})')
        for j, pr in enumerate("ABC"): put(s, r, 3 + j, f'=COUNTIFS(Entidades!$E$4:$E${n},$A{r},Entidades!$Q$4:$Q${n},"{pr}")')
    r = 4 + len(cats); put(s, r, 1, "TOTAL", bold=True)
    for j in range(4): put(s, r, 2 + j, f"=SUM({L(2+j)}4:{L(2+j)}{r-1})", bold=True)
    put(s, r + 2, 1, "Por estado", bold=True)
    for i, st in enumerate(["Sin contacto", "Contactado", "Reunión fijada", "En negociación", "Carta de adhesión", "MoU firmado", "Convenio firmado", "Declinado"]):
        put(s, r + 3 + i, 1, st); put(s, r + 3 + i, 2, f'=COUNTIF(Entidades!$T$4:$T${n},A{r+3+i})')
    lg = wb.create_sheet("Registro de interacciones"); title(lg, "Registro de interacciones")
    header(lg, 3, ["Fecha", "ID entidad", "Entidad", "Persona", "Canal", "Resumen", "Acuerdos", "Próximo paso", "Fecha próximo paso", "Responsable"], widths=[12, 10, 30, 24, 14, 40, 30, 30, 14, 18])
    p = os.path.join(ROOT, "10_CRM_AND_STAKEHOLDERS", "CRM_SOCIOS_CONTACTOS_ESTRATEGICOS.xlsx"); wb.save(p); return p

# ======================================================== KPI DASHBOARD
def kpis():
    wb = Workbook(); ws = wb.active; ws.title = "Indicadores"
    title(ws, "Dashboard de indicadores y evaluación · 2027 (escenario estratégico)", "Introducir valores trimestrales en amarillo; % y semáforo se calculan")
    cols = ["Código", "Nivel", "Eje", "Indicador", "Línea de base", "Meta 2027", "Meta numérica", "T1", "T2", "T3", "T4", "Acumulado", "% logro", "Semáforo", "Fuente de verificación", "Responsable", "Periodicidad"]
    header(ws, 3, cols, widths=[7, 18, 11, 46, 14, 12, 10, 8, 8, 8, 8, 11, 9, 11, 30, 20, 14])
    import re
    for i, kp in enumerate(data.KPIS):
        r = 4 + i
        m = re.search(r"[\d,]+", str(kp[5])); num = float(m.group().replace(",", ".")) if m else None
        pct = "%" in str(kp[5])
        vals = [kp[0], kp[1], kp[2], kp[3], kp[4], str(kp[5]), (num / 100 if pct else num) if num is not None else None, None, None, None, None,
                (f"=MAX(H{r}:K{r})" if pct or kp[0] in ("K18", "K19") else f"=SUM(H{r}:K{r})"),
                f'=IFERROR(L{r}/G{r},"")', f'=IF(M{r}="","",IF(M{r}>=1,"Cumplido",IF(M{r}>=0.7,"En curso","Riesgo")))', kp[6], kp[7], kp[8]]
        for j, v in enumerate(vals, 1):
            fmt = "0%" if j == 13 else ("0%" if pct and j in (7, 8, 9, 10, 11, 12) else None)
            put(ws, r, j, v, fmt, inp=j in (8, 9, 10, 11), wrap=j in (4, 15))
    n = 3 + len(data.KPIS)
    ws.conditional_formatting.add(f"N4:N{n}", CellIsRule(operator="equal", formula=['"Cumplido"'], fill=fill("D4EDDA")))
    ws.conditional_formatting.add(f"N4:N{n}", CellIsRule(operator="equal", formula=['"En curso"'], fill=fill("FFF3CD")))
    ws.conditional_formatting.add(f"N4:N{n}", CellIsRule(operator="equal", formula=['"Riesgo"'], fill=fill("F8D7DA")))
    b = wb.create_sheet("Beneficiarios únicos"); title(b, "Registro anti doble cómputo (ID Passport)")
    header(b, 3, ["ID Passport", "Sexo", "País de residencia", "Edad", "Talent", "Cyber", "Venture", "Nº ejes"], widths=[14, 8, 18, 8, 8, 8, 8, 9])
    for r in range(4, 204):
        for j in range(1, 8): b.cell(row=r, column=j).border = BOX
        b.cell(row=r, column=8, value=f'=IF(A{r}="","",COUNTIF(E{r}:G{r},"x"))').border = BOX
    put(b, 3, 10, "Resumen", bold=True)
    summ = [("Beneficiarios únicos", '=COUNTA(A4:A203)'), ("Mujeres", '=COUNTIF(B4:B203,"M")'), ("% mujeres", '=IFERROR(K5/K4,0)'),
            ("Participaciones totales", '=SUM(H4:H203)'), ("Personas en > 1 eje", '=COUNTIF(H4:H203,">1")')]
    for i, (lab, f) in enumerate(summ):
        put(b, 4 + i, 10, lab); put(b, 4 + i, 11, f, "0%" if "%" in lab else "0")
    b.column_dimensions["J"].width = 26
    o = wb.create_sheet("ODS"); title(o, "Contribución a los ODS")
    header(o, 3, ["ODS", "Contribución", "Indicadores vinculados"], widths=[30, 60, 24])
    table_rows(o, 4, [("4 Educación de calidad", "Itinerarios 80–120 h; competencias digitales", "K01, K03, K04"), ("5 Igualdad de género", "≥ 50 % mujeres; Women in Tomorrow's Industries", "K02"),
                      ("8 Trabajo decente", "Prácticas, inserción, contratos de startups", "K05, K06, K15"), ("9 Industria e innovación", "Prototipos de ciberresiliencia", "K10, K11"),
                      ("10 Reducción de desigualdades", "Selección socioeconómica; gastos cubiertos", "K01, K21"), ("17 Alianzas", "Gobernanza bilateral público-privada", "K16, K17, K20")])
    p = os.path.join(ROOT, "12_IMPACT_AND_KPIS", "DASHBOARD_INDICADORES_EVALUACION_2027.xlsx"); wb.save(p); return p

# ======================================================== RISKS
def risks():
    wb = Workbook(); ws = wb.active; ws.title = "Matriz de riesgos"
    title(ws, "Matriz de riesgos · EUROAFRICA BRIDGE 2027", "Puntuación = probabilidad × impacto · ≥ 15 crítico · 8–14 alto · < 8 moderado")
    header(ws, 3, ["ID", "Riesgo", "Categoría", "Probabilidad (1–5)", "Impacto (1–5)", "Puntuación", "Nivel", "Mitigación", "Responsable", "Disparador", "Estado"],
           widths=[6, 44, 18, 12, 11, 11, 11, 60, 20, 34, 12])
    for i, rk in enumerate(data.RISKS):
        r = 4 + i
        vals = [rk[0], rk[1], rk[2], rk[3], rk[4], f"=D{r}*E{r}", f'=IF(F{r}>=15,"Crítico",IF(F{r}>=8,"Alto","Moderado"))', rk[5], rk[6], rk[7], "Abierto"]
        for j, v in enumerate(vals, 1): put(ws, r, j, v, wrap=j in (2, 8, 10), inp=j in (4, 5, 11))
    n = 3 + len(data.RISKS)
    ws.conditional_formatting.add(f"F4:F{n}", ColorScaleRule(start_type="num", start_value=1, start_color="D4EDDA", mid_type="num", mid_value=10, mid_color="FFF3CD", end_type="num", end_value=25, end_color="F8D7DA"))
    ws.conditional_formatting.add(f"G4:G{n}", CellIsRule(operator="equal", formula=['"Crítico"'], fill=fill("F8D7DA"), font=Font(bold=True, color="8B0000")))
    hm = wb.create_sheet("Mapa de calor"); title(hm, "Mapa de calor (cuenta de riesgos por celda)")
    put(hm, 3, 1, "Impacto ↓ / Probabilidad →", bold=True)
    for p_ in range(1, 6): put(hm, 3, 1 + p_, p_, bold=True)
    for imp in range(5, 0, -1):
        r = 4 + (5 - imp); put(hm, r, 1, imp, bold=True)
        for p_ in range(1, 6): put(hm, r, 1 + p_, f"=COUNTIFS('Matriz de riesgos'!$D$4:$D${n},{p_},'Matriz de riesgos'!$E$4:$E${n},{imp})")
    hm.conditional_formatting.add("B4:F8", ColorScaleRule(start_type="num", start_value=0, start_color="FFFFFF", end_type="max", end_color="F4A6A6"))
    hm.column_dimensions["A"].width = 26
    p = os.path.join(ROOT, "09_OPERATIONAL_PLANNING", "MATRIZ_RIESGOS_2027.xlsx"); wb.save(p); return p

# ======================================================== RACI
def raci():
    wb = Workbook(); ws = wb.active; ws.title = "RACI"
    title(ws, "Matriz RACI y responsabilidades", "R = Responsable · A = Aprueba · C = Consultado · I = Informado")
    roles = ["Patronato EuroÁfrica", "Comité Estratégico", "Dirección Ejecutiva", "Coord. Tánger-Tetuán", "Comité téc. Cyber", "Comité téc. Venture", "Comité téc. Talent", "Comité Financiero", "Socio territorial (FTM)", "Socios académicos", "Empresas", "Evaluador externo"]
    header(ws, 3, ["Actividad"] + roles, widths=[46] + [12] * len(roles))
    acts = [("Aprobar programa y escenario", "A,R,C,I,I,I,I,C,C,I,I,I"), ("Go/No-Go", "I,A,R,C,C,C,C,C,C,I,I,I"),
            ("Firmar convenios", "A,C,R,I,I,I,I,I,R,R,R,I"), ("Contratar dirección ejecutiva", "A,I,I,I,I,I,I,C,I,I,I,I"),
            ("Presupuesto anual", "A,R,R,C,C,C,C,C,C,I,I,I"), ("Captación de financiación", "I,C,R,C,I,I,I,C,C,C,C,I"),
            ("Diseño bootcamp y retos", "I,I,A,C,R,I,I,I,C,C,C,I"), ("Seguridad del cyber range", "I,I,A,C,R,I,I,I,I,C,C,I"),
            ("Selección participantes Cyber", "I,I,A,C,R,I,I,I,C,C,I,I"), ("Convocatoria y selección startups", "I,I,A,C,I,R,I,I,C,I,C,I"),
            ("Passport to Market y Soft Landing", "I,I,A,C,I,R,I,I,I,I,C,I"), ("Diagnóstico territorial Talent", "I,I,A,R,I,I,R,I,C,C,C,I"),
            ("Selección beneficiarios Talent", "I,I,A,R,I,I,R,I,C,I,I,I"), ("Movilidad y visados", "I,I,A,R,I,I,R,I,C,C,I,I"),
            ("Prácticas", "I,I,A,R,I,I,R,I,C,I,R,I"), ("Comunicación y uso de marcas", "I,C,A,C,I,I,I,I,C,C,C,I"),
            ("Protección de datos", "I,I,A,R,C,C,C,I,C,C,I,I"), ("Contabilidad y tesorería", "I,I,R,C,I,I,I,A,I,I,I,I"),
            ("Contratación de proveedores", "I,I,A,R,C,C,C,C,I,I,I,I"), ("Informe trimestral", "I,I,A,C,C,C,C,C,I,I,I,R"),
            ("Informe anual de impacto", "I,A,R,C,C,C,C,C,C,C,I,R"), ("Auditoría", "I,I,C,I,I,I,I,A,I,I,I,I"),
            ("Summit y Awards", "I,A,R,R,C,C,C,I,C,C,C,I")]
    colors = {"R": "D4EDDA", "A": "CFE2FF", "C": "FFF3CD", "I": "F2F2F2"}
    for i, (a, s) in enumerate(acts):
        r = 4 + i; put(ws, r, 1, a)
        for j, v in enumerate(s.split(",")):
            c = put(ws, r, 2 + j, v); c.alignment = Alignment(horizontal="center"); c.fill = fill(colors[v[0]])
    ws.row_dimensions[3].height = 45
    for j in range(2, 2 + len(roles)): ws.cell(row=3, column=j).alignment = Alignment(wrap_text=True, horizontal="center", vertical="center")
    p = os.path.join(ROOT, "09_OPERATIONAL_PLANNING", "MATRIZ_RACI_RESPONSABILIDADES.xlsx"); wb.save(p); return p

# ======================================================== 90 DAYS
PLAN90 = [
 (1, "04/01–08/01", "Acuerdo de Patronato (programa, escenario, aportación propia, contratación de dirección); verificación de nombres y cargos del TOP 15", "Presidencia", "Master Project; acta", "Patronato extraordinario", "Acta firmada"),
 (2, "11/01–15/01", "Reunión FTM (objetivo); llamadas ENSA, 1337 MED, UAE; reunión ACT Tetuán; decisión de consorcio Erasmus+ CB Youth", "Presidencia + DE", "Dossier FR, presentación FR", "FTM, ACT, ENSA", "Interlocutor FTM designado"),
 (3, "18/01–22/01", "Grupo de trabajo FTM (si procede); reuniones OFPPT/CMC; búsqueda de centro FP balear; decisión CB Youth (22/01)", "DE", "Plan CB VET", "OFPPT, CMC", "Decisión CB Youth documentada"),
 (4, "25/01–29/01", "Reuniones Technopark, CRI, Cámara Española Tánger; primera ola a 10 empresas; cierre ronda 30 días", "DE", "Dossier empresas", "Technopark, CRI, Cámara", "≥ 8 reuniones celebradas"),
 (5, "01/02–05/02", "Borrador de MoU con FTM/ACT; solicitud de registro de marca; reuniones AECID OTC y Govern Balear", "DE + abogado", "MoU, búsqueda anterioridades", "AECID, Govern", "Borrador MoU enviado"),
 (6, "08/02–12/02", "Contrato de dirección ejecutiva (conforme Ley 50/2002); cuenta y contabilidad separada; reunión ParcBit e INCIBE", "Patronato + gestoría", "Contrato, consulta Protectorado si procede", "ParcBit, INCIBE", "Contrato firmado o autorización solicitada"),
 (7, "15/02–19/02", "Segunda ola de empresas; propuesta de patrocinio; preparación de microsite y identidad", "DE + comunicación", "Propuesta de patrocinio", "Empresas (10)", "≥ 2 cartas de compromiso"),
 (8, "22/02–26/02", "Firma MoU con ≥ 1 socio ancla; presentación pública del programa (si MoU firmado)", "Presidencia", "MoU final, nota de prensa", "Socio ancla", "MoU firmado"),
 (9, "01/03–05/03", "Envío candidatura CB Youth (solo si Go en semana 3); cartas de adhesión académicas; borrador convenio marco", "DE", "Convenio marco", "UAE, ENSA, 1337", "≥ 2 cartas de adhesión"),
 (10, "08/03–12/03", "Lanzamiento Women in Tomorrow's Industries (8 de marzo); preparación candidatura CB VET; contactos Delegación UE", "DE + comunicación", "Concepto WiTI", "Delegación UE, OFPPT", "Socio FP europeo identificado"),
 (11, "15/03–19/03", "Negociación aportaciones (FTM, patrocinadores); diseño bases Venture y Talent; contratación coordinación Tánger-Tetuán", "DE", "Bases, perfil de puesto", "FTM, empresas", "Ofertas de cofinanciación por escrito"),
 (12, "22/03–26/03", "Consolidación de compromisos; actualización del modelo financiero; preparación Go/No-Go", "DE + Comité financiero", "Informe Go/No-Go", "Comité financiero", "% de escenario cubierto calculado"),
 (13, "29/03–02/04", "Go/No-Go 1 (31/03): decisión de escenario; informe trimestral T1; comunicación a socios", "Comité estratégico", "Informe T1, acta Go/No-Go", "Comité estratégico", "Escenario aprobado"),
]

def plan90():
    wb = Workbook(); ws = wb.active; ws.title = "Plan 90 días"
    title(ws, "Plan operativo de los primeros 90 días · 04/01/2027 – 02/04/2027")
    header(ws, 3, ["Semana", "Fechas", "Tareas", "Responsable propuesto", "Documentos necesarios", "Reuniones prioritarias", "Condición de aprobación / salida", "Estado"],
           widths=[8, 14, 70, 22, 30, 26, 32, 14])
    for i, row in enumerate(PLAN90):
        for j, v in enumerate(list(row) + ["Pendiente"], 1): put(ws, 4 + i, j, v, wrap=True, inp=j == 8)
        ws.row_dimensions[4 + i].height = 48
    p = os.path.join(ROOT, "14_FIRST_90_DAYS", "PLAN_OPERATIVO_PRIMEROS_90_DIAS.xlsx"); wb.save(p)
    from lib_docx import Doc
    d = Doc("Plan operativo de los primeros 90 días", "04/01/2027 – 02/04/2027", audience="Presidencia y Dirección Ejecutiva", landscape=True)
    d.md("# Plan semanal\n| Sem. | Fechas | Tareas | Responsable | Documentos | Reuniones | Condición de salida |\n|---|---|---|---|---|---|---|\n" +
         "\n".join("| " + " | ".join(str(x) for x in r) + " |" for r in PLAN90) +
         "\n# Condiciones de aprobación del Go/No-Go 1 (31/03/2027)\n- Escenario estratégico: ≥ 60 % de su presupuesto con compromiso escrito y ≥ 1 MoU con socio ancla marroquí.\n- Piloto: ≥ 60 % del presupuesto piloto y socio operativo local (ACT u otro) con convenio específico.\n- En otro caso: No-Go, comunicación transparente a socios y preparación de 2028.")
    d.save(os.path.join(ROOT, "14_FIRST_90_DAYS", "PLAN_OPERATIVO_PRIMEROS_90_DIAS.docx"))
    return p

# ======================================================== OSINT + REGISTER
def osint():
    wb = Workbook(); ws = wb.active; ws.title = "Fuentes"
    title(ws, "Registro de fuentes OSINT", f"Fecha de consulta: {data.CONSULT}")
    header(ws, 3, ["Fuente", "Enlace", "Dato utilizado", "Fecha de consulta", "Tipo"], widths=[48, 70, 46, 14, 16])
    for i, s in enumerate(data.SOURCES):
        tipo = "Secundaria" if any(x in s[1] for x in ("euacc", "exchangerate", "ofx", "telquel", "medias24")) else "Oficial/primaria"
        for j, v in enumerate([s[0], s[1], s[2], s[3], tipo], 1):
            c = put(ws, 4 + i, j, v, wrap=True)
            if j == 2: c.hyperlink = v; c.font = Font(color=BLUE, underline="single", size=10)
    b = wb.create_sheet("Benchmarking"); title(b, "Benchmarking de 12 iniciativas comparables")
    header(b, 3, ["Iniciativa", "País/región", "Modelo", "Financiación", "Gobernanza", "Resultados (fuente)", "Lecciones / errores", "Adaptación a EUROAFRICA BRIDGE", "Fuente"],
           widths=[30, 18, 36, 22, 20, 40, 32, 40, 40])
    table_rows(b, 4, data.BENCH)
    h = wb.create_sheet("Hipótesis y decisiones"); title(h, "Registro de hipótesis, decisiones y cuestiones pendientes")
    header(h, 3, ["ID", "Descripción", "Tipo", "Acción / validación", "Estado"], widths=[7, 80, 26, 46, 14])
    for i, x in enumerate(data.HYPOTHESES):
        for j, v in enumerate(list(x) + ["Abierta"], 1): put(h, 4 + i, j, v, wrap=True)
    g = wb.create_sheet("Lagunas de investigación"); title(g, "Lagunas OSINT y tareas pendientes")
    header(g, 3, ["Tema", "Situación", "Tarea"], widths=[40, 50, 50])
    table_rows(g, 4, [("Nombres y cargos actuales de responsables", "No verificados nominalmente (salvo DG MITC)", "Verificar en webs oficiales/LinkedIn antes de cada envío"),
                      ("Oferta de ciberseguridad de ENSA Tánger", "No localizada en fuentes consultadas", "Consultar web de la escuela y preguntar en reunión"),
                      ("Fuentes en árabe", "Sin documentos institucionales en árabe que modifiquen conclusiones", "Revisión por persona arabófona del equipo"),
                      ("Bases 2027 de convocatorias baleares", "No verificadas", "Revisar BOIB y web del Govern en enero"),
                      ("Registro ONGD de EuroÁfrica en AECID", "No verificado", "Consulta en sede electrónica AECID"),
                      ("Ciclo presupuestario de la Fundación Tanger Med", "Desconocido", "Preguntar en primera reunión"),
                      ("Datos de Flat6Labs, EBRD Star Venture, Tres Culturas", "Sin verificar en esta sesión", "Confirmar en fuentes oficiales antes de citar cifras"),
                      ("Programa InnerG (empleos verdes, Tánger)", "Solo titular verificado", "Leer artículo y contactar promotores")])
    p = os.path.join(ROOT, "13_OSINT_AND_SOURCES", "REGISTRO_OSINT_FUENTES_BENCHMARKING.xlsx"); wb.save(p)
    import shutil; shutil.copy(p, os.path.join(ROOT, "00_READ_ME", "REGISTRO_HIPOTESIS_DECISIONES_FUENTES.xlsx"))
    return p

if __name__ == "__main__":
    for f in (budget, radar, timeline, crm, kpis, risks, raci, plan90, osint): print(f())
