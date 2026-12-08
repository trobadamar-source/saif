# -*- coding: utf-8 -*-
import os, data
from lib_docx import Doc, ROOT
from content_common import *

S, P, I = T["S"]["total"], T["P"]["total"], T["I"]["total"]
OUT = lambda folder, name: os.path.join(ROOT, folder, name)

# ------------------------------------------------------------ EXECUTIVE SUMMARIES
EXEC = {
"es": dict(title="Resumen ejecutivo", sub="EUROAFRICA BRIDGE 2027–2030 · Programa España–Marruecos de talento, innovación y prosperidad compartida", aud="Autoridades, socios y financiadores", md=f"""
# El programa en una página
**EUROAFRICA BRIDGE** es la iniciativa estratégica de la Fundación EuroÁfrica (Palma, 2019) para {TAGLINE[0].lower()+TAGLINE[1:]} Se lanza en 2027 entre la región Tánger-Tetuán-Alhucemas y España (con base en Baleares) y se consolida hasta 2030.
**Por qué ahora.** Marruecos registra un desempleo juvenil del 35,8 % (47,5 % entre mujeres jóvenes, ETF) mientras el complejo de Tanger Med y su entorno industrial demandan perfiles digitales, logísticos y de ciberseguridad. Del lado español, las empresas que operan en el Estrecho necesitan talento, soluciones de ciberresiliencia y socios fiables. El ecosistema formativo existe (1337 MED, Cités des Métiers, Technopark); falta un **puente operativo** orientado a resultados.
# Tres ejes, un solo itinerario
| Eje | Formato | Meta 2027 (escenario estratégico) |
|---|---|---|
| **Cyber Bridge** | Bootcamp binacional de 48 h sobre retos reales de pymes logísticas, en entorno aislado; formación previa y acompañamiento | 60 participantes · 12 equipos mixtos · 6 prototipos |
| **Venture Bridge** | Aceleración de 16 semanas con Passport to Market, Executive Twin, Reverse Pitch y Soft Landing bidireccional | 8 startups · 40 reuniones B2B · 6 pilotos o LOI |
| **Talent Bridge** | Itinerarios de 80–120 h, mentoría, prácticas formalizadas y movilidad; incluye Women in Tomorrow's Industries | 40 jóvenes (≥ 50 % mujeres) · 10 ofertas de prácticas |
El **EuroAfrica Bridge Passport** registra competencias, proyectos y oportunidades de cada participante con un ID único y evita el doble cómputo.
# Presupuesto y financiación
| Escenario | Total 2027 | Beneficiarios únicos |
|---|---|---|
| Piloto (lanzamiento mínimo viable) | {eur(P)} | {sum(data.BENEF['P'].values())} |
| **Estratégico (recomendado)** | **{eur(S)}** | {sum(data.BENEF['S'].values())} |
| Internacional | {eur(I)} | {sum(data.BENEF['I'].values())} |
Financiación prevista (toda **potencial**, ninguna confirmada): Fundación Tanger Med, patrocinio empresarial, cooperación española (AECID, Illes Balears) y, desde 2028, Erasmus+. Dos puntos Go/No-Go (31/03 y 30/06/2027) impiden comprometer gasto sin respaldo.
# Gobernanza
Comité Estratégico Bilateral de socios fundadores · Dirección Ejecutiva de la Fundación EuroÁfrica · comités técnicos por eje · Comité Financiero con miembro independiente · auditoría externa anual.
# Lo que pedimos
A **la Fundación Tanger Med**: una alianza estratégica 2027–2030 (tres modalidades disponibles). A **empresas**: retos, mentores, prácticas y patrocinio. A **universidades**: rigor académico y certificación conjunta. A **instituciones**: respaldo y orientación hacia la financiación pública.
> !Próximo paso
> Reunión de trabajo de 45 minutos para validar complementariedades y acordar un grupo de trabajo conjunto antes del 26/02/2027.
"""),
"fr": dict(title="Résumé exécutif", sub="EUROAFRICA BRIDGE 2027–2030 · Programme Espagne–Maroc pour les talents, l'innovation et la prospérité partagée", aud="Autorités, partenaires et bailleurs", md=f"""
# Le programme en une page
**EUROAFRICA BRIDGE** est l'initiative stratégique de la Fondation EuroÁfrica (Palma, 2019) pour {TAGLINE_FR[0].lower()+TAGLINE_FR[1:]} Il est lancé en 2027 entre la région Tanger-Tétouan-Al Hoceïma et l'Espagne (base aux Îles Baléares) et se consolide jusqu'en 2030.
**Pourquoi maintenant.** Le chômage des jeunes au Maroc atteint 35,8 % (47,5 % chez les jeunes femmes, ETF), alors que le complexe Tanger Med et son tissu industriel recherchent des profils numériques, logistiques et en cybersécurité. Côté espagnol, les entreprises actives dans le Détroit ont besoin de talents, de solutions de cyber-résilience et de partenaires fiables. L'écosystème de formation existe (1337 MED, Cités des Métiers et des Compétences, Technopark) ; il manque un **pont opérationnel** orienté résultats.
# Trois axes, un seul parcours
| Axe | Format | Objectif 2027 (scénario stratégique) |
|---|---|---|
| **Cyber Bridge** | Bootcamp binational de 48 h sur des défis réels de PME logistiques, en environnement isolé ; préparation et accompagnement | 60 participants · 12 équipes mixtes · 6 prototypes |
| **Venture Bridge** | Accélération de 16 semaines : Passport to Market, Executive Twin, Reverse Pitch, Soft Landing bidirectionnel | 8 startups · 40 rendez-vous B2B · 6 pilotes ou lettres d'intention |
| **Talent Bridge** | Parcours de 80–120 h, mentorat, stages formalisés, mobilité ; inclut Women in Tomorrow's Industries | 40 jeunes (≥ 50 % de femmes) · 10 offres de stage |
Le **EuroAfrica Bridge Passport** enregistre compétences, projets et opportunités de chaque participant avec un identifiant unique, sans double comptage.
# Budget et financement
| Scénario | Total 2027 | Bénéficiaires uniques |
|---|---|---|
| Pilote (lancement minimum viable) | {eur(P)} ({mad(P)}) | {sum(data.BENEF['P'].values())} |
| **Stratégique (recommandé)** | **{eur(S)} ({mad(S)})** | {sum(data.BENEF['S'].values())} |
| International | {eur(I)} ({mad(I)}) | {sum(data.BENEF['I'].values())} |
Taux de planification : 1 EUR = 10,90 MAD (hypothèse). Financement envisagé (entièrement **potentiel**, aucun confirmé) : Fondation Tanger Med, mécénat d'entreprises, coopération espagnole (AECID, Baléares) et, à partir de 2028, Erasmus+. Deux points Go/No-Go (31/03 et 30/06/2027).
# Gouvernance
Comité stratégique bilatéral des partenaires fondateurs · Direction exécutive assurée par la Fondation EuroÁfrica · comités techniques par axe · comité financier avec membre indépendant · audit externe annuel.
# Ce que nous proposons
À **la Fondation Tanger Med** : une alliance stratégique 2027–2030 (trois modalités). Aux **entreprises** : défis, mentors, stages, mécénat. Aux **universités** : rigueur académique et certification conjointe. Aux **institutions** : soutien et orientation vers les financements publics.
> !Prochaine étape
> Réunion de travail de 45 minutes pour valider les complémentarités et constituer un groupe de travail conjoint avant le 26/02/2027.
"""),
"en": dict(title="Executive Summary", sub="EUROAFRICA BRIDGE 2027–2030 · A Spain–Morocco programme for talent, innovation and shared prosperity", aud="Authorities, partners and funders", md=f"""
# The programme at a glance
**EUROAFRICA BRIDGE** is the flagship initiative of the EuroÁfrica Foundation (Palma, 2019): {TAGLINE_EN[0].lower()+TAGLINE_EN[1:]} It launches in 2027 between the Tangier-Tetouan-Al Hoceima region and Spain (Balearic base) and scales to 2030.
**Why now.** Youth unemployment in Morocco stands at 35.8% (47.5% for young women, ETF), while the Tanger Med complex and its industrial base need digital, logistics and cybersecurity profiles. Spanish companies operating across the Strait need talent, cyber-resilience solutions and reliable partners. Training ecosystems exist (1337 MED, Cités des Métiers, Technopark); what is missing is a results-driven **operational bridge**.
# Three pillars, one pathway
| Pillar | Format | 2027 target (strategic scenario) |
|---|---|---|
| **Cyber Bridge** | 48-hour binational bootcamp on real SME logistics challenges in an isolated cyber range; prep training and follow-up | 60 participants · 12 mixed teams · 6 prototypes |
| **Venture Bridge** | 16-week sales-driven acceleration: Passport to Market, Executive Twin, Reverse Pitch, two-way Soft Landing | 8 startups · 40 B2B meetings · 6 pilots or LOIs |
| **Talent Bridge** | 80–120-hour pathways, mentoring, formalised internships, mobility; includes Women in Tomorrow's Industries | 40 young people (≥ 50% women) · 10 internship offers |
The **EuroAfrica Bridge Passport** records skills, projects and opportunities per participant with a unique ID, preventing double counting.
# Budget and funding
| Scenario | 2027 total | Unique beneficiaries |
|---|---|---|
| Pilot (minimum viable launch) | {eur(P)} | {sum(data.BENEF['P'].values())} |
| **Strategic (recommended)** | **{eur(S)}** | {sum(data.BENEF['S'].values())} |
| International | {eur(I)} | {sum(data.BENEF['I'].values())} |
Planned funding (all **prospective**, none confirmed): Tanger Med Foundation, corporate sponsorship, Spanish cooperation (AECID, Balearic Islands) and Erasmus+ from 2028. Go/No-Go gates on 31/03 and 30/06/2027 prevent spending without commitments.
# Governance
Bilateral Strategic Committee of founding partners · Executive Direction by the EuroÁfrica Foundation · technical committees per pillar · Finance & Audit Committee with an independent member · annual external audit.
# Our ask
**Tanger Med Foundation**: a 2027–2030 strategic alliance (three partnership tiers). **Companies**: challenges, mentors, internships, sponsorship. **Universities**: academic rigour and joint certification. **Institutions**: endorsement and guidance towards public funding.
> !Next step
> A 45-minute working meeting to validate complementarities and set up a joint working group before 26/02/2027.
"""),
}

def exec_summaries():
    for lang, c in EXEC.items():
        d = Doc(c["title"], c["sub"], lang=lang, audience=c["aud"],
                status={"es": "Versión 1.0 · diciembre 2026", "fr": "Version 1.0 · décembre 2026", "en": "Version 1.0 · December 2026"}[lang])
        d.cover(); d.md(c["md"])
        d.save(OUT("02_EXECUTIVE_SUMMARIES", f"EXECUTIVE_SUMMARY_{lang.upper()}.docx"))

def concept_note():
    d = Doc("Concept Note", "Nota conceptual de dos páginas para autoridades, financiadores y socios", audience="Envío previo a reuniones")
    d.md(f"""
# EUROAFRICA BRIDGE 2027–2030 · Nota conceptual
**Entidad promotora:** {data.FOUNDATION['name']} · {data.FOUNDATION['registry']} · Palma. **Ámbito:** España (Baleares y península) – Marruecos (Tánger-Tetuán-Alhucemas). **Duración:** 2027–2030, piloto en 2027.
**Problema.** La proximidad entre España y Marruecos genera intensos flujos de mercancías, pero pocos mecanismos estables para conectar talento, startups y pymes. En Marruecos el desempleo juvenil es del 35,8 % (47,5 % entre mujeres jóvenes); las empresas del Estrecho necesitan perfiles digitales y ciberseguridad; las startups de ambos lados tienen dificultades para vender en el otro mercado.
**Solución.** Un programa integrado con tres ejes —**Cyber Bridge** (bootcamp de 48 h sobre retos reales en entorno aislado), **Venture Bridge** (aceleración de 16 semanas orientada a ventas y bidireccional) y **Talent Bridge** (itinerarios de 80–120 h con mentoría, prácticas y movilidad)— conectados por el **EuroAfrica Bridge Passport**.
**Resultados 2027 (escenario estratégico):** 116 beneficiarios únicos; ≥ 50 % mujeres en Talent; 6 prototipos de ciberresiliencia; 40 reuniones B2B y 6 pilotos o LOI; 10 ofertas de prácticas formalizadas; informe de impacto con evaluación externa.
**Presupuesto 2027:** piloto {eur(P)} · estratégico {eur(S)} · internacional {eur(I)}. Ninguna financiación confirmada; ejecución condicionada a puntos Go/No-Go.
**Valor añadido de la Fundación EuroÁfrica.** Red empresarial y cultural España–Marruecos desde 2019; experiencia en formación de jóvenes migrantes y emprendimiento (programas propios y ciclo formativo para 15 jóvenes en Palma); convenio vigente con la Association of Cooperation Tetouan (2025); base en Baleares para soft landing; capacidad de coordinación bilingüe.
**Gobernanza.** Comité Estratégico Bilateral, Dirección Ejecutiva de EuroÁfrica, comités técnicos por eje, comité financiero con miembro independiente, auditoría externa.
**Socios buscados.** Fundación Tanger Med (socio ancla), universidades y escuelas (UAE, ENSA Tánger, 1337 MED), OFPPT, Technopark, empresas logísticas, tecnológicas e industriales, cooperación española y europea.
**Calendario.** Ene–mar: alianzas y financiación · abr–jun: convocatorias · jul–oct: aceleración, itinerarios y bootcamp (22–24/10) · nov: Summit y Demo Day (25–26/11) · dic: informe de impacto.
**Solicitud.** Una reunión de 45 minutos para validar el encaje y explorar la modalidad de participación.
**Contacto:** Presidencia de la Fundación EuroÁfrica · {data.FOUNDATION['web']}
""")
    d.save(OUT("02_EXECUTIVE_SUMMARIES", "CONCEPT_NOTE_ES.docx"))

def one_page():
    d = Doc("One Page Strategic Brief", "", status="Versión 1.0 · diciembre 2026")
    d.callout(f"EUROAFRICA BRIDGE 2027–2030\n{TAGLINE}", col="navy")
    d.md(f"""
| CYBER BRIDGE | VENTURE BRIDGE | TALENT BRIDGE |
|---|---|---|
| Bootcamp binacional 48 h<br>Retos reales · entorno aislado<br>IA defensiva · continuidad<br>**60 participantes · 6 prototipos** | Aceleración 16 semanas<br>Passport to Market · Executive Twin<br>Soft Landing bidireccional<br>**8 startups · 6 pilotos/LOI** | Itinerarios 80–120 h<br>Mentoría · prácticas · movilidad<br>Women in Tomorrow's Industries<br>**40 jóvenes · ≥ 50 % mujeres** |
**Propuesta de valor.** Convertir la proximidad en resultados medibles: empleo, contratos y pymes más resilientes, con un único instrumento de seguimiento —el EuroAfrica Bridge Passport— y gobernanza bilateral.
**Impacto previsto 2027:** 116 beneficiarios únicos · 40 reuniones B2B · 10 ofertas de prácticas · informe de impacto auditado.
**Presupuesto:** piloto {k(P)} · **estratégico {k(S)}** · internacional {k(I)}.
**Socios buscados (ninguno confirmado):** Fundación Tanger Med · universidades y escuelas de Tánger-Tetuán · OFPPT · Technopark · empresas logísticas, tecnológicas e industriales · cooperación española y europea.
**Calendario:** alianzas ene–mar · convocatorias abr–jun · ejecución jul–nov · Summit 25–26/11/2027.
> !Llamada a la colaboración
> Buscamos tres socios ancla y ocho empresas comprometidas antes del 31/03/2027. Fundación EuroÁfrica · Palma · {data.FOUNDATION['web']}
""")
    d.save(OUT("02_EXECUTIVE_SUMMARIES", "ONE_PAGE_STRATEGIC_BRIEF_ES.docx"))

# ------------------------------------------------------------ TANGER MED DOSSIER (FR)
def tanger_med():
    d = Doc("Dossier d'alliance stratégique", "Fondation EuroÁfrica – Fondation Tanger Med · 2027–2030", lang="fr",
            audience="Direction générale de la Fondation Tanger Med", status="Version 1.0 · décembre 2026 · document de travail")
    d.cover(kicker="EUROAFRICA BRIDGE · PROPOSITION DE PARTENARIAT")
    d.md(f"""
# 1. Objet
Ce dossier propose à la Fondation Tanger Med une alliance stratégique 2027–2030 autour du programme **EUROAFRICA BRIDGE**. Il ne s'agit pas d'une demande de financement isolée : la Fondation EuroÁfrica apporte des capacités complémentaires —réseau d'entreprises espagnoles et baléares, méthodologie d'accélération bidirectionnelle, accès à la coopération espagnole et européenne, mobilité— au service des priorités territoriales de la Fondation Tanger Med.
> !Statut
> Proposition de travail. Aucun engagement n'a été pris par l'une ou l'autre partie. Les informations sur la Fondation Tanger Med proviennent de sources publiques (tangermed.ma, consultées le {data.CONSULT}) et doivent être validées avec ses équipes.
# 2. Ce que nous avons compris de la Fondation Tanger Med
- Champs d'action : éducation, santé, formation et insertion, infrastructures de base et activités socioculturelles, avec un ancrage fort dans la province de Fahs Anjra.
- Initiatives récentes (2025) : journées d'orientation avec la Cité des Métiers et des Compétences de Tanger (OFPPT), « Girls' Day » avec la GIZ (≈ 60 lycéennes), soutien à l'insertion professionnelle de jeunes autistes, programme d'assistants de vie scolaire, Grand Prix Tanger Med de l'Excellence.
- Écosystème numérique : campus 1337 MED avec l'UM6P (Tétouan, 2022) et nouvel accord du 29/07/2025 incluant l'AI Tanger Med Program.
**Lecture :** la Fondation agit fortement en amont (orientation, scolarité, formation). EUROAFRICA BRIDGE peut prolonger cette action **en aval** : insertion avec des entreprises, ouverture internationale, entrepreneuriat technologique.
# 3. Besoins auxquels EuroÁfrica peut répondre sans duplication
| Besoin territorial (hypothèse à valider) | Réponse EUROAFRICA BRIDGE | Ce que nous ne faisons pas |
|---|---|---|
| Transformer l'orientation en insertion | Talent Bridge : parcours 80–120 h connectés à des entreprises, stages formalisés | Remplacer l'offre OFPPT/CMC |
| Ouvrir les jeunes à l'international | Mobilité courte encadrée vers l'Espagne, mentors espagnols | Promettre des visas ou des emplois |
| Valoriser les talents numériques (1337 MED) | Cyber Bridge : défis réels de cyber-résilience logistique | Créer une école de code |
| Favoriser l'entrepreneuriat technologique | Venture Bridge : accès au marché espagnol, Soft Landing | Concurrencer le Technopark |
| Égalité femmes-hommes | Women in Tomorrow's Industries (≥ 50 % de femmes) | — |
| Financements complémentaires | Montage Erasmus+, AECID, coopération des Baléares | — |
# 4. Proposition gagnant-gagnant
| Apports Fondation Tanger Med | Apports Fondation EuroÁfrica |
|---|---|
| Ancrage territorial, sélection des bénéficiaires, espaces, accès aux entreprises de la plateforme, cofinancement | Direction exécutive du programme, réseau espagnol et européen, méthodologie, mobilité, recherche de financements, mesure d'impact |
| **Bénéfices pour Tanger Med** | **Bénéfices pour EuroÁfrica** |
| Résultats mesurables sur son territoire, visibilité internationale, nouvelles alliances, rapport d'impact | Partenaire d'ancrage, crédibilité, plateforme pluriannuelle |
# 5. Trois modalités de collaboration
| | 1 · Partenaire institutionnel | 2 · Partenaire stratégique et cofinanceur | 3 · Partenaire fondateur de la plateforme |
|---|---|---|---|
| Apports | Soutien institutionnel, diffusion, espaces | Cofinancement annuel, espaces, défis, mentors | Cofinancement pluriannuel 2027–2030 et co-conception |
| Responsabilités | Participation au conseil consultatif | Co-pilotage du Talent Bridge sur le territoire ; sélection conjointe | Co-présidence du Comité stratégique ; co-titularité des résultats |
| Gouvernance | Voix consultative | Voix délibérative au Comité stratégique | Voix délibérative, co-présidence, droit de veto territorial |
| Financement indicatif | 0 € en numéraire | 30 000–45 000 €/an ({mad(30000)}–{mad(45000)}) | 60 000–90 000 €/an ({mad(60000)}–{mad(90000)}) |
| Communication | Mention « avec le soutien de » | Co-branding Talent Bridge et Summit | « En alliance avec la Fondation Tanger Med » sur tout le programme |
| Bénéfices | Visibilité | Résultats territoriaux + réseau espagnol + rapports | Plateforme euro-africaine propre à horizon 2030 |
**Recommandation :** démarrer en **modalité 2** en 2027, avec une clause d'évolution vers la modalité 3 après le Go/No-Go de fin d'année.
# 6. Résultats vérifiables proposés (2027, scénario stratégique)
40 jeunes formés (≥ 50 % de femmes) · 10 offres de stage formalisées · 6 mobilités · 60 participants au bootcamp · 6 prototypes · 8 startups accompagnées · 40 rendez-vous B2B · rapport d'impact avec évaluation externe · tableau de bord trimestriel partagé.
# 7. Gouvernance et direction du programme
Comité stratégique bilatéral (co-présidence selon modalité) · Direction exécutive assurée par la Fondation EuroÁfrica (budgétisée) · comités techniques par axe · comité financier avec membre indépendant · audit externe. Chaque partie contracte et paie dans sa juridiction ; comptabilité séparée du programme.
# 8. Calendrier proposé
| Date | Étape |
|---|---|
| Janvier–février 2027 | Réunion exploratoire et groupe de travail conjoint |
| Février 2027 | Protocole d'accord (MoU) |
| 31/03/2027 | Décision Go/No-Go et choix du scénario |
| Avril–juin 2027 | Diagnostic territorial, appels à candidatures |
| Juillet–novembre 2027 | Exécution des trois axes |
| 25–26/11/2027 | EuroAfrica Innovation & Impact Summit (Tanger ou Tétouan) |
| Décembre 2027 | Rapport d'impact et plan 2028 |
# 9. Demande concrète pour la première réunion
1. Valider les complémentarités et les éventuels chevauchements.
2. Désigner un interlocuteur technique.
3. Constituer un groupe de travail conjoint de 6 semaines.
4. Indiquer la modalité de collaboration envisageable et le calendrier budgétaire de la Fondation.
> !Contact
> Présidence de la Fondation EuroÁfrica · {data.FOUNDATION['seat']} · {data.FOUNDATION['web']}
""")
    d.save(OUT("04_TANGER_MED_PARTNERSHIP", "DOSSIER_ALLIANCE_FONDATION_TANGER_MED_FR.docx"))

# ------------------------------------------------------------ CORPORATE DOSSIER + SPONSORSHIP
SPONSOR_TIERS = f"""
| Nivel | Aportación | Contrapartidas | Retorno medible |
|---|---|---|---|
| **Bridge Founder** | 15.000 € (o equivalente en especie hasta 40 %) | Reto propio en Cyber Bridge, asiento en Consejo Asesor, presencia destacada en Summit, 2 mentores, acceso prioritario a perfiles Talent, Strait Resilience Index personalizado | Informe de resultados del reto, perfiles entrevistados, leads de startups |
| **Bridge Partner** | 8.000 € | Reto propio o Reverse Pitch, logotipo en eje elegido, 1 mentor, acceso a perfiles | Informe del eje, reuniones con startups |
| **Bridge Supporter** | 3.000 € | Mención en web y Summit, participación en jurado, acceso a Demo Day | Informe anual de impacto |
| **En especie** | Espacios, licencias, viajes, mentoría | Reconocimiento proporcional al valor | Certificado de aportación |
Formalización recomendada: **convenio de colaboración empresarial en actividades de interés general** (art. 25 Ley 49/2002, sin contraprestación publicitaria en sentido estricto) o **contrato de patrocinio publicitario** (sujeto a IVA). La elección tiene efectos fiscales distintos [[REVISIÓN LEGAL]]. Para empresas marroquíes: acuerdo de mecenazgo conforme a la normativa marroquí, a validar con asesor local.
"""

def corporate():
    d = Doc("Dossier para empresas y patrocinadores", "Talento, innovación aplicada y acceso a mercados a ambos lados del Estrecho",
            audience="Direcciones generales, RSC, RR. HH. y tecnología de empresas")
    d.cover()
    d.md(f"""
# 1. Por qué debería interesarle
Su empresa opera, compra, vende o recluta a ambos lados del Estrecho, o quiere hacerlo. EUROAFRICA BRIDGE le ofrece tres cosas concretas:
1. **Soluciones a problemas reales**: plantee un reto de ciberresiliencia o de negocio y equipos binacionales y startups trabajarán en él.
2. **Talento pre-formado**: acceso prioritario a jóvenes formados en competencias digitales, logística, ciberseguridad e idiomas.
3. **Acceso a mercado**: conexión con startups y empresas del otro país, misiones comerciales y agenda B2B.
# 2. Formas de participar
| Modalidad | Qué aporta su empresa | Qué recibe |
|---|---|---|
| Reto Cyber | Escenario anonimizado (nunca accesos reales) y un mentor | Prototipos y recomendaciones aplicables |
| Reverse Pitch | Un problema de negocio | Propuestas de startups seleccionadas; posibilidad de piloto |
| Mentoría Executive Twin | 10–20 h de un directivo | Red y conocimiento de un nuevo mercado |
| Prácticas | Plazas formalizadas por escrito | Talento evaluado y acompañado |
| Misión inversa | Participación en misión a Tánger-Tetuán | Agenda con clientes, socios e instituciones |
| Patrocinio | Aportación económica o en especie | Visibilidad y retorno según nivel |
# 3. Niveles de patrocinio
{SPONSOR_TIERS}
# 4. Garantías
Indicadores verificables y publicados · uso de logotipos solo con acuerdo firmado · confidencialidad (NDA) para retos · protección de datos conforme al RGPD y a la Ley 09-08 · auditoría externa del programa.
# 5. Calendario de oportunidades 2027
Retos Cyber: definición mayo–junio, bootcamp 22–24/10 · Reverse Pitch: semana 5 de Venture (agosto) · Misión inversa: 20–24/09 · Prácticas: desde diciembre · Summit y Demo Day: 25–26/11.
# 6. Próximo paso
Una llamada de 20 minutos para identificar la modalidad adecuada y, si procede, una carta de compromiso no vinculante antes del 31/03/2027.
""")
    d.save(OUT("05_CORPORATE_PARTNERSHIPS", "DOSSIER_EMPRESAS_PATROCINADORES_ES.docx"))
    d = Doc("Propuesta de patrocinio", "EUROAFRICA BRIDGE 2027 · niveles, contrapartidas y formalización", audience="Empresas patrocinadoras")
    d.cover()
    d.md(f"""
# Propuesta de patrocinio 2027
EUROAFRICA BRIDGE busca entre 4 y 10 empresas para cubrir {eur(data.FUNDING[2][4])} del escenario estratégico ({eur(S)}). Todas las aportaciones se destinan al programa y se rinden en el informe anual con auditoría externa.
{SPONSOR_TIERS}
# Destino de los fondos (escenario estratégico)
""")
    d.table(axis_table(), widths=[6.6, 3.3, 3.3, 3.3])
    d.md("""
# Compromisos de la Fundación EuroÁfrica
- Informe de resultados del eje patrocinado en un máximo de 30 días tras su cierre.
- Uso de la marca del patrocinador solo en los términos firmados.
- Contabilidad separada y certificado de donación o factura, según la modalidad.
- Derecho de la empresa a revisar materiales donde aparezca su marca.
# Siguiente paso
Firma de carta de compromiso (plantilla en 08_LEGAL_AND_GOVERNANCE) y, posteriormente, del acuerdo de patrocinio o convenio de colaboración empresarial.
""")
    d.save(OUT("05_CORPORATE_PARTNERSHIPS", "PROPUESTA_PATROCINIO_2027_ES.docx"))

def academic():
    d = Doc("Dossier académico y tecnológico", "Formación, investigación aplicada, movilidad y transferencia",
            audience="Universidades, escuelas de ingeniería, centros de FP y centros tecnológicos")
    d.cover()
    d.md(f"""
# 1. Propuesta para instituciones académicas
EUROAFRICA BRIDGE ofrece a universidades y centros de ambos países un marco de colaboración con retos reales de empresas, estudiantes binacionales y resultados medibles. Su papel garantiza el **rigor académico** del programa.
# 2. Roles posibles
| Rol | Contenido | Instituciones objetivo (sin compromiso) |
|---|---|---|
| Socio académico de Cyber Bridge | Diseño de la formación preparatoria, jurado, evaluación pre/post, sede | ENSA Tánger, Universidad Abdelmalek Essaâdi, UIB |
| Socio tecnológico | Escuela de programación entre pares, retos, mentores | 1337 MED (UM6P) |
| Socio de FP | Itinerarios de Talent, reconocimiento de competencias, candidatura Erasmus+ CB VET | OFPPT – Cité des Métiers et des Compétences TTA; centros de FP de Baleares |
| Socio de investigación | Strait Resilience Index, evaluación de impacto, publicaciones | Grupos de investigación en ciberseguridad, logística y economía |
| Socio de movilidad | Acogida de visitas de estudio, profesorado visitante | Universidades españolas y marroquíes |
# 3. Beneficios
Proyectos reales para estudiantes · co-certificación de aprovechamiento (sujeta a convenio) · datos para investigación aplicada con consentimiento · visibilidad internacional · base para candidaturas Erasmus+ y Horizon Europe a partir de 2028.
# 4. Aportaciones solicitadas
Un responsable académico por eje · difusión de convocatorias · espacios (en especie) · participación en jurados y comités técnicos · evaluación pre/post.
# 5. Garantías de calidad
Rúbricas públicas · evaluación externa · protección de datos y consentimiento informado · código ético · igualdad.
# 6. Investigación aplicada propuesta
1. **Strait Resilience Index**: diagnóstico anónimo de 30 pymes logísticas.
2. **Brecha de competencias digitales en logística del Estrecho**: estudio con empleadores (diagnóstico territorial de Talent).
3. **Evaluación de impacto de la movilidad corta en la empleabilidad**: cohortes 2027–2030.
# 7. Próximo paso
Firma de carta de adhesión institucional y designación de un responsable académico antes del 31/03/2027.
""")
    d.save(OUT("06_ACADEMIC_PARTNERSHIPS", "DOSSIER_ACADEMICO_TECNOLOGICO_ES.docx"))

# ------------------------------------------------------------ OPERATIONS MANUAL
def manual():
    d = Doc("Manual de ejecución de los tres ejes", "Procedimientos, plantillas y listas de comprobación", audience="Equipo de dirección y coordinación")
    d.cover()
    d.md("""
# 1. Principios operativos
1. Nada se comunica como confirmado sin documento firmado.
2. Todo participante se registra con ID Passport antes de su primera actividad.
3. Ningún gasto sin presupuesto aprobado y doble firma por encima de 5.000 €.
4. Seguridad primero: entornos aislados en Cyber, seguros en todas las actividades, protocolo de salvaguarda.
5. Evidencia de cada resultado en el expediente de la actividad.
# 2. Ciclo de cada actividad
| Fase | Tareas | Responsable | Evidencia |
|---|---|---|---|
| Preparación | Ficha de actividad, presupuesto, riesgos, seguros, espacio | Coordinador de eje | Ficha aprobada |
| Convocatoria | Bases, difusión ES/FR/AR, formulario con consentimiento | Coordinador + comunicación | Bases publicadas |
| Selección | Puntuación, comité, resolución motivada, lista de reserva | Comité de selección | Acta |
| Ejecución | Hojas de firma, registro Passport, fotos con consentimiento | Coordinador | Expediente |
| Evaluación | Encuesta, test pre/post, rúbrica | Evaluador | Informe |
| Cierre | Justificación económica, informe, actualización del dashboard | Gestión financiera | Cierre contable |
# 3. Cyber Bridge – lista de comprobación
- [ ] Retos validados y anonimizados por la empresa (NDA firmado)
- [ ] Cyber range aislado probado 15 días antes; prueba de no conectividad externa
- [ ] Reglas de compromiso firmadas por todos los participantes y mentores
- [ ] Seguro de accidentes y RC contratado
- [ ] Plan de descanso nocturno y supervisión permanente
- [ ] Protocolo sanitario y de evacuación del espacio
- [ ] Rúbrica publicada antes del evento
- [ ] Plan de acompañamiento de prototipos firmado con empresa ancla
# 4. Venture Bridge – plantilla Passport to Market
| Sección | Contenido mínimo |
|---|---|
| 1. Mercado objetivo | Tamaño, segmentos, tendencias, fuentes |
| 2. Clientes potenciales | 20 organizaciones con decisor tipo y motivo |
| 3. Competencia | 5 competidores, diferenciación |
| 4. Regulación | Licencias, protección de datos, fiscalidad, contratación pública |
| 5. Estrategia comercial | Canal, precio, propuesta de piloto |
| 6. Agenda | Reuniones confirmadas con fecha |
| 7. Implantación | Filial, socio, distribuidor o venta directa; costes |
| 8. Indicadores | Reuniones, pilotos, LOI, contratos, ingresos a 6/12 meses |
# 5. Talent Bridge – lista de comprobación
- [ ] Diagnóstico territorial validado por el comité técnico
- [ ] Convocatoria trilingüe con criterios publicados y cuota de mujeres
- [ ] Ayudas de transporte y manutención definidas
- [ ] Mentores asignados y formados (código ético firmado)
- [ ] Prácticas solo con documento firmado por empresa
- [ ] Movilidad: cartas de invitación ≥ 10 semanas antes, seguro con repatriación, plan B virtual
- [ ] Protocolo de salvaguarda y canal de denuncias comunicado
- [ ] Test pre/post y encuesta de inserción a 6 meses programada
# 6. Gestión financiera
Contabilidad analítica por eje y escenario · tesorería mensual · pagos en Marruecos por entidad local o cuenta del socio cuando sea posible · archivo de justificantes 6 años · informe trimestral al Comité Financiero.
# 7. Protección de datos
Registro de actividades de tratamiento · base jurídica: consentimiento y ejecución de la relación de participación · minimización · conservación limitada · contratos de encargo con proveedores · procedimiento de brechas en 72 h (RGPD) · consulta a CNDP para transferencias desde Marruecos [[REVISIÓN LEGAL]].
# 8. Comunicación
Revisión de todo material por la Dirección Ejecutiva · logos de socios solo con autorización escrita · imágenes de personas solo con consentimiento · cifras con fuente.
""")
    d.save(OUT("09_OPERATIONAL_PLANNING", "MANUAL_EJECUCION_TRES_EJES_ES.docx"))

def reports():
    d = Doc("Modelos de informe de impacto", "Informe trimestral e informe anual", audience="Comité Estratégico, financiadores")
    d.cover()
    d.md("""
# A. Informe trimestral (máx. 4 páginas)
**Periodo:** T__ 2027 · **Fecha:** __/__/____ · **Elaborado por:** Dirección Ejecutiva
## 1. Resumen del trimestre (5 líneas)
## 2. Avance por eje
| Eje | Actividades previstas | Realizadas | Desviación | Medida correctora |
|---|---|---|---|---|
| Cyber | | | | |
| Venture | | | | |
| Talent | | | | |
## 3. Indicadores
| Código | Indicador | Meta anual | Acumulado | % | Semáforo |
|---|---|---|---|---|---|
| K01 | Participantes Talent | 40 | | | |
| K13 | Reuniones B2B | 40 | | | |
| K16 | Socios ancla con convenio | 3 | | | |
| K21 | Beneficiarios únicos | 116 | | | |
## 4. Ejecución presupuestaria
| Bloque | Presupuesto | Ejecutado | % | Comentario |
|---|---|---|---|---|
## 5. Riesgos activados y decisiones necesarias
## 6. Historia de impacto (con consentimiento)
# B. Informe anual de impacto (12–16 páginas)
1. Mensaje de la Presidencia y del socio ancla.
2. El año en cifras (beneficiarios únicos, mujeres, prácticas, pilotos, contratos).
3. Resultados por eje con evidencias.
4. Evaluación externa: metodología, hallazgos, limitaciones.
5. Contribución a los ODS 4, 5, 8, 9, 10 y 17.
6. Socios y financiadores (solo confirmados).
7. Estado financiero auditado del programa.
8. Lecciones aprendidas y plan del año siguiente.
9. Anexo: fichas de indicadores con fuentes de verificación.
""")
    d.save(OUT("12_IMPACT_AND_KPIS", "MODELOS_INFORME_TRIMESTRAL_Y_ANUAL_ES.docx"))

if __name__ == "__main__":
    exec_summaries(); concept_note(); one_page(); tanger_med(); corporate(); academic(); manual(); reports()
    print("ok")
