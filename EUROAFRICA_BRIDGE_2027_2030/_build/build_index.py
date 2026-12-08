# -*- coding: utf-8 -*-
"""Índice maestro (xlsx con hipervínculos relativos) + README.md."""
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = "Dirección / Patronato"
META = {  # nombre base -> (n.º entregable, descripción, destinatario, finalidad)
 "EUROAFRICA_BRIDGE_MASTER_PROJECT_2027-2030_ES": ("1", "Proyecto maestro (39 p.)", D, "Documento de referencia y aprobación"),
 "EXECUTIVE_SUMMARY_ES": ("2", "Resumen ejecutivo ES", "Instituciones ES", "Presentación breve"),
 "EXECUTIVE_SUMMARY_FR": ("3", "Résumé exécutif FR", "Instituciones MA", "Presentación breve"),
 "EXECUTIVE_SUMMARY_EN": ("4", "Executive summary EN", "Financiadores internacionales", "Presentación breve"),
 "CONCEPT_NOTE_ES": ("5", "Nota conceptual (1 p.)", "Financiadores / socios", "Primer contacto"),
 "ONE_PAGE_STRATEGIC_BRIEF_ES": ("6", "Brief estratégico de una página", D, "Decisión rápida"),
 "DOSSIER_ALLIANCE_FONDATION_TANGER_MED_FR": ("7", "Dossier alianza Fundación Tanger Med (3 modalidades)", "Fondation Tanger Med", "Negociación socio ancla"),
 "A_PRESENTACION_INSTITUCIONAL_PRINCIPAL_ES": ("8", "Presentación institucional principal (versión A autoridades)", "Autoridades ES/MA", "Reunión institucional"),
 "B_PRESENTATION_FONDATION_TANGER_MED_FR": ("9", "Presentación Tanger Med (versión B)", "Fondation Tanger Med", "Primera reunión"),
 "C_PRESENTACION_COMERCIAL_EMPRESAS_ES": ("10", "Presentación empresas (versión C)", "Empresas / patrocinadores", "Captación patrocinio"),
 "E_PRESENTATION_INTERNATIONAL_FUNDERS_EN": ("11", "Presentación financiadores (versión E)", "UE / AECID / fundaciones", "Alineación y cofinanciación"),
 "PRESENTACION_EJECUTIVA_5_DIAPOSITIVAS_ES": ("12", "Presentación ejecutiva 5 diapositivas", "Cualquier interlocutor", "Reunión de 10 min"),
 "D_PRESENTACION_UNIVERSIDADES_CENTROS_ES": ("12b", "Presentación academia (versión D)", "Universidades / centros", "Adhesión académica"),
 "PRESUPUESTO_MAESTRO_MODELO_FINANCIERO_2027": ("13-15", "Presupuesto, modelo financiero, tesorería, sensibilidad, coste por resultado", D, "Decisión de escenario; recalculable"),
 "RADAR_FINANCIACION_CONVOCATORIAS": ("16", "Radar de convocatorias y calendario 2027", D, "Planificar solicitudes"),
 "CRM_SOCIOS_CONTACTOS_ESTRATEGICOS": ("17", "CRM 70 entidades + TOP 15", D, "Gestión de relaciones"),
 "CRONOGRAMA_PLAN_EJECUCION_2027": ("18", "WBS, Gantt semanal, hitos, Go/No-Go", "Dirección ejecutiva", "Ejecución"),
 "MATRIZ_RIESGOS_2027": ("19", "Matriz de riesgos R01–R15", D, "Control de riesgos"),
 "MATRIZ_RACI_RESPONSABILIDADES": ("20", "Matriz RACI", "Comités", "Responsabilidades"),
 "MANUAL_EJECUCION_TRES_EJES_ES": ("21", "Manual operativo Cyber/Venture/Talent", "Equipo", "Ejecución"),
 "DASHBOARD_INDICADORES_EVALUACION_2027": ("22", "Cuadro de indicadores, beneficiarios únicos, ODS", "Equipo / evaluador", "Seguimiento"),
 "MODELOS_INFORME_TRIMESTRAL_Y_ANUAL_ES": ("23", "Modelos de informe trimestral y anual", "Financiadores", "Rendición de cuentas"),
 "CARTAS_INSTITUCIONALES_PERSONALIZADAS": ("24", "Cartas institucionales personalizadas", "TOP 15", "BORRADOR · no enviar sin autorización"),
 "CORREOS_Y_MENSAJES_CONTACTO": ("25", "Correos E01–E11 (FR/ES/EN)", "TOP 15", "BORRADOR · no enviar sin autorización"),
 "DOSSIER_PRENSA_ES": ("26", "Dossier de prensa", "Medios", "Uso tras confirmar socios"),
 "GUION_10MIN_Y_ELEVATOR_PITCH_90S_ES": ("27", "Guion 10 min + pitch 90 s", "Presidencia", "Discurso"),
 "FAQ_ARGUMENTARIO_NEGOCIACION_ES": ("28", "FAQ y argumentario", "Equipo negociador", "Objeciones"),
 "ESTRATEGIA_COMUNICACION_SUMMIT_AWARDS_2027_ES": ("29", "Comunicación, Summit y Awards", "Comunicación", "Plan"),
 "PLAN_OPERATIVO_PRIMEROS_90_DIAS": ("30", "Plan de los primeros 90 días", "Dirección ejecutiva", "Arranque"),
 "HOJA_RUTA_NEGOCIACION_30_DIAS_ES": ("31", "Hoja de ruta de negociación 30 días", "Presidencia", "Negociación"),
 "PRIMERA_REUNION_FUNDACION_TANGER_MED_PREPARADA": ("32", "Primera reunión Tanger Med preparada", "Presidencia", "Reunión"),
 "REGISTRO_OSINT_FUENTES_BENCHMARKING": ("33", "Fuentes, benchmarking, hipótesis, lagunas", D, "Trazabilidad"),
 "REGISTRO_HIPOTESIS_DECISIONES_FUENTES": ("33b", "Registro hipótesis/decisiones/fuentes (copia)", D, "Trazabilidad"),
 "DOSSIER_EMPRESAS_PATROCINADORES_ES": ("C1", "Dossier empresas y patrocinadores", "Empresas", "Captación"),
 "PROPUESTA_PATROCINIO_2027_ES": ("C2", "Propuesta de patrocinio 2027", "Empresas", "Captación"),
 "DOSSIER_ACADEMICO_TECNOLOGICO_ES": ("C3", "Dossier académico y tecnológico", "Universidades", "Adhesión"),
}
LEGAL = "Borrador jurídico — revisión obligatoria antes de firmar"

def rows():
    out = []
    for dp, _, fs in sorted(os.walk(ROOT)):
        rel = os.path.relpath(dp, ROOT)
        if rel.startswith("_build") or "brand" in rel or rel == ".": continue
        for f in sorted(fs):
            base, ext = os.path.splitext(f)
            m = META.get(base) or (("L" + base[:2]) if rel.startswith("08") else "", base.replace("_", " ").title(), "Socios / jurídico" if rel.startswith("08") else "", LEGAL if rel.startswith("08") else "")
            out.append((rel, f, ext[1:].upper()) + tuple(m))
    return out

def main():
    R = rows(); wb = Workbook(); ws = wb.active; ws.title = "Índice"
    ws.append(["EUROAFRICA BRIDGE 2027–2030 · Índice maestro de entregables (08/12/2026)"]); ws["A1"].font = Font(bold=True, size=14, color="0E2A47")
    ws.append(["Clic en el nombre para abrir. Nada se ha enviado; ningún socio está confirmado."]); ws.append([])
    h = ["Carpeta", "Archivo", "Formato", "N.º", "Descripción", "Destinatario", "Finalidad / estado"]; ws.append(h)
    for c in ws[4]: c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="0E2A47")
    for r in R:
        ws.append(list(r)); c = ws.cell(ws.max_row, 2); c.hyperlink = "../" + r[0] + "/" + r[1]; c.font = Font(color="2B63C6", underline="single")
    for col, w in zip("ABCDEFG", (30, 52, 8, 7, 55, 26, 40)): ws.column_dimensions[col].width = w
    for row in ws.iter_rows(min_row=5):
        for c in row: c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.freeze_panes = "A5"; ws.auto_filter.ref = f"A4:G{ws.max_row}"
    wb.save(os.path.join(ROOT, "00_READ_ME", "INDICE_MAESTRO.xlsx"))

    md = ["# EUROAFRICA BRIDGE 2027–2030 — Índice maestro", "",
          "Fundación EuroÁfrica · documentación de trabajo · 08/12/2026", "",
          "> **Estado:** ningún socio, compromiso ni financiación está confirmado. Correos y cartas son borradores **no enviados**. Documentos jurídicos: borradores sujetos a revisión legal.", "",
          "Etiquetas usadas: [[HECHO]] verificado · [[HIPÓTESIS]] · [[PROPUESTA]] · [[OBJETIVO]] · [[PENDIENTE]] · [[DECISIÓN]] · [[REVISIÓN LEGAL]].", "",
          "Tipo de cambio de planificación: 1 EUR = 10,90 MAD (BAM 10,95 a 20/11/2026; OFX 10,87 a 03/12/2026). Recalculable en `07_.../PRESUPUESTO_MAESTRO...xlsx` → Parámetros!B4.", "",
          "Regenerar todo: `cd _build && python build_master.py && python build_docs.py && python build_legal.py && python build_comms.py && python build_xlsx.py && python build_pptx.py && python build_index.py` (requiere python-docx, python-pptx, openpyxl, matplotlib, LibreOffice).", "",
          "| Carpeta | Archivo | N.º | Descripción | Destinatario | Finalidad / estado |", "|---|---|---|---|---|---|"]
    for r in R: md.append(f"| {r[0]} | [{r[1]}](../{r[0]}/{r[1]}) | {r[3]} | {r[4]} | {r[5]} | {r[6]} |")
    open(os.path.join(ROOT, "00_READ_ME", "README.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    print(len(R), "archivos indexados")

if __name__ == "__main__": main()
