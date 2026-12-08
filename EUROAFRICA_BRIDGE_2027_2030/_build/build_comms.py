# -*- coding: utf-8 -*-
import os, data
from lib_docx import Doc, ROOT
from content_common import *

F = data.FOUNDATION; S = T["S"]["total"]; P = T["P"]["total"]; I = T["I"]["total"]
OUT = lambda f, n: os.path.join(ROOT, f, n)
SIGN_ES = f"{F['president']}\nPresidente · Fundación EuroÁfrica\n{F['seat']} · {F['web']}"
SIGN_FR = f"{F['president']}\nPrésident · Fondation EuroÁfrica\n{F['seat']} · {F['web']}"
SIGN_EN = f"{F['president']}\nPresident · EuroÁfrica Foundation\n{F['seat']} · {F['web']}"

# (id, recipient, lang, subject, body, attachments)
EMAILS = [
 ("E01", "Fundación Tanger Med – Dirección General", "fr", "EUROAFRICA BRIDGE 2027–2030 – proposition d'alliance stratégique avec la Fondation Tanger Med",
  "Madame, Monsieur le Directeur général,\n\nLa Fondation EuroÁfrica, basée à Palma et active entre l'Espagne et le Maroc depuis 2019, prépare le lancement en 2027 du programme EUROAFRICA BRIDGE, qui vise à transformer le Détroit en un corridor de talents, d'innovation et de prospérité partagée.\n\nNous avons étudié avec attention l'action de la Fondation Tanger Med en matière d'orientation, de formation et d'insertion, notamment à Fahs Anjra, ainsi que son partenariat avec l'UM6P autour de 1337 MED. Notre proposition se veut complémentaire : prolonger cette action vers l'insertion avec des entreprises espagnoles, la mobilité encadrée et l'entrepreneuriat technologique, avec un dispositif de mesure d'impact partagé.\n\nNous vous proposons une réunion de travail de 45 minutes, en présentiel à Tanger ou en visioconférence, au cours des semaines du 11 ou du 18 janvier 2027, afin de valider les complémentarités et, le cas échéant, de constituer un groupe de travail conjoint.\n\nVous trouverez ci-joint une note de synthèse en français. Aucun engagement n'est attendu à ce stade.\n\nVeuillez agréer, Madame, Monsieur le Directeur général, l'expression de notre haute considération.",
  "Résumé exécutif FR; Dossier d'alliance FR"),
 ("E02", "ENSA Tánger – Dirección", "fr", "Proposition de partenariat académique – EUROAFRICA CYBER BRIDGE 2027",
  "Madame, Monsieur le Directeur,\n\nLa Fondation EuroÁfrica organise en octobre 2027 le premier bootcamp binational de cyber-résilience appliquée à la logistique et à l'industrie, réunissant 60 étudiants et jeunes professionnels espagnols et marocains autour de défis réels d'entreprises, dans un environnement de simulation isolé.\n\nNous souhaiterions associer l'ENSA Tanger comme partenaire académique : co-conception de la formation préparatoire, participation au jury, évaluation et, si possible, accueil de l'événement. En retour, vos étudiants accéderaient à des défis réels, à des mentors internationaux et à un certificat conjoint d'assiduité (sous réserve de convention).\n\nSeriez-vous disponible pour un échange de 30 minutes en janvier 2027 ?\n\nCordialement,", "Dossier académique; Résumé exécutif FR"),
 ("E03", "1337 MED – Dirección del campus", "fr", "EUROAFRICA BRIDGE – défis industriels réels et mentors internationaux pour les étudiants de 1337 MED",
  "Bonjour,\n\nNous préparons EUROAFRICA BRIDGE 2027, un programme Espagne–Maroc qui relie talents, startups et entreprises du Détroit. Son bootcamp de 48 h (octobre 2027) propose des défis réels de cyber-résilience pour des PME logistiques, en environnement isolé.\n\nLa pédagogie par projets de 1337 MED et le récent accord UM6P–Tanger Med autour de défis industriels nous semblent très proches de cette approche. Nous aimerions explorer : la participation d'étudiants de 1337 MED, la possibilité d'accueillir l'événement et la présence de mentors issus du campus.\n\nPourrions-nous fixer un appel de 30 minutes en janvier ?\n\nBien cordialement,", "Résumé exécutif FR"),
 ("E04", "Technopark Tanger (MITC) – Dirección", "fr", "Venture Bridge 2027 – accès au marché espagnol pour les startups du Technopark Tanger",
  "Madame, Monsieur,\n\nLe programme EUROAFRICA BRIDGE, porté par la Fondation EuroÁfrica, lancera en 2027 Venture Bridge : 16 semaines d'accélération orientées vers des opportunités commerciales vérifiables en Espagne (Passport to Market, mentors exécutifs, Soft Landing à Palma). Le programme est bidirectionnel et prévoit également une mission d'entreprises espagnoles à Tanger.\n\nNous souhaiterions que le Technopark Tanger diffuse l'appel à candidatures auprès de ses startups et puisse accueillir la mission inverse de septembre 2027. Nous serions heureux d'en discuter lors d'un appel de 30 minutes.\n\nCordialement,", "Résumé exécutif FR"),
 ("E05", "Autoridades marroquíes – Wilaya / Conseil de la Région TTA", "fr", "Présentation du programme EUROAFRICA BRIDGE 2027–2030 – coopération Espagne–Maroc",
  "Monsieur le Wali / Monsieur le Président,\n\nNous avons l'honneur de porter à votre connaissance le programme EUROAFRICA BRIDGE 2027–2030, initié par la Fondation EuroÁfrica, qui vise à renforcer l'employabilité des jeunes —en particulier des jeunes femmes—, l'innovation et la coopération économique entre la région Tanger-Tétouan-Al Hoceïma et l'Espagne.\n\nLe programme est conçu en complémentarité avec les dispositifs existants (OFPPT, Cités des Métiers et des Compétences, Technopark, 1337 MED) et repose sur des indicateurs d'impact publics.\n\nNous sollicitons l'honneur d'une audience afin de vous présenter le programme et de recueillir vos orientations.\n\nVeuillez agréer, l'expression de notre très haute considération.", "Résumé exécutif FR"),
 ("E06", "AECID – OTC Marruecos / Govern de les Illes Balears", "es", "EUROAFRICA BRIDGE 2027–2030: programa de empleabilidad e innovación España–Marruecos",
  "Estimado/a [nombre y cargo — verificar]:\n\nLa Fundación EuroÁfrica, con sede en Palma, prepara el lanzamiento en 2027 de EUROAFRICA BRIDGE, un programa que conecta talento joven, startups y pymes de España y Marruecos mediante tres ejes: ciberresiliencia aplicada, aceleración empresarial bidireccional y empleabilidad con perspectiva de género.\n\nNos gustaría presentarles el programa y recibir orientación sobre su encaje con las prioridades de la Cooperación Española y, en su caso, con las convocatorias previstas para 2027.\n\nAdjuntamos la nota conceptual. ¿Sería posible una reunión de 30 minutos en enero?\n\nUn cordial saludo,", "Concept Note ES"),
 ("E07", "Universidades españolas (UIB y otras)", "es", "Propuesta de colaboración académica – EUROAFRICA BRIDGE 2027",
  "Estimado/a Vicerrector/a de Internacionalización:\n\nEUROAFRICA BRIDGE ofrece a universidades españolas y marroquíes retos reales de empresas, equipos binacionales y movilidad, en ciberseguridad, emprendimiento y empleabilidad. Buscamos socios académicos para la evaluación, la co-certificación de aprovechamiento y la investigación aplicada (Strait Resilience Index), con vistas también a candidaturas Erasmus+ a partir de 2028.\n\n¿Podríamos mantener una conversación de 30 minutos en enero?\n\nUn cordial saludo,", "Dossier académico"),
 ("E08", "Empresas industriales y logísticas", "es", "Un reto real de ciberresiliencia para su cadena de suministro – EUROAFRICA BRIDGE 2027",
  "Estimado/a [nombre]:\n\nEn octubre de 2027, 60 jóvenes ingenieros y profesionales de España y Marruecos trabajarán durante 48 horas sobre retos reales de ciberresiliencia de la logística y la industria del Estrecho, en un entorno de simulación aislado.\n\nLe proponemos que su empresa aporte un reto (anonimizado, sin accesos reales) y un mentor. A cambio recibirá prototipos y recomendaciones aplicables, acceso prioritario a talento evaluado y visibilidad en el EuroAfrica Innovation & Impact Summit.\n\n¿Le parece bien una llamada de 20 minutos?\n\nUn saludo cordial,", "Dossier empresas"),
 ("E09", "Empresas tecnológicas", "es", "Startups, talento y mercado marroquí – EUROAFRICA BRIDGE 2027",
  "Estimado/a [nombre]:\n\nEUROAFRICA BRIDGE conecta empresas tecnológicas españolas con el ecosistema de Tánger-Tetuán: startups con soluciones en ciberseguridad, IA y logística inteligente, talento formado y una misión empresarial a Tánger en septiembre de 2027.\n\nBuscamos empresas que participen como mentores Executive Twin, en el Reverse Pitch o como patrocinadoras. ¿Podemos hablar 20 minutos?\n\nUn saludo,", "Dossier empresas"),
 ("E10", "Financiadores internacionales – Delegación UE en Marruecos", "en", "EUROAFRICA BRIDGE 2027–2030 – Spain–Morocco youth employability and innovation programme",
  "Dear [name and title — to be verified],\n\nThe EuroÁfrica Foundation (Palma, Spain) is launching EUROAFRICA BRIDGE in 2027, a results-driven Spain–Morocco programme combining applied cyber-resilience, two-way startup acceleration and youth employability with a strong gender focus, in the Tangier-Tetouan-Al Hoceima region.\n\nWe would welcome a short technical meeting to understand how the programme could best align with EU priorities in Morocco (Talent Partnership, skills and digital agendas) and with upcoming Erasmus+ capacity-building calls.\n\nPlease find attached our executive summary.\n\nKind regards,", "Executive Summary EN"),
 ("E11", "Patrocinadores", "es", "Propuesta de patrocinio EUROAFRICA BRIDGE 2027 – retorno medible",
  "Estimado/a [nombre]:\n\nLe presentamos la propuesta de patrocinio de EUROAFRICA BRIDGE 2027, con tres niveles (3.000 €, 8.000 € y 15.000 €) y contrapartidas medibles: reto propio, acceso prioritario a talento, presencia en el Summit e informe de resultados auditado.\n\nTodas las aportaciones se destinan al programa y pueden formalizarse como convenio de colaboración empresarial (Ley 49/2002) o patrocinio publicitario.\n\n¿Le parece bien una reunión de 20 minutos para valorar el encaje?\n\nUn cordial saludo,", "Propuesta de patrocinio"),
]

def letters_and_emails():
    d = Doc("Cartas institucionales personalizadas", "Borradores para revisión y firma – NO ENVIAR sin autorización de Presidencia", audience="Uso interno")
    d.cover(tags=["PENDIENTE"])
    for e in EMAILS:
        sign = {"es": SIGN_ES, "fr": SIGN_FR, "en": SIGN_EN}[e[2]]
        d.md(f"# {e[0]} · {e[1]}\n**Idioma:** {e[2].upper()} · **Asunto:** {e[3]} · **Adjuntos:** {e[5]}\n[Membrete Fundación EuroÁfrica] · Palma, [fecha]\n**Destinatario:** [Nombre y cargo – verificar en fuente oficial antes del envío]")
        for para in e[4].split("\n\n"): d.md(para.replace("\n", " "))
        d.md(sign.replace("\n", " · ")); d.pagebreak()
    d.save(OUT("11_COMMUNICATION", "CARTAS_INSTITUCIONALES_PERSONALIZADAS.docx"))
    # plain-text email drafts
    lines = ["# Correos de contacto · borradores (NO ENVIAR sin autorización)\n",
             "Estado: preparados para revisión. Completar destinatario verificado y adjuntos. Seguimiento: recordatorio a los 7 días hábiles; llamada a los 12.\n"]
    for e in EMAILS:
        sign = {"es": SIGN_ES, "fr": SIGN_FR, "en": SIGN_EN}[e[2]]
        lines += [f"\n---\n\n## {e[0]} · {e[1]} ({e[2].upper()})\n", f"**Para:** [verificar]  \n**Asunto:** {e[3]}  \n**Adjuntos:** {e[5]}\n", e[4], "\n" + sign.replace("\n", "  \n")]
    lines += ["\n---\n\n## Mensaje corto LinkedIn (ES)\nHola [nombre]: en la Fundación EuroÁfrica preparamos EUROAFRICA BRIDGE 2027, un programa España–Marruecos de ciberresiliencia, aceleración y empleabilidad con resultados medibles. Creo que [entidad] podría encajar como [rol]. ¿Te parece si lo comentamos 20 minutos en enero?\n",
              "## Message court LinkedIn (FR)\nBonjour [nom], la Fondation EuroÁfrica prépare EUROAFRICA BRIDGE 2027, un programme Espagne–Maroc de cyber-résilience, d'accélération et d'employabilité aux résultats mesurables. [Entité] pourrait y trouver sa place comme [rôle]. Seriez-vous disponible 20 minutes en janvier ?\n",
              "## WhatsApp de seguimiento (ES)\nBuenos días, [nombre]. Le escribo de parte de la Fundación EuroÁfrica para confirmar si recibió nuestra propuesta sobre EUROAFRICA BRIDGE. Quedo a su disposición para una breve llamada. Gracias.\n"]
    open(OUT("11_COMMUNICATION", "CORREOS_Y_MENSAJES_CONTACTO.md"), "w").write("\n".join(lines))
    d = Doc("Correos y mensajes de contacto", "Borradores – NO ENVIAR sin autorización", audience="Uso interno")
    d.md("\n".join(l for l in lines if not l.startswith("---")).replace("  \n", " · "))
    d.save(OUT("11_COMMUNICATION", "CORREOS_Y_MENSAJES_CONTACTO.docx"), pdf=False)

def press():
    d = Doc("Dossier de prensa", "EUROAFRICA BRIDGE 2027–2030", audience="Medios de comunicación españoles, marroquíes e internacionales")
    d.cover()
    d.md(f"""
# Nota de prensa (borrador · embargo hasta autorización)
**La Fundación EuroÁfrica presenta EUROAFRICA BRIDGE, un programa para convertir el Estrecho en un corredor de talento e innovación**
*Palma / Tánger, [fecha].* La Fundación EuroÁfrica ha presentado EUROAFRICA BRIDGE 2027–2030, un programa de cooperación entre España y Marruecos que combina ciberresiliencia aplicada, aceleración de startups y empleabilidad juvenil con perspectiva de género.
El programa arrancará en 2027 con tres ejes: **Cyber Bridge**, un bootcamp binacional de 48 horas en el que equipos de jóvenes resolverán retos reales de ciberseguridad de pymes logísticas en un entorno de simulación; **Venture Bridge**, una aceleradora de 16 semanas para que startups de ambos países consigan clientes en el otro mercado; y **Talent Bridge**, itinerarios de formación, mentoría y prácticas con al menos un 50 % de mujeres.
«No queremos administrar la proximidad, queremos construir capacidades juntos», señala {F['president']}, presidente de la Fundación EuroÁfrica. [Cita a validar por el portavoz.]
El programa publicará trimestralmente sus indicadores de resultados y culminará en noviembre de 2027 con el EuroAfrica Innovation & Impact Summit.
[Párrafo de socios: incluir solo entidades con acuerdo firmado.]
**Sobre la Fundación EuroÁfrica.** Constituida en Palma en 2019 e inscrita en el Registro de Fundaciones del Ministerio de Justicia (n.º 2479JUS), promueve la relación entre países africanos y europeos en igualdad de oportunidades a través de programas empresariales, sociales, culturales y formativos.
# Datos clave
| | |
|---|---|
| Duración | 2027–2030 (piloto 2027) |
| Territorio | Tánger-Tetuán-Alhucemas · Illes Balears · España |
| Beneficiarios 2027 | Hasta {sum(data.BENEF['S'].values())} personas (escenario estratégico) |
| Presupuesto 2027 | {k(P)} – {k(I)} según escenario |
| Ejes | Cyber Bridge · Venture Bridge · Talent Bridge |
| Instrumento transversal | EuroAfrica Bridge Passport |
# Preguntas frecuentes para periodistas
- **¿Quién financia?** Se está negociando una financiación mixta (fundaciones, empresas, cooperación pública). Solo se comunicarán socios con acuerdo firmado.
- **¿Se garantiza empleo o visados?** No. El programa ofrece formación, mentoría y acceso a oportunidades formalizadas por empresas.
- **¿Hay riesgo en los ejercicios de ciberseguridad?** No: se realizan en un entorno aislado, sin acceso a sistemas reales.
# Contacto de prensa
[Nombre] · Fundación EuroÁfrica · [email] · [teléfono]
""")
    d.save(OUT("11_COMMUNICATION", "DOSSIER_PRENSA_ES.docx"))

def scripts():
    d = Doc("Guiones de presentación", "Presentación oral de 10 minutos y elevator pitch de 90 segundos", audience="Presidencia y portavoces")
    d.cover()
    d.md(f"""
# Elevator pitch · 90 segundos
> Catorce kilómetros separan Europa de África. Por el Estrecho pasan cada día mercancías, energía y datos, pero muy pocos proyectos que conecten a las personas que podrían construir algo juntas.
> EUROAFRICA BRIDGE cambia eso con tres programas conectados. En el **Cyber Bridge**, jóvenes españoles y marroquíes resuelven en 48 horas retos reales de ciberseguridad de pymes logísticas. En el **Venture Bridge**, startups de ambos países consiguen clientes en el otro mercado en 16 semanas. Y en el **Talent Bridge**, jóvenes —la mitad mujeres— se forman con empresas, mentores y prácticas.
> No medimos asistentes: medimos pilotos, contratos y empleo. En 2027 queremos llegar a 116 personas, 8 startups y 40 reuniones de negocio, con un presupuesto de unos {k(S)}.
> Buscamos tres socios ancla y ocho empresas. ¿Podemos dedicar 45 minutos a ver si su organización es una de ellas?
# Presentación oral · 10 minutos
| Minuto | Diapositiva | Mensaje | Frase clave |
|---|---|---|---|
| 0:00–1:00 | Portada / el Estrecho | El reto ya no es mover cosas, sino conectar capacidades | «14 km, dos continentes, un mismo futuro» |
| 1:00–2:00 | Problema | Desempleo juvenil (35,8 %; 47,5 % mujeres jóvenes, ETF), escasez de talento digital, startups sin acceso al otro mercado | «El talento existe; falta el puente» |
| 2:00–3:00 | Solución | Tres ejes + Passport | «Un solo itinerario, tres puertas de entrada» |
| 3:00–4:00 | Cyber Bridge | Bootcamp 48 h, retos reales, entorno aislado | «Problemas reales, entorno seguro» |
| 4:00–5:00 | Venture Bridge | Ventas, no formación genérica; bidireccional | «Medimos contratos, no diplomas» |
| 5:00–6:00 | Talent Bridge | 80–120 h, mentoría, prácticas, ≥ 50 % mujeres | «Del aula a la empresa» |
| 6:00–7:00 | Impacto | 116 beneficiarios, indicadores públicos | «Cada cifra será verificable» |
| 7:00–8:00 | Gobernanza y presupuesto | Comité bilateral, escenarios, Go/No-Go | «No gastamos lo que no tenemos» |
| 8:00–9:00 | Propuesta al interlocutor | Modalidad adaptada | «Esto es lo que proponemos para ustedes» |
| 9:00–10:00 | Próximo paso | Compromiso concreto y fecha | «¿Constituimos el grupo de trabajo antes del 26 de febrero?» |
**Consejos:** no leer las diapositivas; adaptar el minuto 8 a cada interlocutor (versiones A–E); llevar la one-page impresa; cerrar siempre con una petición concreta y una fecha.
""")
    d.save(OUT("11_COMMUNICATION", "GUION_10MIN_Y_ELEVATOR_PITCH_90S_ES.docx"))

FAQ = [
 ("¿Por qué EuroÁfrica y no otra organización?", "La Fundación conecta España y Marruecos desde 2019, tiene sede en Baleares (base de soft landing), experiencia en formación de jóvenes y convenios en Tetuán. Aporta red, método y capacidad de coordinación bilingüe."),
 ("Ya tenemos programas de formación. ¿Qué añadís?", "No duplicamos: conectamos la formación existente con empresas españolas, movilidad y mercado. Derivamos talento a 1337 MED, CMC y Technopark y aportamos lo que no cubren: inserción transfronteriza y aceleración bidireccional."),
 ("¿Cuánto cuesta y quién paga?", f"Entre {k(P)} y {k(I)} en 2027 según escenario. Financiación mixta: fundaciones, empresas, cooperación pública y, desde 2028, UE. Ningún financiador por encima del 35 % en 2030."),
 ("¿Por qué remunerar a la dirección ejecutiva?", "Porque un programa de este tamaño no puede ejecutarse con voluntariado. La remuneración se ajusta a la Ley 50/2002 (art. 15.4 y 28) y a precio de mercado, con control del comité financiero."),
 ("¿Qué pasa si no se consigue financiación?", "Hay un lanzamiento mínimo viable y dos puntos Go/No-Go; no se compromete gasto sin respaldo."),
 ("¿Los ejercicios de ciberseguridad son legales y seguros?", "Sí: entorno aislado, reglas de compromiso firmadas, escenarios anonimizados, sin accesos reales."),
 ("¿Garantizáis empleo o visados?", "No. Solo comunicamos oportunidades formalizadas por empresas y acompañamos el trámite de visado sin garantizar el resultado."),
 ("¿Quién es dueño de la marca y los resultados?", "La marca y la metodología son de EuroÁfrica, con licencia de uso a los socios; los resultados conjuntos se comparten; los participantes conservan su propiedad intelectual."),
 ("¿Cómo se evita el doble cómputo?", "ID único del EuroAfrica Bridge Passport; beneficiarios contados una sola vez."),
 ("¿Qué visibilidad tendremos?", "Según modalidad: desde mención como colaborador hasta co-branding de todo el programa («en alianza con»)."),
 ("¿Por qué Tánger y Baleares?", "Tánger concentra un hub industrial-logístico y un ecosistema digital en crecimiento; Baleares es la sede de la Fundación y un entorno idóneo para el soft landing y la economía turística y marítima."),
 ("¿Y después de 2027?", "Convenio marco hasta 2030, segunda sede del bootcamp en Palma en 2028, candidaturas UE y réplica en otro corredor euroafricano en 2029."),
]

def faq():
    d = Doc("Preguntas frecuentes y argumentario de negociación", "Respuestas a objeciones previsibles por interlocutor", audience="Equipo negociador")
    d.cover()
    d.md("# Preguntas frecuentes\n| Pregunta / objeción | Respuesta |\n|---|---|\n" + "\n".join(f"| {q} | {a} |" for q, a in FAQ))
    d.md("""
# Argumentario por interlocutor
| Interlocutor | Su interés principal | Nuestro argumento | Lo que pedimos | Línea roja |
|---|---|---|---|---|
| Fundación Tanger Med | Impacto territorial, reputación, complementariedad | Prolongamos su acción hacia la inserción e internacionalización con medición pública | Modalidad 2 en 2027 | No aceptar ejecución sin dirección y coordinación presupuestadas |
| Empresas | Talento, soluciones, mercado, visibilidad | Retorno medible y concreto | Reto + mentor + patrocinio | No ceder la selección de beneficiarios |
| Universidades | Proyectos reales, internacionalización | Retos y movilidad para sus estudiantes | Responsable académico + espacios | No prometer títulos oficiales |
| Autoridades | Resultados visibles de cooperación | Indicadores públicos, empleo juvenil y femenino | Respaldo institucional | No asociar el programa a posicionamientos políticos |
| Financiadores | Elegibilidad, solidez, sostenibilidad | Marco lógico, gobernanza, cofinanciación | Orientación y cofinanciación | No inflar resultados |
# Concesiones posibles (por orden)
1. Calendario y sede de actividades.
2. Co-branding ampliado al socio.
3. Co-presidencia del Comité Estratégico (solo modalidad 3).
4. Ajuste del número de beneficiarios al presupuesto.
**No negociable:** identidad «impulsado y coordinado por la Fundación EuroÁfrica», dirección ejecutiva presupuestada, titularidad de la marca, indicadores públicos, seguridad de los ejercicios Cyber.
""")
    d.save(OUT("11_COMMUNICATION", "FAQ_ARGUMENTARIO_NEGOCIACION_ES.docx"))

def comms_plan():
    d = Doc("Estrategia de comunicación 2027", "Identidad, canales, calendario, Summit y Awards", audience="Dirección y comunicación")
    d.cover()
    d.md(f"""
# 1. Mensaje central
**Dos orillas, un mismo futuro.** {TAGLINE}
Mensajes de apoyo: (1) resultados antes que eventos; (2) bidireccionalidad; (3) igualdad de oportunidades; (4) seguridad y rigor.
# 2. Identidad visual
Paleta derivada del logotipo de la Fundación: azul Estrecho (#2B63C6), verde (#6FAE3B), azul noche (#0E2A47), arena (#F4F1EA), oro (#C8A24A). Tipografías: Cambria/Calibri en documentos (equivalentes libres Caladea/Carlito). Sub-marcas por eje con el mismo sistema. Fotografía: personas reales del programa con consentimiento; banco de imágenes con licencia comercial cuando no existan. **Nunca** logotipos de socios no confirmados.
# 3. Canales
| Canal | Uso | Frecuencia |
|---|---|---|
| Microsite trilingüe (ES/FR/EN) | Convocatorias, resultados, panel de indicadores | Actualización mensual |
| LinkedIn (Fundación y Presidencia) | Canal institucional principal | 2 publicaciones/semana |
| Instagram | Captación de jóvenes (Talent, Cyber) | 3/semana en convocatorias |
| Prensa económica ES/MA | Lanzamiento, Summit, informe de impacto | 3 hitos |
| Newsletter a socios | Informe trimestral resumido | Trimestral |
| Redes de universidades, asociaciones y startups | Difusión de convocatorias | Por convocatoria |
# 4. Calendario
| Mes | Hito de comunicación |
|---|---|
| Febrero | Presentación del programa (tras primer MoU) |
| 8 marzo | Lanzamiento de Women in Tomorrow's Industries |
| Abril | Convocatoria Venture Bridge |
| Junio | Convocatorias Talent y Cyber |
| Octubre | Bootcamp (cobertura en directo) |
| Noviembre | Summit, Demo Day y Awards |
| Diciembre | Informe anual de impacto |
# 5. Captación de participantes
Talent: asociaciones de barrio, CMC, ANAPEC, redes de la Fundación Tanger Med, mensajería en árabe dariya y francés. Cyber: universidades, 1337 MED, comunidades técnicas. Venture: Technopark, aceleradoras, cámaras de comercio, ParcBit.
# 6. Captación de patrocinadores
Lista priorizada en el CRM; dossier y propuesta de patrocinio; invitación a la presentación de febrero; seguimiento personal de Presidencia.
# 7. Documentación audiovisual e historias de impacto
Vídeo de 2 min por eje; 4 historias de impacto al año (2 mujeres mínimo); fotografía profesional en bootcamp y Summit; archivo con consentimientos.
# 8. EuroAfrica Innovation & Impact Summit 2027
**Fecha:** 25–26/11/2027 · **Lugar:** Tánger o Tetuán (a acordar con socio anfitrión) · **Formato:** 150–250 asistentes; sujeto a viabilidad presupuestaria (escenario estratégico: formato ligero; internacional: completo).
| Bloque | Contenido |
|---|---|
| Día 1 mañana | Informe de resultados (20 min), Demo Day de Venture Bridge |
| Día 1 tarde | Demostraciones de prototipos Cyber; reuniones B2B programadas |
| Día 2 mañana | Testimonios Talent; mesas de trabajo con empresas sobre prácticas 2028 |
| Día 2 tarde | EuroAfrica Bridge Awards; firma de compromisos 2028 |
# 9. EuroAfrica Bridge Awards
| Categoría | Criterio | Evidencia |
|---|---|---|
| Startup puente | Contratos o pilotos en el otro mercado | Documentos firmados |
| Prototipo resiliente | Aplicabilidad a pymes | Valoración de empresa ancla |
| Talento del Estrecho | Progreso y transferencia a la comunidad | Evaluación pre/post + ficha M6 |
| Empresa comprometida | Prácticas, mentores, retos | Registro del programa |
| Mujer en las industrias del mañana | Liderazgo y trayectoria | Candidatura + entrevista |
Jurado independiente de 5 personas (paridad, ambos países); criterios publicados 60 días antes; conflicto de interés declarado.
""")
    d.save(OUT("11_COMMUNICATION", "ESTRATEGIA_COMUNICACION_SUMMIT_AWARDS_2027_ES.docx"))

def first_90_and_meeting():
    d = Doc("Hoja de ruta de negociación · 30 días", "14/12/2026 – 15/01/2027", audience="Presidencia y Dirección Ejecutiva")
    d.cover()
    d.md("""
# Orden de contacto
| Ola | Fechas | Entidades | Objetivo | Documentación |
|---|---|---|---|---|
| 0 · Preparación | 14–18/12 | Interna | Aprobación del Patronato; verificar nombres y cargos; personalizar cartas | Master Project, decisiones |
| 1 · Ancla | 21/12–08/01 | ACT Tetuán (socio existente), Fundación Tanger Med (solicitud de reunión) | Confirmar socio operativo; fijar reunión con FTM | Resumen FR, dossier FR |
| 2 · Académico-tecnológico | 04–12/01 | ENSA Tánger, UAE, 1337 MED, OFPPT/CMC | Cartas de adhesión; socio FP para Erasmus+ | Dossier académico |
| 3 · Ecosistema empresarial | 07–15/01 | Technopark, CRI, Cámara Española de Comercio en Tánger, 10 empresas | Retos, difusión, primeras cartas de compromiso | Dossier empresas |
| 4 · Institucional y financiadores | 08–15/01 | AECID OTC, Govern Balear, Delegación UE, INCIBE, ParcBit | Orientación y encaje financiero | Concept note, resumen EN |
# Seguimiento
Recordatorio a los 7 días hábiles · llamada a los 12 · registro de cada interacción en el CRM · revisión semanal los viernes.
# Alternativas si una entidad rechaza
| Si dice no… | Alternativa |
|---|---|
| Fundación Tanger Med | Lanzamiento con ACT Tetuán + 1337 MED/ENSA + empresas; reabrir en 2028 con resultados |
| ENSA Tánger | FST Tánger, ENCG Tánger o UAE directamente |
| 1337 MED | Sede en ENSA o espacio privado; difusión a través de comunidades técnicas |
| Technopark | Cámaras de comercio y aceleradoras privadas |
| AECID | Cooperación balear y patrocinio |
| INCIBE | Empresas de ciberseguridad y universidades |
""")
    d.save(OUT("14_FIRST_90_DAYS", "HOJA_RUTA_NEGOCIACION_30_DIAS_ES.docx"))
    d = Doc("Primera reunión institucional · preparada", "Reunión exploratoria con la Fundación Tanger Med", audience="Presidencia (briefing interno)")
    d.cover(tags=["PROPUESTA"])
    d.md(f"""
# Ficha de la reunión
| | |
|---|---|
| Interlocutor | Fundación Tanger Med – Dirección General (nombre y cargo a verificar en tangermed.ma antes del envío) |
| Formato | Presencial en Tánger (preferente) o videoconferencia · 45 minutos |
| Fechas propuestas | Semanas del 11 y del 18/01/2027 |
| Asistentes EuroÁfrica | Presidente + responsable de la Dirección Ejecutiva |
| Idioma | Francés (documentos en FR; apoyo en español si procede) |
| Materiales | Presentación FR de 10 diapositivas (03/04), dossier de alianza FR impreso, one-page, resumen ejecutivo FR |
| Objetivo | Validar complementariedad y constituir un grupo de trabajo conjunto de 6 semanas |
| Resultado mínimo aceptable | Interlocutor técnico designado y segunda reunión fechada |
# Agenda propuesta (45 min)
| Min | Punto | Quién |
|---|---|---|
| 0–5 | Presentaciones y agradecimiento; propósito de la reunión | Presidente |
| 5–12 | Escucha: prioridades 2027 de la Fundación Tanger Med y retos en inserción | FTM (preguntas abiertas) |
| 12–22 | EUROAFRICA BRIDGE en 6 diapositivas, adaptado a lo escuchado | EuroÁfrica |
| 22–32 | Complementariedades y lo que no haremos (no duplicación) | Conversación |
| 32–40 | Tres modalidades de colaboración; recomendación: modalidad 2 | EuroÁfrica |
| 40–45 | Próximos pasos: interlocutor, grupo de trabajo, fecha | Ambos |
# Preguntas a formular (escuchar primero)
1. ¿Qué resultados de inserción esperan de sus programas de orientación y formación en 2027?
2. ¿Qué perfiles les piden las empresas de la plataforma Tanger Med que hoy no encuentran?
3. ¿Qué experiencias internacionales les han funcionado y cuáles no?
4. ¿Cómo y cuándo planifican sus alianzas y presupuesto anual?
5. ¿Qué condiciones de visibilidad y gobernanza son importantes para ustedes?
# Objeciones previsibles y respuestas
| Objeción | Respuesta |
|---|---|
| «Ya hacemos esto con 1337 MED y la CMC» | Precisamente: proponemos conectar esos talentos con empresas españolas y mercado, no formar en paralelo |
| «¿Qué experiencia tiene EuroÁfrica en programas de este tamaño?» | Trayectoria desde 2019 en formación y emprendimiento, convenio con ACT Tetuán; empezamos con un piloto medible y gobernanza con control financiero compartido |
| «No financiamos a terceros» | La modalidad 1 no requiere financiación; también es posible aportación en especie y gestión directa de gastos en Marruecos por la FTM |
| «Nuestro territorio prioritario es Fahs Anjra» | El Talent Bridge puede priorizar Fahs Anjra en la selección |
| «Necesitamos ver resultados antes» | Por eso proponemos el grupo de trabajo y el Go/No-Go del 31/03 |
# Lo que NO hay que hacer
No presentar a socios no confirmados como participantes · no pedir dinero en los primeros 20 minutos · no prometer empleos ni visados · no usar el logotipo de Tanger Med en materiales.
# Seguimiento
Correo de agradecimiento en 24 h con resumen de acuerdos y propuesta de calendario del grupo de trabajo · borrador de MoU en 5 días hábiles · registro en CRM.
# Correo de agradecimiento (borrador)
> Madame, Monsieur, nous vous remercions pour la qualité de notre échange du [date]. Comme convenu, nous vous adressons ci-joint une synthèse des points abordés ainsi qu'une proposition de calendrier pour le groupe de travail conjoint (première séance proposée le [date]). Nous restons à votre disposition. Bien cordialement, {F['president']}.
""")
    d.save(OUT("14_FIRST_90_DAYS", "PRIMERA_REUNION_FUNDACION_TANGER_MED_PREPARADA.docx"))

if __name__ == "__main__":
    letters_and_emails(); press(); scripts(); faq(); comms_plan(); first_90_and_meeting(); print("ok")
