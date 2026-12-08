# -*- coding: utf-8 -*-
import os, subprocess, data
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from content_common import *

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "img")
LOGO = os.path.join(ROOT, "00_READ_ME", "brand", "logo-euroafrica.jpg")
C = {k: RGBColor.from_string(v) for k, v in dict(navy="0E2A47", blue="2B63C6", green="6FAE3B", sand="F4F1EA", gold="C8A24A", grey="5B6770", white="FFFFFF", light="EEF3FB", red="B04A3A").items()}
S_, P_, I_ = T["S"]["total"], T["P"]["total"], T["I"]["total"]

class Deck:
    def __init__(self, name, footer):
        self.p = Presentation(); self.p.slide_width = Inches(13.333); self.p.slide_height = Inches(7.5)
        self.name = name; self.footer = footer; self.n = 0
    def _blank(self, bg="white"):
        s = self.p.slides.add_slide(self.p.slide_layouts[6]); self.n += 1
        s.background.fill.solid(); s.background.fill.fore_color.rgb = C[bg]
        return s
    def _tx(self, s, x, y, w, h, text, size=16, color="navy", bold=False, align=PP_ALIGN.LEFT, font="Calibri", anchor=MSO_ANCHOR.TOP):
        tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h)); tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
        for i, line in enumerate(text.split("\n")):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph(); p.alignment = align
            parts = line.split("**")
            for k, part in enumerate(parts):
                if not part: continue
                r = p.add_run(); r.text = part; r.font.size = Pt(size); r.font.color.rgb = C[color]; r.font.bold = bold or (k % 2 == 1); r.font.name = font
        return tb
    def _rect(self, s, x, y, w, h, col, shape=MSO_SHAPE.RECTANGLE):
        r = s.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h)); r.fill.solid(); r.fill.fore_color.rgb = C[col]; r.line.fill.background(); r.shadow.inherit = False
        return r
    def _chrome(self, s, title, kicker=None):
        self._rect(s, 0, 0, 0.18, 7.5, "green"); self._rect(s, 0.18, 0, 0.08, 7.5, "blue")
        if kicker: self._tx(s, 0.7, 0.35, 11, 0.4, kicker.upper(), 11, "gold", True)
        self._tx(s, 0.7, 0.65, 12, 0.9, title, 28, "navy", True, font="Cambria")
        self._tx(s, 0.7, 7.0, 10, 0.35, self.footer, 9, "grey")
        self._tx(s, 12.2, 7.0, 0.8, 0.35, str(self.n), 9, "grey", align=PP_ALIGN.RIGHT)
    def cover(self, title, sub, tag):
        s = self._blank("navy")
        self._rect(s, 0, 6.9, 13.333, 0.6, "blue"); self._rect(s, 0, 6.75, 13.333, 0.15, "green")
        self._tx(s, 0.8, 0.8, 9, 0.5, "EUROAFRICA BRIDGE 2027–2030", 14, "gold", True)
        self._tx(s, 0.8, 1.5, 9, 2.0, title, 40, "white", True, font="Cambria")
        self._tx(s, 0.8, 3.6, 8.5, 1.5, sub, 18, "light")
        self._tx(s, 0.8, 5.5, 9, 0.5, tag, 12, "white")
        if os.path.exists(LOGO):
            box = self._rect(s, 10.2, 1.0, 2.4, 3.4, "white"); s.shapes.add_picture(LOGO, Inches(10.45), Inches(1.15), height=Inches(3.1))
        self._tx(s, 0.8, 6.95, 12, 0.5, "Fundación EuroÁfrica · Palma · documento de trabajo · socios citados = potenciales salvo indicación", 10, "white")
    def bullets(self, title, items, kicker=None, note=None):
        s = self._blank(); self._chrome(s, title, kicker)
        self._tx(s, 0.8, 1.8, 11.8, 4.8, "\n".join("•  " + i for i in items), 18, "navy")
        if note: self._callout(s, note)
    def _callout(self, s, note):
        r = self._rect(s, 0.8, 6.1, 11.8, 0.7, "sand"); self._tx(s, 1.0, 6.18, 11.4, 0.6, note, 14, "navy", True, anchor=MSO_ANCHOR.MIDDLE)
    def cards(self, title, cards, kicker=None, note=None):
        s = self._blank(); self._chrome(s, title, kicker)
        n = len(cards); w = (11.8 - 0.3 * (n - 1)) / n
        cols = ["navy", "blue", "green", "gold", "grey"]
        for i, (h, b) in enumerate(cards):
            x = 0.8 + i * (w + 0.3)
            self._rect(s, x, 1.8, w, 0.9, cols[i % 5]); self._tx(s, x + 0.15, 1.85, w - 0.3, 0.8, h, 17, "white", True, anchor=MSO_ANCHOR.MIDDLE)
            self._rect(s, x, 2.7, w, 3.2, "sand"); self._tx(s, x + 0.15, 2.85, w - 0.3, 3.0, b, 13.5, "navy")
        if note: self._callout(s, note)
    def table(self, title, rows, kicker=None, widths=None, size=12, note=None):
        s = self._blank(); self._chrome(s, title, kicker)
        nr, nc = len(rows), len(rows[0]); h = min(0.45 * nr, 4.6)
        gt = s.shapes.add_table(nr, nc, Inches(0.8), Inches(1.8), Inches(11.8), Inches(h)).table
        if widths:
            tot = sum(widths)
            for j, w in enumerate(widths): gt.columns[j].width = Inches(11.8 * w / tot)
        for i, row in enumerate(rows):
            for j, v in enumerate(row):
                cell = gt.cell(i, j); cell.text = str(v).replace("**", ""); cell.margin_left = cell.margin_right = Inches(0.06)
                for p in cell.text_frame.paragraphs:
                    for r in p.runs:
                        r.font.size = Pt(size); r.font.name = "Calibri"
                        r.font.color.rgb = C["white"] if i == 0 else C["navy"]; r.font.bold = i == 0 or str(v).startswith("**")
                cell.fill.solid(); cell.fill.fore_color.rgb = C["navy"] if i == 0 else (C["sand"] if i % 2 else C["white"])
        if note: self._callout(s, note)
    def image(self, title, img, kicker=None, note=None, h=4.3):
        s = self._blank(); self._chrome(s, title, kicker)
        pic = s.shapes.add_picture(os.path.join(IMG, img), Inches(0.8), Inches(1.7), height=Inches(h))
        if pic.width > Inches(11.8):
            ratio = Inches(11.8) / pic.width; pic.width = Inches(11.8); pic.height = int(pic.height * ratio)
        pic.left = int((self.p.slide_width - pic.width) / 2)
        if note: self._callout(s, note)
    def big(self, title, stats, kicker=None, note=None):
        s = self._blank(); self._chrome(s, title, kicker)
        n = len(stats); w = 11.8 / n
        for i, (num, lab) in enumerate(stats):
            x = 0.8 + i * w
            self._tx(s, x, 2.2, w - 0.2, 1.2, num, 44, "blue", True, PP_ALIGN.CENTER, "Cambria")
            self._tx(s, x, 3.5, w - 0.2, 1.4, lab, 15, "navy", False, PP_ALIGN.CENTER)
        if note: self._callout(s, note)
    def close(self, title, ask, contact):
        s = self._blank("navy"); self._rect(s, 0, 6.75, 13.333, 0.15, "green")
        self._tx(s, 0.8, 1.2, 11.5, 1.2, title, 34, "white", True, font="Cambria")
        self._tx(s, 0.8, 2.7, 11.5, 2.8, ask, 20, "light")
        self._tx(s, 0.8, 5.7, 11.5, 0.8, contact, 13, "gold")
    def save(self, folder, name):
        path = os.path.join(ROOT, folder, name); self.p.save(path)
        subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", os.path.dirname(path), path], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=240)
        return path

CONTACT_ES = f"Fundación EuroÁfrica · Presidencia · {data.FOUNDATION['web']} · Palma (Illes Balears)"
CONTACT_FR = f"Fondation EuroÁfrica · Présidence · {data.FOUNDATION['web']} · Palma (Îles Baléares)"
CONTACT_EN = f"EuroÁfrica Foundation · Office of the President · {data.FOUNDATION['web']} · Palma (Balearic Islands)"

def axes_cards(lang="es"):
    if lang == "fr":
        return [("CYBER BRIDGE", "Bootcamp binational de 48 h\nDéfis réels de PME logistiques\nEnvironnement isolé et sécurisé\nIA défensive · continuité\n\n60 participants · 6 prototypes"),
                ("VENTURE BRIDGE", "Accélération de 16 semaines\nPassport to Market\nExecutive Twin · Reverse Pitch\nSoft Landing bidirectionnel\n\n8 startups · 6 pilotes/LOI"),
                ("TALENT BRIDGE", "Parcours de 80–120 h\nMentorat · stages formalisés\nMobilité encadrée\nWomen in Tomorrow's Industries\n\n40 jeunes · ≥ 50 % femmes")]
    if lang == "en":
        return [("CYBER BRIDGE", "48-hour binational bootcamp\nReal SME logistics challenges\nIsolated, safe cyber range\nDefensive AI · continuity\n\n60 participants · 6 prototypes"),
                ("VENTURE BRIDGE", "16-week acceleration\nPassport to Market\nExecutive Twin · Reverse Pitch\nTwo-way Soft Landing\n\n8 startups · 6 pilots/LOIs"),
                ("TALENT BRIDGE", "80–120-hour pathways\nMentoring · formal internships\nSupervised mobility\nWomen in Tomorrow's Industries\n\n40 young people · ≥ 50% women")]
    return [("CYBER BRIDGE", "Bootcamp binacional de 48 h\nRetos reales de pymes logísticas\nEntorno aislado y seguro\nIA defensiva · continuidad\n\n60 participantes · 6 prototipos"),
            ("VENTURE BRIDGE", "Aceleración de 16 semanas\nPassport to Market\nExecutive Twin · Reverse Pitch\nSoft Landing bidireccional\n\n8 startups · 6 pilotos/LOI"),
            ("TALENT BRIDGE", "Itinerarios de 80–120 h\nMentoría · prácticas formalizadas\nMovilidad acompañada\nWomen in Tomorrow's Industries\n\n40 jóvenes · ≥ 50 % mujeres")]

def budget_rows_short():
    return [["Escenario", "Total 2027", "Beneficiarios", "€/beneficiario"]] + [[n, eur(T[s]["total"]), str(sum(data.BENEF[s].values())), eur(T[s]["total"] / sum(data.BENEF[s].values()))]
            for s, n in (("P", "Piloto"), ("S", "Estratégico (recomendado)"), ("I", "Internacional"))]

# ------------------------------------------------------------ A. MAIN INSTITUTIONAL (ES) – version A authorities
def main_deck():
    d = Deck("main", "EUROAFRICA BRIDGE 2027–2030 · Presentación institucional")
    d.cover("Del corredor de mercancías al corredor de talento", "Programa España–Marruecos de ciberresiliencia, aceleración empresarial y empleabilidad", "Versión A · Autoridades e instituciones públicas · diciembre 2026")
    d.image("14 km que pueden conectar mucho más que mercancías", "corridor.png", "El concepto", TAGLINE, h=3.4)
    d.big("El problema: el talento existe, falta el puente", [("35,8 %", "desempleo juvenil en Marruecos (ETF)"), ("47,5 %", "entre mujeres jóvenes (ETF)"), ("> 30 %", "jóvenes 15–29 años NEET (ETF)")], "Contexto",
          "Las empresas del Estrecho buscan perfiles digitales, logísticos y de ciberseguridad; las startups no llegan al otro mercado.")
    d.cards("La solución: tres ejes, un solo itinerario", axes_cards(), "Programa", "Conectados por el EuroAfrica Bridge Passport: ID único, competencias, proyectos y oportunidades.")
    d.image("Arquitectura integrada", "integration.png", "Cómo encaja", h=4.6)
    d.bullets("Cyber Bridge · ciberresiliencia aplicada", ["Bootcamp de 48 h con equipos mixtos ES–MA (22–24/10/2027)", "Retos reales de pymes logísticas e industriales, siempre en entorno de simulación aislado",
              "Formación preparatoria de 20 h: continuidad, cadena de suministro, IA defensiva, factor humano", "Acompañamiento de 3 meses a los mejores prototipos y acceso directo a Venture Bridge"], "Eje 1",
              "Regla no negociable: ningún ejercicio sobre sistemas reales.")
    d.bullets("Venture Bridge · ventas, no formación genérica", ["5–10 startups (≥ 3 por país): ciberseguridad, logística inteligente, energías limpias, IA, industria digital",
              "Passport to Market: mercado, clientes, regulación, agenda y plan de implantación", "Executive Twin: un mentor directivo de cada orilla; Reverse Pitch con empresas ancla",
              "Soft Landing en España y misión inversa de empresas españolas a Tánger"], "Eje 2", "Se mide en reuniones cualificadas, pilotos y contratos.")
    d.bullets("Talent Bridge · empleabilidad con perspectiva de género", ["Itinerarios de 80–120 h: digital e IA, logística e industria 4.0, ciberseguridad básica, idiomas, liderazgo",
              "Mentoría individual y prácticas solo formalizadas por escrito", "Movilidad corta acompañada a España; transferencia a la comunidad de origen",
              "Women in Tomorrow's Industries: ≥ 50 % mujeres, mentoras, conciliación"], "Eje 3", "No prometemos empleos ni visados: ofrecemos oportunidades verificadas.")
    d.big("Impacto 2027 (escenario estratégico)", [("116", "beneficiarios únicos"), ("40", "reuniones B2B"), ("6", "pilotos o LOI"), ("10", "ofertas de prácticas")], "Resultados",
          "Indicadores públicos y evaluación externa; sin doble cómputo.")
    d.image("Teoría del cambio", "toc.png", "Impacto", h=3.4)
    d.table("Presupuesto 2027 por escenario", budget_rows_short(), "Financiación", [4, 3, 2.5, 2.5], 15,
            "Ninguna financiación confirmada. Go/No-Go el 31/03 y el 30/06/2027.")
    d.image("Gobernanza bilateral", "governance.png", "Gobernanza", h=4.4)
    d.image("Cronograma 2027", "gantt.png", "Plan", h=4.9)
    d.table("Propuesta para las autoridades", [["Componente", "Contenido"], ["Valor", "Cooperación bilateral con resultados medibles en empleo, innovación e igualdad"],
            ["Beneficios", "Indicadores públicos; complementariedad con OFPPT, CMC, Technopark, 1337 MED"], ["Aportación solicitada", "Respaldo institucional, orientación a programas públicos, presencia en el Summit"],
            ["Objeción previsible", "«Otro foro más» → No: el Summit solo muestra resultados verificados"], ["Objeción previsible", "«¿Quién financia?» → Mixta, con Go/No-Go; nada se ejecuta sin respaldo"],
            ["Próximo paso", "Audiencia de presentación y designación de un interlocutor técnico"]], "Versión A", [2.5, 9.3], 14)
    d.bullets("Por qué la Fundación EuroÁfrica", [f"Fundación inscrita ({data.FOUNDATION['registry']}), con sede en Palma desde 2019", "Programas propios de becas y emprendimiento; formación de 15 jóvenes ex-MENA en Palma (2021)",
              "Convenio con la Association of Cooperation Tetouan (enero 2025)", "Red cultural, académica y empresarial España–Marruecos; coordinación bilingüe"], "Credenciales")
    d.close("Construyamos juntos el puente", "Pedimos una reunión de trabajo para validar el encaje y designar un interlocutor técnico antes del 26/02/2027.", CONTACT_ES)
    return d.save("03_INSTITUTIONAL_PRESENTATIONS", "A_PRESENTACION_INSTITUCIONAL_PRINCIPAL_ES.pptx")

# ------------------------------------------------------------ B. TANGER MED (FR)
def tm_deck():
    d = Deck("tm", "EUROAFRICA BRIDGE · Proposition à la Fondation Tanger Med")
    d.cover("Une alliance pour prolonger l'orientation jusqu'à l'insertion", "Proposition de partenariat stratégique 2027–2030 Fondation EuroÁfrica – Fondation Tanger Med", "Version B · Fondation Tanger Med · décembre 2026 · document de travail")
    d.bullets("Ce que nous avons compris de votre action", ["Éducation, santé, formation et insertion, infrastructures de base, socioculturel — fort ancrage à Fahs Anjra",
              "2025 : orientation avec la Cité des Métiers et des Compétences, Girls' Day avec la GIZ, insertion de jeunes autistes", "1337 MED avec l'UM6P et l'AI Tanger Med Program (accord du 29/07/2025)"],
              "Écoute", "Notre lecture : une action forte en amont ; EUROAFRICA BRIDGE peut la prolonger en aval.")
    d.table("Complémentarité, sans duplication", [["Besoin (à valider)", "Réponse EUROAFRICA BRIDGE", "Ce que nous ne faisons pas"], ["De l'orientation à l'insertion", "Parcours connectés aux entreprises, stages formalisés", "Remplacer l'OFPPT"],
            ["Ouverture internationale", "Mobilité encadrée, mentors espagnols", "Promettre des visas"], ["Valoriser les talents numériques", "Défis réels de cyber-résilience", "Créer une école de code"],
            ["Entrepreneuriat technologique", "Accès au marché espagnol", "Concurrencer le Technopark"], ["Financements complémentaires", "Erasmus+, AECID, Baléares", "—"]], "Valeur ajoutée", [3, 4.5, 3], 13)
    d.cards("Trois axes, un seul parcours", axes_cards("fr"), "Programme")
    d.table("Trois modalités de collaboration", [["", "1 · Institutionnel", "2 · Stratégique et cofinanceur", "3 · Fondateur de la plateforme"],
            ["Apports", "Soutien, diffusion, espaces", "Cofinancement annuel, espaces, défis", "Cofinancement 2027–2030, co-conception"],
            ["Gouvernance", "Conseil consultatif", "Voix délibérative", "Co-présidence, veto territorial"],
            ["Financement indicatif", "0 €", "30–45 k€/an", "60–90 k€/an"],
            ["Visibilité", "« Avec le soutien de »", "Co-branding Talent + Summit", "« En alliance avec »"]], "Partenariat", [2.2, 3, 3.3, 3.3], 13, "Recommandation : modalité 2 en 2027, évolution vers la 3 après le bilan annuel.")
    d.big("Résultats vérifiables 2027", [("40", "jeunes formés\n≥ 50 % femmes"), ("10", "offres de stage\nformalisées"), ("60", "participants\nau bootcamp"), ("8", "startups\naccompagnées")], "Impact", "Tableau de bord trimestriel partagé et rapport d'impact avec évaluation externe.")
    d.table("Budget 2027 (taux 1 € = 10,90 MAD, hypothèse)", [["Scénario", "EUR", "MAD", "Bénéficiaires"]] + [[n, eur(T[s]['total']), mad(T[s]['total']), str(sum(data.BENEF[s].values()))] for s, n in (("P", "Pilote"), ("S", "Stratégique"), ("I", "International"))],
            "Financement", [3, 2.5, 2.5, 2], 15, "Aucun financement confirmé ; deux points Go/No-Go.")
    d.table("Objections prévisibles", [["Objection", "Réponse"], ["« Nous faisons déjà cela avec 1337 et la CMC »", "Nous connectons ces talents aux entreprises espagnoles et au marché"],
            ["« Quelle expérience a EuroÁfrica ? »", "Trajectoire depuis 2019, convention avec ACT Tétouan ; pilote mesurable et contrôle financier partagé"],
            ["« Nous ne finançons pas de tiers »", "Modalité 1 sans financement ; apports en nature ; gestion directe des dépenses au Maroc"],
            ["« Priorité Fahs Anjra »", "Le Talent Bridge peut prioriser Fahs Anjra"]], "Dialogue", [4, 7.8], 13)
    d.bullets("Calendrier proposé", ["Janvier–février 2027 : groupe de travail conjoint (6 semaines)", "Février : protocole d'accord", "31/03 : Go/No-Go et choix du scénario", "Juillet–novembre : exécution", "25–26/11 : EuroAfrica Innovation & Impact Summit à Tanger ou Tétouan"], "Feuille de route")
    d.close("Prochaine étape", "Désigner un interlocuteur technique et lancer un groupe de travail conjoint de six semaines.", CONTACT_FR)
    return d.save("04_TANGER_MED_PARTNERSHIP", "B_PRESENTATION_FONDATION_TANGER_MED_FR.pptx")

# ------------------------------------------------------------ C. CORPORATE (ES)
def corp_deck():
    d = Deck("corp", "EUROAFRICA BRIDGE · Empresas y patrocinadores")
    d.cover("Talento, soluciones y mercado a ambos lados del Estrecho", "Propuesta para empresas y patrocinadores", "Versión C · Empresas · diciembre 2026")
    d.cards("Tres beneficios concretos", [("Soluciones", "Plantee un reto real (anonimizado) y obtenga prototipos y recomendaciones de equipos binacionales"),
            ("Talento", "Acceso prioritario a jóvenes formados en digital, logística, ciberseguridad e idiomas"), ("Mercado", "Startups, misiones comerciales y agenda B2B en el otro país")], "Valor")
    d.table("Cómo participar", [["Modalidad", "Su aportación", "Lo que recibe"], ["Reto Cyber", "Escenario anonimizado + 1 mentor", "Prototipos aplicables"], ["Reverse Pitch", "Un problema de negocio", "Propuestas de startups; piloto"],
            ["Executive Twin", "10–20 h de un directivo", "Red en un nuevo mercado"], ["Prácticas", "Plazas formalizadas", "Talento evaluado"], ["Misión inversa", "Participación", "Agenda con clientes y socios"]], "Modalidades", [3, 4, 4.8], 14)
    d.table("Niveles de patrocinio", [["Nivel", "Aportación", "Contrapartidas clave"], ["Bridge Founder", "15.000 €", "Reto propio, Consejo Asesor, 2 mentores, presencia destacada, Strait Resilience Index"],
            ["Bridge Partner", "8.000 €", "Reto o Reverse Pitch, logo en el eje, 1 mentor, acceso a perfiles"], ["Bridge Supporter", "3.000 €", "Mención, jurado, Demo Day"], ["En especie", "Espacios, licencias, viajes", "Reconocimiento proporcional"]],
            "Patrocinio", [2.5, 2.2, 7.1], 14, "Formalización: convenio de colaboración empresarial (Ley 49/2002) o patrocinio publicitario.")
    d.big("Lo que medimos", [("40", "reuniones B2B"), ("6", "pilotos / LOI"), ("6", "prototipos"), ("30 días", "plazo de su informe de resultados")], "Retorno")
    d.table("Objeciones y respuestas", [["Objeción", "Respuesta"], ["«¿Qué gano por 8.000 €?»", "Un reto resuelto, acceso a talento y un informe de resultados auditado"], ["«No puedo compartir datos»", "Escenarios anonimizados, NDA, nunca accesos reales"],
            ["«No tengo tiempo»", "Desde 10 h de mentoría o un jurado de medio día"], ["«¿Y si el programa no se ejecuta?»", "Go/No-Go: aportaciones condicionadas a la ejecución"]], "Dudas", [4, 7.8], 14)
    d.close("Próximo paso", "Una llamada de 20 minutos y, si encaja, una carta de compromiso no vinculante antes del 31/03/2027.", CONTACT_ES)
    return d.save("05_CORPORATE_PARTNERSHIPS", "C_PRESENTACION_COMERCIAL_EMPRESAS_ES.pptx")

# ------------------------------------------------------------ D. ACADEMIC (ES)
def acad_deck():
    d = Deck("acad", "EUROAFRICA BRIDGE · Universidades y centros tecnológicos")
    d.cover("Retos reales, movilidad y transferencia", "Propuesta para universidades, escuelas y centros tecnológicos", "Versión D · Academia · diciembre 2026")
    d.cards("Roles posibles", [("Socio Cyber", "Formación preparatoria, jurado, evaluación, sede del bootcamp"), ("Socio FP", "Itinerarios Talent, reconocimiento de competencias, Erasmus+ CB VET"),
            ("Investigación", "Strait Resilience Index, brecha de competencias, impacto de la movilidad"), ("Movilidad", "Visitas de estudio, profesorado visitante")], "Colaboración")
    d.table("Valor y compromisos", [["Componente", "Contenido"], ["Beneficios", "Proyectos reales, internacionalización, datos para investigación, base para Erasmus+/Horizon 2028"],
            ["Aportación solicitada", "Responsable académico por eje, difusión, espacios en especie, jurados"], ["Garantías", "Rúbricas públicas, evaluación externa, RGPD/Ley 09-08, código ético"],
            ["Objeción: «no emitimos títulos»", "Certificado conjunto de aprovechamiento, no título oficial, sujeto a convenio"], ["Objeción: «calendario académico»", "Bootcamp en fin de semana; formación previa online"],
            ["Próximo paso", "Carta de adhesión y designación de responsable antes del 31/03/2027"]], "Propuesta", [3, 8.8], 14)
    d.close("Sumemos rigor académico al puente", "Proponemos una conversación de 30 minutos y una carta de adhesión institucional.", CONTACT_ES)
    return d.save("06_ACADEMIC_PARTNERSHIPS", "D_PRESENTACION_UNIVERSIDADES_CENTROS_ES.pptx")

# ------------------------------------------------------------ E. FUNDERS (EN)
def funders_deck():
    d = Deck("fund", "EUROAFRICA BRIDGE · Briefing for international funders")
    d.cover("A results-driven Spain–Morocco bridge", "Applied cyber-resilience, two-way startup acceleration and youth employability", "Version E · International funders · December 2026")
    d.big("The problem", [("35.8%", "youth unemployment in Morocco (ETF)"), ("47.5%", "young women (ETF)"), (">30%", "NEET aged 15–29 (ETF)")], "Context", "Training supply exists; what is missing is an operational bridge to employers and markets.")
    d.cards("Intervention logic", axes_cards("en"), "Programme", "Linked by the EuroAfrica Bridge Passport (unique ID, no double counting).")
    d.image("Theory of change", "toc.png", "Logic", h=3.4)
    d.table("Logical framework (summary)", [["Level", "Indicator", "Target 2027", "Means of verification"], ["Impact", "Stable ES–MA talent and innovation links", "2030 tracking", "Passport records"],
            ["Outcome 1", "Employment/training/self-employment at 6 months", "≥ 40%", "Follow-up survey"], ["Outcome 2", "Pilots or LOIs signed", "6", "Signed documents"],
            ["Outcome 3", "Prototypes in follow-up", "3", "Work plans"], ["Output", "Unique beneficiaries (≥ 50% women in Talent)", "116", "Passport ID registry"]], "M&E", [2, 4.5, 2, 3.3], 13)
    d.table("Budget 2027", [["Scenario", "Total", "Beneficiaries", "€/beneficiary"]] + [[n, eur(T[s]["total"]), str(sum(data.BENEF[s].values())), eur(T[s]["total"] / sum(data.BENEF[s].values()))]
            for s, n in (("P", "Pilot"), ("S", "Strategic (recommended)"), ("I", "International"))], "Finance", [4, 3, 2.5, 2.5], 15, "Funding mix: foundations, corporate, Spanish cooperation; EU from 2028. Nothing confirmed yet.")
    d.image("Governance", "governance.png", "Governance", h=4.4)
    d.table("Eligibility and sustainability", [["Topic", "Position"], ["Lead applicant", "EuroÁfrica Foundation, registered Spanish foundation (2479JUS)"], ["Consortium path", "2027 bilateral agreements → 2028 EU consortium (Erasmus+ CB Youth/VET)"],
            ["Co-financing", "No funder > 35% by 2030; ≥ 25% private; ≥ 15% own services"], ["Compliance", "GDPR + Moroccan Law 09-08; external audit; ethics code; safeguarding"],
            ["Objection: 'small organisation'", "Pilot-first approach, independent finance committee, Go/No-Go gates"], ["Next step", "Technical meeting to align with EU priorities and upcoming calls"]], "Fit", [3, 8.8], 13)
    d.close("Let's build the bridge together", "We seek guidance on alignment and co-financing pathways, and a technical meeting in Q1 2027.", CONTACT_EN)
    return d.save("03_INSTITUTIONAL_PRESENTATIONS", "E_PRESENTATION_INTERNATIONAL_FUNDERS_EN.pptx")

# ------------------------------------------------------------ EXECUTIVE 5 slides (ES)
def exec_deck():
    d = Deck("exec", "EUROAFRICA BRIDGE · Presentación ejecutiva (10 min)")
    d.cover("EUROAFRICA BRIDGE en 5 diapositivas", "Para reuniones de diez minutos", "Presentación ejecutiva · diciembre 2026")
    d.cards("Tres ejes, un solo itinerario", axes_cards(), "1 · Qué es", TAGLINE)
    d.big("Impacto 2027", [("116", "beneficiarios únicos"), ("≥ 50 %", "mujeres en Talent"), ("6", "pilotos o LOI"), (k(S_), "escenario estratégico")], "2 · Para qué")
    d.bullets("Cómo lo hacemos", ["Gobernanza bilateral y Dirección Ejecutiva de la Fundación EuroÁfrica", "Financiación mixta, Go/No-Go el 31/03 y el 30/06", "Indicadores públicos y evaluación externa", "Complementario con 1337 MED, CMC y Technopark"], "3 · Cómo")
    d.close("Lo que le pedimos", "Una reunión de trabajo de 45 minutos y la designación de un interlocutor antes del 26/02/2027.", CONTACT_ES)
    return d.save("03_INSTITUTIONAL_PRESENTATIONS", "PRESENTACION_EJECUTIVA_5_DIAPOSITIVAS_ES.pptx")

if __name__ == "__main__":
    for f in (main_deck, tm_deck, corp_deck, acad_deck, funders_deck, exec_deck): print(f())
