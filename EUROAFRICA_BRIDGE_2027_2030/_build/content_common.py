# -*- coding: utf-8 -*-
"""Shared narrative blocks reused across documents (keeps wording consistent)."""
import data

T = data.budget_totals(); AX = data.axis_totals()

def eur(x): return f"{x:,.0f} €".replace(",", ".")
def k(x): return f"{x/1000:,.0f} k€".replace(",", ".")
def mad(x): return f"{x*data.FX:,.0f} MAD".replace(",", ".")

TAGLINE = "Transformar el Estrecho de Gibraltar de un corredor de mercancías en un corredor de talento, conocimiento, innovación y prosperidad compartida."
TAGLINE_FR = "Transformer le Détroit de Gibraltar d'un corridor de marchandises en un corridor de talents, de savoir, d'innovation et de prospérité partagée."
TAGLINE_EN = "Turning the Strait of Gibraltar from a corridor of goods into a corridor of talent, knowledge, innovation and shared prosperity."

MISSION = ("Conectar talento, empresas, startups e instituciones de España y Marruecos mediante programas aplicados de ciberresiliencia, "
           "aceleración empresarial y empleabilidad que generen resultados verificables a ambos lados del Estrecho.")
VISION = ("En 2030, EUROAFRICA BRIDGE es la plataforma de referencia del Mediterráneo occidental para convertir la proximidad geográfica "
          "en oportunidades medibles de empleo, negocio e innovación compartida.")

OBJECTIVES = [
 ("OG", "Objetivo general", "Crear un mecanismo estable y medible de cooperación económica, tecnológica y humana entre España y Marruecos, con base en la región Tánger-Tetuán-Alhucemas y en Baleares."),
 ("OE1", "Cyber Bridge", "Formar equipos binacionales capaces de resolver retos reales de ciberresiliencia de pymes logísticas e industriales en entornos seguros, y transferir los mejores prototipos."),
 ("OE2", "Venture Bridge", "Generar oportunidades comerciales verificables (reuniones cualificadas, pilotos, contratos) para startups tecnológicas en el mercado del otro país."),
 ("OE3", "Talent Bridge", "Mejorar la empleabilidad de jóvenes —con prioridad para mujeres— mediante itinerarios de 80–120 h conectados con empresas, mentoría y movilidad."),
 ("OE4", "Plataforma", "Consolidar una alianza plurianual 2027–2030, con gobernanza bilateral, financiación diversificada y un sistema de impacto auditable."),
]

DIFFERENTIATORS = [
 "**Resultados antes que eventos**: cada actividad se mide por reuniones cualificadas, pilotos, prácticas o contratos, no por asistencia.",
 "**Bidireccionalidad real**: startups marroquíes a España y empresas españolas a Marruecos, con el mismo método (Passport to Market).",
 "**Tres ejes, un solo itinerario**: el talento formado alimenta los equipos del bootcamp y las plantillas de las startups.",
 "**Ancla territorial**: diseño complementario con el ecosistema existente de Tánger-Tetuán (1337 MED, Cité des Métiers, Technopark), sin duplicarlo.",
 "**Doble base insular-continental**: Baleares como laboratorio de soft landing y turismo-tecnología, Tánger como hub industrial y logístico.",
 "**Escalabilidad modular**: tres escenarios presupuestarios y decisiones Go/No-Go que impiden comprometer recursos sin respaldo.",
]

TAGS_LEGEND = ("[[HECHO]] dato verificado con fuente citada · [[HIPÓTESIS]] supuesto de trabajo a validar · [[PROPUESTA]] diseño recomendado · "
               "[[OBJETIVO]] meta medible · [[PENDIENTE]] decisión o verificación abierta · [[REVISIÓN LEGAL]] requiere abogado antes de firmar")

def budget_summary_table():
    rows = [["Escenario", "Coste directo", "Indirectos (7 %)", "Contingencia (5 %)", "TOTAL EUR", "TOTAL MAD*", "Beneficiarios únicos", "€/beneficiario"]]
    for sc, name in (("P", "Piloto"), ("S", "Estratégico"), ("I", "Internacional")):
        t = T[sc]; b = sum(data.BENEF[sc].values())
        rows.append([name, eur(t["direct"]), eur(t["indirect"]), eur(t["contingency"]), "**" + eur(t["total"]) + "**", mad(t["total"]), str(b), eur(t["total"] / b)])
    return rows

def axis_table():
    rows = [["Eje / bloque", "Piloto", "Estratégico", "Internacional"]]
    names = {"Transversal": "Dirección, coordinación y transversales", "Cyber": "Eje 1 · Cyber Bridge", "Venture": "Eje 2 · Venture Bridge", "Talent": "Eje 3 · Talent Bridge"}
    for a in ["Cyber", "Venture", "Talent", "Transversal"]:
        rows.append([names[a]] + [eur(AX[a][s]) for s in "PSI"])
    rows.append(["Indirectos + contingencia"] + [eur(T[s]["indirect"] + T[s]["contingency"]) for s in "PSI"])
    rows.append(["**TOTAL**"] + ["**" + eur(T[s]["total"]) + "**" for s in "PSI"])
    return rows

def funding_table():
    rows = [["Fuente", "Estado", "Piloto", "Estratégico", "Internacional"]]
    for f in data.FUNDING:
        rows.append([f[0], f[2], eur(f[3]), eur(f[4]), eur(f[5])])
    cash = [sum(f[3 + i] for f in data.FUNDING if f[1] != "En especie") for i in range(3)]
    rows.append(["**Total caja potencial**", "", *["**" + eur(c) + "**" for c in cash]])
    rows.append(["**Financiación confirmada**", "Confirmada", "**0 €**", "**0 €**", "**0 €**"])
    rows.append(["**Déficit sobre plan potencial**", "", *[eur(T[s]["total"] - c) for s, c in zip("PSI", cash)]])
    return rows

TOP15 = [
 ("1", "Fundación Tanger Med", "MA", "Dirección General", "Socio estratégico y cofinanciador (modalidad 2) con opción a fundador (3)", "Reunión exploratoria + aceptación de grupo de trabajo conjunto"),
 ("2", "Tanger Med SA (TMSA) – RSE / Capital Humano", "MA", "Dirección de RSE o RR. HH.", "Retos logísticos para Cyber Bridge; prácticas; mentores", "2 retos y 3 mentores"),
 ("3", "1337 MED (UM6P – Tanger Med)", "MA", "Dirección del campus", "Socio académico-tecnológico; sede del bootcamp", "Cesión de espacio y difusión a estudiantes"),
 ("4", "ENSA Tánger (Univ. Abdelmalek Essaâdi)", "MA", "Dirección + responsable de informática/ciberseguridad", "Rigor académico, equipos, evaluación", "Carta de adhesión + 20 estudiantes"),
 ("5", "Université Abdelmalek Essaâdi", "MA", "Presidencia / Relaciones internacionales", "Convenio marco académico; certificación conjunta", "Convenio marco"),
 ("6", "OFPPT – Cité des Métiers et des Compétences TTA", "MA", "Dirección regional", "Talent Bridge y candidatura Erasmus+ CB VET", "Socio de la candidatura (12/05/2027)"),
 ("7", "Technopark Tanger (MITC)", "MA", "Dirección del sitio; DG MITC: Lamiae Benmakhlouf (según Medias24, 04/2026)", "Fuente de startups y anfitrión de misión inversa", "Difusión de la convocatoria y 3 startups"),
 ("8", "Centre Régional d'Investissement TTA", "MA", "Dirección", "Aterrizaje de empresas españolas en Marruecos", "Agenda para la misión inversa"),
 ("9", "Association of Cooperation Tetouan (ACT)", "MA", "Presidencia (convenio con EuroÁfrica de 21/01/2025)", "Socio operativo local ya vinculado", "Convenio específico Talent Bridge"),
 ("10", "AECID – Oficina Técnica de Cooperación en Marruecos", "ES", "Coordinación general", "Alineamiento con cooperación española; financiación", "Reunión informativa y orientación a convocatorias"),
 ("11", "Delegación de la Unión Europea en Marruecos", "UE", "Sección de cooperación (juventud, empleo, digital)", "Encaje Talent Partnership / Global Gateway", "Reunión técnica"),
 ("12", "Govern de les Illes Balears – Cooperación", "ES", "Dirección General competente en cooperación", "Cofinanciación y anclaje balear", "Orientación a convocatoria 2027"),
 ("13", "ParcBit / Fundació BIT (Baleares)", "ES", "Dirección", "Soft Landing y red de empresas tecnológicas", "Anfitrión del Soft Landing"),
 ("14", "INCIBE", "ES", "Relaciones institucionales / programas de talento", "Mentores, contenidos y reconocimiento", "2 mentores + aval técnico"),
 ("15", "Cámara Española de Comercio en Tánger", "ES/MA", "Presidencia / Gerencia", "Empresas españolas implantadas; patrocinio", "Difusión a socios + 2 patrocinadores"),
]
