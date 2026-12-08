# -*- coding: utf-8 -*-
"""Single source of truth for EUROAFRICA BRIDGE 2027-2030.
All documents, spreadsheets and decks read from here so figures stay consistent."""

CONSULT = "08/12/2026"
FX = 10.90          # MAD per EUR (planning rate, hypothesis H-02)
FX_NOTE = ("Tipo de planificación 1 EUR = 10,90 MAD. Referencias: BAM 10,95 (20/11/2026, vía exchangerate.guru); "
           "OFX 10,87 (03/12/2026). Revisar con el cours de référence de Bank Al-Maghrib antes de presupuestar en firme.")
INDIRECT = 0.07
CONTINGENCY = 0.05

FOUNDATION = {
    "name": "Fundación EuroÁfrica (Fundación para la Cooperación Empresarial, Social y Cultural entre África y Europa)",
    "short": "Fundación EuroÁfrica",
    "seat": "Calle General Riera 8, 07003 Palma (Illes Balears), España",
    "registry": "Registro de Fundaciones del Ministerio de Justicia, n.º 2479JUS",
    "nif": "G16653032",
    "founded": "Escritura de constitución 08/11/2019, Palma",
    "president": "Abderrahim Ouadrassi",
    "web": "www.euroafrica.net",
}

# Track record found in the user's authorised Drive files (internal evidence, not externally verified)
TRACK_RECORD = [
    "Constitución en Palma (08/11/2019); inscrita con n.º 2479JUS en el Registro de Fundaciones del Ministerio de Justicia.",
    "Ciclo formativo de emprendimiento para 15 jóvenes ex-menores migrantes no acompañados en Palma (nota de prensa 08/07/2021), financiado con fondos propios.",
    "Programas propios: becas universitarias George Floyd; al-Idrisi for Young Entrepreneurs (aYE).",
    "Convenio de colaboración con la Association of Cooperation Tetouan (ACT), firmado en Palma el 21/01/2025.",
    "Ponencia institucional del Presidente en el I Congreso Internacional ENCG Fez (23–24/10/2026).",
    "Participación como socio (FEA) en el borrador de candidatura Horizon Europe ASPIRE (HORIZON-CL2-2026-01), estado de evaluación no verificado.",
]

# ---------------------------------------------------------------- BUDGET
# (code, block, axis, concept, unit, unit_cost_eur, qty_pilot, qty_strategic, qty_international, category, note)
BUDGET = [
 ("A1","A. Dirección y coordinación","Transversal","Dirección ejecutiva del programa (Fundación EuroÁfrica)","mes-FTE",3000,2.8,5.0,7.8,"Personal","≈ 23 % / 42 % / 65 % de dedicación anual; coste empresa España"),
 ("A2","A. Dirección y coordinación","Transversal","Coordinación técnica en Tánger-Tetuán","mes-FTE",1300,3,6,10,"Personal","Contrato local o prestación de servicios; coste total"),
 ("A3","A. Dirección y coordinación","Transversal","Gestión administrativa, financiera y justificación","mes-FTE",2200,0.6,1.2,2.4,"Personal","5 % / 10 % / 20 %"),
 ("A4","A. Dirección y coordinación","Transversal","Viajes de coordinación institucional Palma–Tánger","viaje",350,3,6,12,"Viajes",""),
 ("B1","B. Eje 1 · Cyber Bridge","Cyber","Formación preparatoria online (docencia)","hora",60,12,20,28,"Formación",""),
 ("B2","B. Eje 1 · Cyber Bridge","Cyber","Diseño de retos y entorno de simulación aislado (cyber range)","evento",3000,0.5,1,1.5,"Equipamiento","P: entorno open source + aportación en especie"),
 ("B3","B. Eje 1 · Cyber Bridge","Cyber","Mentores técnicos y jurado (honorarios; resto pro bono)","persona-día",300,4,8,12,"Honorarios",""),
 ("B4","B. Eje 1 · Cyber Bridge","Cyber","Catering 48 h y logística (espacio en especie)","participante",70,40,60,80,"Logística","Espacio aportado por socio anfitrión (hipótesis H-05)"),
 ("B5","B. Eje 1 · Cyber Bridge","Cyber","Viaje y alojamiento de participantes transfronterizos","persona",450,4,10,16,"Viajes",""),
 ("B6","B. Eje 1 · Cyber Bridge","Cyber","Seguro de accidentes y RC del evento","participante",15,40,60,80,"Seguros",""),
 ("B7","B. Eje 1 · Cyber Bridge","Cyber","Premios (formación, acceso a Venture Bridge, equipamiento)","lote",1000,1,2,4,"Premios",""),
 ("B8","B. Eje 1 · Cyber Bridge","Cyber","Acompañamiento de prototipos tras el bootcamp","equipo-mes",400,0,3,8,"Honorarios",""),
 ("C1","C. Eje 2 · Venture Bridge","Venture","Diagnóstico empresarial y Passport to Market","startup",700,5,8,10,"Honorarios",""),
 ("C2","C. Eje 2 · Venture Bridge","Venture","Mentoría bilateral Executive Twin (horas remuneradas)","hora",80,40,80,140,"Honorarios","8–14 h remuneradas por startup; resto pro bono"),
 ("C3","C. Eje 2 · Venture Bridge","Venture","Talleres del programa de 16 semanas","sesión",300,4,10,16,"Formación",""),
 ("C4","C. Eje 2 · Venture Bridge","Venture","Reverse Pitch empresarial","evento",1500,0,1,1,"Eventos","P: integrado en Demo Day"),
 ("C5","C. Eje 2 · Venture Bridge","Venture","Soft Landing en España (5 días, agenda B2B)","startup",1600,1,3,5,"Viajes",""),
 ("C6","C. Eje 2 · Venture Bridge","Venture","Misión inversa de empresas españolas a Marruecos","empresa",800,0,2,5,"Viajes","Bidireccionalidad"),
 ("C7","C. Eje 2 · Venture Bridge","Venture","Demo Day","evento",2000,1,1,1,"Eventos","Integrado en el Summit en S/I"),
 ("C8","C. Eje 2 · Venture Bridge","Venture","Seguimiento a 6 y 12 meses","startup",150,5,8,10,"Evaluación",""),
 ("D1","D. Eje 3 · Talent Bridge","Talent","Formación (horas lectivas por grupo)","hora",40,80,180,360,"Formación","P: 1×80 h · S: 2×90 h · I: 3×120 h"),
 ("D2","D. Eje 3 · Talent Bridge","Talent","Materiales y plataforma de aprendizaje","participante",30,25,40,60,"Formación",""),
 ("D3","D. Eje 3 · Talent Bridge","Talent","Transporte y manutención de participantes","participante",80,25,40,60,"Logística","Elimina la barrera económica"),
 ("D4","D. Eje 3 · Talent Bridge","Talent","Mentoría y acompañamiento individualizado","participante",80,25,40,60,"Honorarios",""),
 ("D5","D. Eje 3 · Talent Bridge","Talent","Women in Tomorrow's Industries (actividades específicas)","lote",1000,1,2,3,"Formación",""),
 ("D6","D. Eje 3 · Talent Bridge","Talent","Movilidad corta de estudio (7 días, viaje, alojamiento, dietas)","persona",1200,0,6,12,"Viajes","Sujeta a visado y acuerdos"),
 ("D7","D. Eje 3 · Talent Bridge","Talent","Seguro de viaje y gestión de visados","persona",120,0,6,12,"Seguros",""),
 ("E1","E. Transversal","Transversal","EuroAfrica Bridge Passport (MVP digital)","módulo",1000,0,2,5,"Equipamiento","P: hoja de registro + credenciales gratuitas"),
 ("E2","E. Transversal","Transversal","Comunicación: identidad, microsite, audiovisual","módulo",1000,2,3,6,"Comunicación",""),
 ("E3","E. Transversal","Transversal","Traducción e interpretación ES/FR/AR/EN","jornada",400,2,3,8,"Comunicación",""),
 ("E4","E. Transversal","Transversal","EuroAfrica Innovation & Impact Summit + Awards","módulo",1000,0,3,8,"Eventos","P: Demo Day sustituye al Summit"),
 ("E5","E. Transversal","Transversal","Evaluación externa de impacto","módulo",1000,0.5,1.5,4,"Evaluación",""),
 ("E6","E. Transversal","Transversal","Auditoría de cuentas del programa","módulo",1000,0.5,1.5,3,"Auditoría",""),
 ("E7","E. Transversal","Transversal","Asesoría jurídica, protección de datos y compliance","módulo",1000,1,1,2.5,"Jurídico",""),
]

def budget_totals():
    out = {}
    for i, sc in enumerate(["P", "S", "I"]):
        direct = sum(b[5] * b[6 + i] for b in BUDGET)
        ind = direct * INDIRECT
        cont = (direct + ind) * CONTINGENCY
        out[sc] = dict(direct=direct, indirect=ind, contingency=cont, total=direct + ind + cont)
    return out

def axis_totals():
    out = {}
    for b in BUDGET:
        for i, sc in enumerate(["P", "S", "I"]):
            out.setdefault(b[2], {"P": 0, "S": 0, "I": 0})[sc] += b[5] * b[6 + i]
    return out

# Beneficiaries (unique persons, counted once via Passport ID)
BENEF = {
    "P": {"Talent": 25, "Cyber": 40, "Venture (fundadores)": 10},
    "S": {"Talent": 40, "Cyber": 60, "Venture (fundadores)": 16},
    "I": {"Talent": 60, "Cyber": 80, "Venture (fundadores)": 20},
}

# Funding mix (EUR) by scenario; status: Confirmada / Potencial / Pendiente
FUNDING = [
 ("Fundación EuroÁfrica · fondos propios", "Propia", "Pendiente (aprobación Patronato)", 3000, 5000, 8000, "Requiere acuerdo de Patronato"),
 ("Fundación Tanger Med · cofinanciación (modalidad 2 o 3)", "Privada-institucional", "Potencial", 18000, 40000, 65000, "Objeto de negociación; ninguna aportación acordada"),
 ("Patrocinio empresarial (niveles 3k–15k)", "Privada", "Potencial", 15000, 35000, 55000, "Ver propuesta de patrocinio"),
 ("Cooperación descentralizada Illes Balears / Fons Mallorquí", "Pública", "Potencial", 10000, 15000, 20000, "Verificar convocatoria 2027 y elegibilidad"),
 ("AECID · Acciones de innovación 2027", "Pública", "Potencial", 0, 15000, 25000, "Requiere inscripción en Registro de ONGD"),
 ("Erasmus+ CB Youth / CB VET (lump sum, consorcio)", "UE", "Potencial", 0, 0, 25000, "Fracción imputable; resolución tardía"),
 ("Aportaciones en especie valoradas (espacios, mentores, licencias)", "En especie", "Potencial", 12000, 20000, 28000, "No computan como caja"),
]

# ---------------------------------------------------------------- KPIs (strategic scenario targets)
KPIS = [
 # code, level, axis, indicator, baseline, target_S, source, owner, frequency
 ("K01","Resultado inmediato","Talent","Participantes Talent Bridge que inician itinerario","0",40,"Registro Passport + hojas de firma","Coord. Talent","Mensual"),
 ("K02","Resultado inmediato","Talent","% mujeres en Talent Bridge","0","≥ 50 %","Registro Passport","Coord. Talent","Trimestral"),
 ("K03","Resultado inmediato","Talent","Tasa de finalización (≥ 80 % asistencia)","—","≥ 80 %","Control de asistencia","Coord. Talent","Al cierre"),
 ("K04","Resultado inmediato","Talent","Mejora de competencias (pre/post, escala 1–5)","Test inicial","+1 punto medio","Evaluación pre/post","Evaluador externo","Al cierre"),
 ("K05","Resultado intermedio","Talent","Ofertas de prácticas formalizadas por empresas","0",10,"Cartas/convenios de prácticas","Dirección ejecutiva","Trimestral"),
 ("K06","Resultado intermedio","Talent","Inserción a 6 meses (empleo, formación o autoempleo)","Encuesta inicial","≥ 40 %","Encuesta de seguimiento","Evaluador externo","6 meses"),
 ("K07","Resultado inmediato","Talent","Movilidades cortas realizadas","0",10,"Billetes, certificados de estancia","Coord. Talent","Al cierre"),
 ("K08","Resultado inmediato","Cyber","Participantes en bootcamp (ES+MA)","0",60,"Registro","Coord. Cyber","Evento"),
 ("K09","Resultado inmediato","Cyber","Equipos mixtos ES–MA","0",12,"Registro","Coord. Cyber","Evento"),
 ("K10","Resultado inmediato","Cyber","Prototipos funcionales presentados","0",6,"Acta del jurado","Comité técnico Cyber","Evento"),
 ("K11","Resultado intermedio","Cyber","Prototipos en acompañamiento posterior","0",3,"Plan de trabajo firmado","Coord. Cyber","Trimestral"),
 ("K12","Resultado inmediato","Venture","Startups aceleradas (≥ 3 ES y ≥ 3 MA)","0",8,"Acuerdos de participación","Coord. Venture","Al inicio"),
 ("K13","Resultado inmediato","Venture","Reuniones B2B cualificadas","0",40,"CRM del programa","Coord. Venture","Mensual"),
 ("K14","Resultado intermedio","Venture","Pilotos o cartas de intención firmadas","0",6,"Documentos firmados","Coord. Venture","Trimestral"),
 ("K15","Impacto","Venture","Contratos comerciales a 12 meses","0",2,"Declaración responsable + evidencia","Evaluador externo","12 meses"),
 ("K16","Resultado inmediato","Transversal","Socios ancla con convenio firmado","0",3,"Convenios","Dirección ejecutiva","Trimestral"),
 ("K17","Resultado inmediato","Transversal","Empresas comprometidas (retos, mentores, patrocinio)","0",8,"Cartas de compromiso","Dirección ejecutiva","Trimestral"),
 ("K18","Resultado intermedio","Transversal","Satisfacción de participantes (NPS)","—","≥ +40","Encuesta","Evaluador externo","Al cierre de cada eje"),
 ("K19","Resultado intermedio","Transversal","Satisfacción de socios (1–5)","—","≥ 4,0","Encuesta","Comité estratégico","Anual"),
 ("K20","Impacto","Transversal","% del presupuesto 2028 cubierto antes del 31/12/2027","0 %","≥ 50 %","Acuerdos de financiación","Comité financiero","Trimestral"),
 ("K21","Impacto","Transversal","Beneficiarios únicos (sin doble cómputo)","0",116,"ID Passport","Dirección ejecutiva","Trimestral"),
 ("K22","Resultado intermedio","Transversal","Acciones de transferencia a comunidades de origen","0",8,"Fichas de actividad","Coord. Talent","Trimestral"),
]

# ---------------------------------------------------------------- RISKS
RISKS = [
 # id, risk, category, prob(1-5), impact(1-5), mitigation, owner, trigger
 ("R01","Fundación Tanger Med no se incorpora en 2027","Socios",3,5,"Lanzamiento mínimo viable con ACT Tetuán, 1337 MED/ENSA y empresas; mantener puerta abierta a 2028","Presidencia","Sin reunión antes del 28/02/2027"),
 ("R02","Financiación insuficiente a la fecha Go/No-Go","Financiero",4,5,"Escenarios modulares; no comprometer gasto sin ≥ 60 % del escenario asegurado","Comité financiero","< 40 % asegurado a 31/03"),
 ("R03","Denegación de visados para movilidad","Jurídico/operativo",3,3,"Cartas de invitación y seguros con antelación (≥ 10 semanas); alternativa virtual; anfitrión marroquí para la parte española","Coord. Talent","Solicitudes no resueltas 3 semanas antes"),
 ("R04","Ejercicios de ciberseguridad fuera de entorno autorizado","Jurídico/seguridad",1,5,"Cyber range aislado, reglas de compromiso firmadas, supervisión permanente, sin objetivos reales","Comité técnico Cyber","Cualquier conexión a sistemas no autorizados"),
 ("R05","Promesas de empleo o prácticas no respaldadas","Reputacional",2,4,"Solo comunicar oportunidades firmadas; cláusula en bases","Dirección ejecutiva","Material con promesas no verificadas"),
 ("R06","Conflicto de interés en la remuneración de la dirección","Gobernanza/legal",3,4,"Contratación conforme a Ley 50/2002 art. 15.4 y estatutos; autorización del Protectorado si procede; comité financiero independiente","Patronato","Antes de firmar contrato de dirección"),
 ("R07","Baja calidad o abandono de startups","Operativo",3,3,"Selección con criterios de tracción; acuerdo de compromiso; sustitutos en lista de reserva","Coord. Venture","Asistencia < 70 % en 3 semanas"),
 ("R08","Brecha de datos personales de beneficiarios","Compliance",2,4,"RGPD + Ley marroquí 09-08 (CNDP); minimización; DPA con proveedores","Responsable de datos","Incidente notificado"),
 ("R09","Dependencia excesiva de una persona (fundador)","Organizativo",4,4,"Dirección ejecutiva profesional, manual de procesos, suplencias","Patronato","Retrasos > 2 semanas en hitos"),
 ("R10","Uso de logos o nombres de socios no confirmados","Reputacional/legal",2,4,"Regla: solo socios con documento firmado; revisión previa de materiales","Comunicación","Cualquier material externo"),
 ("R11","Variación del tipo de cambio EUR/MAD","Financiero",2,2,"Contingencia 5 %; pagos en MAD con cuenta local de socio","Comité financiero","Variación > 3 %"),
 ("R12","Percepción de proyecto 'eventista' sin resultados","Estratégico",3,4,"Indicadores de resultado publicados; Summit solo como escaparate de resultados","Dirección ejecutiva","Indicadores K13–K15 por debajo del 50 %"),
 ("R13","Duplicidad con programas existentes (1337, CMC, Technopark)","Estratégico",3,3,"Diseño complementario; acuerdos de derivación; no competir por los mismos beneficiarios","Comités técnicos","Solapamiento identificado"),
 ("R14","Retrasos en convenios por ciclos institucionales","Operativo",4,3,"Iniciar en Q1; borradores listos; carta de adhesión como paso intermedio","Dirección ejecutiva","Sin firma 6 semanas tras acuerdo verbal"),
 ("R15","Fiscalidad y retenciones de honorarios en dos países","Jurídico/fiscal",3,3,"Asesoría fiscal; convenio de doble imposición ES–MA; pagos por entidad local","Gestión financiera","Primer pago transfronterizo"),
]

# ---------------------------------------------------------------- TIMELINE 2027 (task, phase, axis, start, end, owner, deliverable, budget_ref)
TASKS = [
 ("1.1","Activación institucional","Transversal","2026-12-14","2027-01-29","Presidencia","Ronda de 30 días cerrada; 8 reuniones","A4"),
 ("1.2","Activación institucional","Transversal","2027-01-04","2027-02-26","Dirección ejecutiva","MoU firmado con ≥ 1 socio ancla marroquí","E7"),
 ("1.3","Activación institucional","Transversal","2027-01-11","2027-03-26","Dirección ejecutiva","Cartas de compromiso de ≥ 4 empresas","—"),
 ("1.4","Gobernanza","Transversal","2027-01-04","2027-02-12","Patronato","Acuerdo de Patronato; contrato de dirección conforme a Ley 50/2002","A1"),
 ("1.5","Gobernanza","Transversal","2027-01-18","2027-03-12","Dirección ejecutiva","Registro de marca (OEPM/EUIPO + OMPIC) solicitado","E7"),
 ("1.6","Financiación","Transversal","2027-01-04","2027-03-02","Dirección ejecutiva","Decisión y, si procede, candidatura Erasmus+ CB Youth (02/03)","—"),
 ("1.7","Financiación","Transversal","2027-02-01","2027-05-12","Dirección ejecutiva","Candidatura Erasmus+ CB VET (12/05) con OFPPT/CMC","—"),
 ("1.8","Go/No-Go 1","Transversal","2027-03-31","2027-03-31","Comité estratégico","Decisión de escenario (P/S/I)","—"),
 ("2.1","Talent Bridge","Talent","2027-04-05","2027-05-28","Coord. Talent","Diagnóstico territorial de necesidades","D1"),
 ("2.2","Talent Bridge","Talent","2027-06-01","2027-07-09","Coord. Talent","Convocatoria publicada y cerrada","E2"),
 ("2.3","Talent Bridge","Talent","2027-07-12","2027-07-30","Comité de selección","Resolución de selección motivada","—"),
 ("2.4","Talent Bridge","Talent","2027-09-13","2027-11-26","Coord. Talent","Itinerario 80–120 h impartido","D1"),
 ("2.5","Talent Bridge","Talent","2027-11-15","2027-11-21","Coord. Talent","Movilidad corta de estudio","D6"),
 ("3.1","Venture Bridge","Venture","2027-04-05","2027-05-09","Coord. Venture","Convocatoria de startups","E2"),
 ("3.2","Venture Bridge","Venture","2027-05-10","2027-06-18","Comité técnico Venture","Selección de 5–10 startups","C1"),
 ("3.3","Venture Bridge","Venture","2027-07-05","2027-10-22","Coord. Venture","Programa de 16 semanas + Passport to Market","C3"),
 ("3.4","Venture Bridge","Venture","2027-10-04","2027-10-08","Coord. Venture","Soft Landing en Palma / península","C5"),
 ("3.5","Venture Bridge","Venture","2027-09-20","2027-09-24","Coord. Venture","Misión inversa de empresas españolas a Tánger","C6"),
 ("4.1","Cyber Bridge","Cyber","2027-05-03","2027-06-30","Comité técnico Cyber","Retos de empresas y cyber range acordados","B2"),
 ("4.2","Cyber Bridge","Cyber","2027-06-14","2027-07-23","Coord. Cyber","Convocatoria y selección de participantes","E2"),
 ("4.3","Cyber Bridge","Cyber","2027-09-13","2027-10-15","Coord. Cyber","Formación preparatoria online","B1"),
 ("4.4","Cyber Bridge","Cyber","2027-10-22","2027-10-24","Coord. Cyber","Bootcamp transfronterizo de 48 h","B4"),
 ("4.5","Cyber Bridge","Cyber","2027-10-25","2028-01-28","Coord. Cyber","Acompañamiento de prototipos","B8"),
 ("5.1","Go/No-Go 2","Transversal","2027-06-30","2027-06-30","Comité estratégico","Confirmación de ejecución del 2.º semestre","—"),
 ("5.2","Summit y cierre","Transversal","2027-11-25","2027-11-26","Dirección ejecutiva","Innovation & Impact Summit + Demo Day + Awards","E4"),
 ("5.3","Summit y cierre","Transversal","2027-11-29","2027-12-17","Evaluador externo","Informe anual de impacto 2027","E5"),
 ("5.4","Summit y cierre","Transversal","2027-12-01","2027-12-22","Comité estratégico","Plan y presupuesto 2028 aprobados","—"),
 ("6.1","Seguimiento","Transversal","2027-01-04","2027-12-31","Dirección ejecutiva","Informes trimestrales (abr, jul, oct, ene)","E5"),
 ("6.2","Seguimiento","Transversal","2027-01-04","2027-12-31","Gestión financiera","Contabilidad separada y tesorería mensual","A3"),
]

# ---------------------------------------------------------------- FUNDING RADAR
RADAR = [
 # name, funder, call, budget, deadline, countries, legal, consortium, cofin, eligible, fit, effort, barriers, prob, link, next, status
 ("Erasmus+ Capacity Building in the field of Youth – South Mediterranean","Comisión Europea (EACEA)","ERASMUS-YOUTH-2027-CB-SMC","≈ 3 M€ total (fuente secundaria); lump sum","02/03/2027 17:00 CET (fuente secundaria; confirmar en F&T Portal)","Estados miembros/asociados UE + países Región 3 (incl. Marruecos)","Entidad legal; organizaciones juveniles/sin ánimo de lucro","Sí: UE + Mediterráneo Sur","Lump sum; no cofinanciación explícita","Actividades, personal, viajes (lump sum)","Alta para Talent Bridge","Alta (8–10 semanas)","Plazo muy corto; necesidad de consorcio y PIC","Media-baja en 2027","https://erasmus-plus.ec.europa.eu/programme-guide/part-b/key-action-2/capacity-youth","Decidir antes del 22/01/2027 si hay socios; si no, preparar 2028","PRIORITARIA si consorcio en enero"),
 ("Erasmus+ Capacity Building in VET – South Mediterranean","Comisión Europea (EACEA)","ERASMUS-EDU-2027-CB-VET-SMC","≈ 7,9 M€ en 2027 (fuente secundaria)","12/05/2027 17:00 CET (fuente secundaria)","UE/asociados + Marruecos (país no asociado)","Proveedores/actores de FP; coordinador de país del programa","Sí: mín. entidades de FP de ambos lados","Lump sum","Formación, personal, equipamiento limitado","Alta para Talent y Cyber (FP)","Alta","Requiere socio FP (OFPPT/CMC) y socio FP europeo","Media","https://erasmus-plus.ec.europa.eu/programme-guide/part-b/key-action-2/capacity-building-vet","Sondear OFPPT/CMC Tánger y un centro FP balear en enero","PRIORITARIA"),
 ("AECID · Acciones de cooperación para el desarrollo – Innovación","AECID (Gobierno de España)","Convocatoria anual 'acciones de innovación' (2026 publicada 29/04/2026)","Variable; por acción","Previsible Q2 2027 (patrón 2026)","Marruecos en grupo 'Mundo Árabe' (2026)","ONGD inscrita en Registro de ONGD de AECID","Agrupaciones con ONGD líder posibles","Según bases","Personal, actividades, viajes","Alta (innovación social y empleabilidad)","Media","Verificar inscripción de EuroÁfrica en Registro ONGD","Media si inscrita","https://www.aecid.es","Comprobar inscripción en Registro ONGD y requisitos de antigüedad","PRIORITARIA (condicional)"),
 ("Cooperación al desarrollo – Govern de les Illes Balears / Fons Mallorquí de Solidaritat","Administraciones baleares","Convocatorias anuales de cooperación y sensibilización","A verificar","A verificar (habitualmente primer semestre)","Entidades con sede en Baleares; proyectos en países prioritarios","ONGD registrada en Baleares","No obligatorio","Habitual cofinanciación propia","A verificar","Alta: sede en Palma","Media","Verificar si Marruecos es país prioritario","Media","https://www.caib.es","Revisar bases 2027 y registro autonómico","PRIORITARIA"),
 ("Fundación Tanger Med · alianza plurianual","Fundación Tanger Med","No es convocatoria: negociación directa","Objeto de negociación","Ciclo presupuestario de la Fundación (a verificar)","Marruecos (región Tánger-Tetuán-Alhucemas)","Convenio","Bilateral","Cofinanciación y especie","Según convenio","Muy alta","Media","Prioridades propias (Fahs Anjra, educación, formación)","Media","https://www.tangermed.ma","Reunión exploratoria enero–febrero 2027","ANCLA"),
 ("Horizon Europe · Africa Initiative IV (WP 2026–2027)","Comisión Europea","Varias convocatorias temáticas (≈ 605 M€)","Grandes proyectos RIA/IA","Según topic","UE + África","Consorcios de investigación","Sí, amplio","100 % (RIA) / 70 % (IA)","Investigación e innovación","Baja como líder; posible socio","Muy alta","Orientación investigadora; competencia elevada","Baja","https://www.eeas.europa.eu/delegations/african-union-au/horizon-europe-launches-africa-initiative-iv-under-2026%E2%80%932027-work-programme_en","Solo como socio en consorcios universitarios","DESCARTADA como líder"),
 ("Interreg NEXT MED · 3.ª convocatoria","Programa Interreg NEXT MED","Capitalización turismo sostenible","≈ 8,2 M€","Cerrada 29/10/2026","Cuenca mediterránea","Entidades públicas/privadas sin ánimo de lucro","Sí","Cofinanciación 11 %","—","Baja (temática turismo)","—","Convocatoria cerrada y final del periodo 2021–2027","Nula","https://www.interregnextmed.eu","Vigilar programa post-2027","DESCARTADA (cerrada)"),
 ("Erasmus+ KA2 Cooperation Partnerships (juventud)","Agencia Nacional (INJUVE) / EACEA","KA220-YOU 2027","Lump sum 120k/250k/400k","09/03/2027 (fuente secundaria)","Países del programa; terceros como socios","Coordinador en país del programa","Mín. 3 organizaciones de 3 países del programa","Lump sum","Actividades","Media","Alta","Requiere socios europeos adicionales","Baja en 2027","https://erasmus-plus.ec.europa.eu","Valorar para 2028","SECUNDARIA"),
 ("INCIBE · colaboración técnica","INCIBE","No convocatoria: colaboración (p. ej. Cybersecurity Summer BootCamp, con OEA y Univ. de León)","En especie / visibilidad","—","España / internacional","Convenio","—","—","—","Alta (contenido y mentores Cyber)","Baja","Prioridades propias","Media","https://www.incibe.es/eventos/summer-bootcamp","Solicitar reunión para mentores y retos","ALIADO TÉCNICO"),
 ("Patrocinio corporativo (logística, puertos, ciberseguridad, energía)","Empresas ES/MA","Propuesta de patrocinio por niveles","3.000–15.000 € por empresa","Ciclos presupuestarios Q4/Q1","—","Convenio de colaboración empresarial (Ley 49/2002 art. 25) o patrocinio publicitario","—","—","—","Alta","Media","Competencia por presupuestos de RSC","Media","—","Lista de 20 empresas en CRM; 1.ª ola enero","PRIORITARIA"),
]

# ---------------------------------------------------------------- BENCHMARK
BENCH = [
 # name, country, model, funding, governance, results, lessons, adapt, source
 ("1337 MED (red 42) – Tetuán","Marruecos","Escuela de programación gratuita, aprendizaje entre pares y por proyectos, 24/7, sin requisito de título","Grupo/Fundación Tanger Med + UM6P","Alianza corporativo-universitaria","Campus abierto en 2022; capacidad 150→210 puestos (objetivo ~650 alumnos); nuevo acuerdo UM6P–Tanger Med el 29/07/2025 (AI Tanger Med Program)","La gratuidad y la exigencia generan reputación; retos industriales reales","No duplicar: derivar talento y alojar retos del Cyber Bridge; reclutar mentores","https://www.42network.org/campus/1337-med/ ; https://www.tangermed.ma/?p=36553"),
 ("Cybersecurity Summer BootCamp (INCIBE–OEA–Univ. León)","España","Formación internacional intensiva con simulaciones y casos reales","Público (INCIBE) + OEA","Organización tripartita","11.ª edición en 2026: 410 profesionales de 34 países; 220 h, 5 itinerarios","Valor de la marca institucional y de los perfiles públicos","Proponer un track o mentores para el Cyber Bridge; reconocimiento cruzado","https://www.incibe.es/eventos/summer-bootcamp"),
 ("Cyber4Dev (UE)","Asia y África","Desarrollo de capacidades en política, CSIRT y respuesta a incidentes","UE","Consorcio de agencias europeas","Proyecto de 42 meses; listado UE marcado como completado (2023)","El enfoque institucional no llega a pymes","Cyber Bridge cubre el hueco de pymes logísticas y talento joven","https://thegfce.org/initiative/cyber4dev"),
 ("Talent Partnership UE–Marruecos (turismo)","Marruecos–UE","Movilidad legal y desarrollo de competencias ligados a necesidades sectoriales","UE + OIT + Gobierno de Marruecos","Multinivel","Foro nacional temático; hoja de ruta con desarrollo de competencias para mujeres y jóvenes","Movilidad solo funciona con alineación previa de competencias","Talent Bridge se presenta como piloto complementario en logística/industria","https://www.ilo.org/resource/news/national-thematic-forum-mobility-skills-and-working-conditions-tourism"),
 ("Technopark (MITC) – Boost Up Lab Tánger","Marruecos","Incubación de 5 meses; red de Technoparks (Casablanca, Rabat, Tánger, Agadir)","Público-privado","Sociedad gestora MITC","> 500 empresas acompañadas en 2025 (suplemento Telquel 05/2026); 35 % de startups exportan (Medias24 04/2026)","La exportación necesita acceso real a clientes","Passport to Market y Soft Landing como servicio complementario a startups del Technopark","https://medias24.com/2026/04/09/lamiae-benmakhlouf-35-de-nos-startups-exportent-deja-sur-quatre-continents-1655783/"),
 ("Girls' Day Tanger Med + GIZ","Marruecos","Visitas de orientación profesional para chicas al complejo portuario","Fundación Tanger Med + GIZ","Alianza","~60 alumnas de Fahs Anjra (24/05/2025)","Exposición temprana a profesiones técnicas","Women in Tomorrow's Industries continúa el itinerario hacia formación y prácticas","https://www.tangermed.ma/?p=35716"),
 ("Erasmus+ Capacity Building (Youth / VET)","UE–Mediterráneo Sur","Proyectos de consorcio con lump sum","UE","Consorcio con coordinador europeo","Convocatorias anuales","Requiere consorcio sólido y plazos largos","Vía de escala 2028–2030","https://erasmus-plus.ec.europa.eu/programme-guide/part-b/key-action-2/capacity-building-vet"),
 ("Horizon Europe Africa Initiative IV","UE–África","I+I a gran escala","UE (≈ 605 M€)","Consorcios","WP 2026–2027","Competencia muy alta","Solo como socio de universidades","https://www.eeas.europa.eu/delegations/african-union-au/horizon-europe-launches-africa-initiative-iv-under-2026%E2%80%932027-work-programme_en"),
 ("Flat6Labs (aceleradora MENA)","Egipto/MENA (incl. presencia regional)","Aceleración con inversión semilla y programas corporativos","Fondos + corporaciones + donantes","Empresa gestora","Referente regional (datos a verificar)","Inversión + programa = compromiso de startups","Inspiración para Reverse Pitch y derechos de seguimiento, sin tomar equity en 2027","A verificar en fuente oficial"),
 ("EBRD Star Venture","Mediterráneo Sur y otras regiones","Mentoría, consultoría y conexión con inversores para startups","BERD + donantes","Programa del banco","Datos a verificar","Mentoría de alto nivel abre puertas a inversión","Executive Twin inspirado en mentoría senior","A verificar en fuente oficial"),
 ("Fundación Tres Culturas del Mediterráneo","España–Marruecos","Diálogo, formación y cooperación con sede en Sevilla","Público (Junta de Andalucía, Reino de Marruecos)","Patronato bilateral","Trayectoria larga (datos a verificar)","Patronato binacional da legitimidad","Modelo de comité estratégico bilateral","A verificar en fuente oficial"),
 ("Cités des Métiers et des Compétences (OFPPT)","Marruecos","Centros regionales de FP de nueva generación en las 12 regiones","Estado marroquí + socios","OFPPT","Despliegue nacional (ETF)","Infraestructura existe: valor está en contenidos y empresas","Talent Bridge como itinerario complementario y de movilidad","https://www.etf.europa.eu/en/regions-and-countries/countries/morocco"),
]

SOURCES = [
 ("Fundación Tanger Med – ámbito y programas","https://www.tangermed.ma/en/social-clusters","Prioridades: educación, salud, formación e inserción, infraestructura básica, sociocultural",CONSULT),
 ("Tanger Med – acuerdo UM6P (AI Tanger Med Program, 1337 MED)","https://www.tangermed.ma/?p=36553","Acuerdo 29/07/2025",CONSULT),
 ("Tanger Med – Girls' Day con GIZ","https://www.tangermed.ma/?p=35716","24/05/2025, ~60 alumnas",CONSULT),
 ("Tanger Med – jornada con Cité des Métiers et des Compétences","https://www.tangermed.ma/?p=36665","16/07/2025",CONSULT),
 ("Tanger Med – inserción profesional jóvenes con autismo","https://www.tangermed.ma/?p=35738","05/2025",CONSULT),
 ("Tanger Med – gobernanza","https://www.tangermed.ma/en/governance/","Consulta de órganos de gobierno (verificar nombres)",CONSULT),
 ("Telquel – programa InnerG (empleos verdes, Tánger)","https://telquel.ma/instant-t/2025/11/13/tanger-lancement-du-programme-innerg-pour-renforcer-lemployabilite-des-jeunes-dans-les-metiers-verts_1960706/","Solo titular verificado",CONSULT),
 ("Red 42 – campus 1337 MED","https://www.42network.org/campus/1337-med/","Parc Tetouan Shore, Martil",CONSULT),
 ("UM6P – apertura tercer campus 1337","https://um6p.ma/en/opening-third-campus-1337","",CONSULT),
 ("Erasmus+ Programme Guide – Capacity building VET","https://erasmus-plus.ec.europa.eu/programme-guide/part-b/key-action-2/capacity-building-vet","",CONSULT),
 ("Erasmus+ Programme Guide – Capacity building Youth","https://erasmus-plus.ec.europa.eu/programme-guide/part-b/key-action-2/capacity-youth","",CONSULT),
 ("EUACC – ERASMUS-EDU-2027-CB-VET-SMC (secundaria)","https://www.euacc.ai/knowledge/call/ERASMUS-EDU-2027-CB-VET-SMC","Fecha 12/05/2027; 7,9 M€ – confirmar",CONSULT),
 ("EUACC – ERASMUS-YOUTH-2027-CB-SMC (secundaria)","https://www.euacc.ai/calls/ERASMUS-YOUTH-2027-CB-SMC","Fecha 02/03/2027 – confirmar",CONSULT),
 ("UAM – calendario convocatorias AECID 2026","https://www.uam.es/uam/oficinasolidaria/convocatorias-externas/aecid-calendario-convocatorias-subvenciones-2026","",CONSULT),
 ("UAM – convocatoria AECID innovación 2026","https://www.uam.es/uam/oficinasolidaria/convocatorias-externas/aecid-convocatoria-subvenciones-acciones-cooperacion-al-desarrollo-innovacion-2026","Publicada 29/04/2026",CONSULT),
 ("Interreg NEXT MED","https://www.interregnextmed.eu/","3.ª y última convocatoria cerrada 29/10/2026",CONSULT),
 ("EEAS – Horizon Europe Africa Initiative IV","https://www.eeas.europa.eu/delegations/african-union-au/horizon-europe-launches-africa-initiative-iv-under-2026%E2%80%932027-work-programme_en","≈ 605,45 M€",CONSULT),
 ("INCIBE – Cybersecurity Summer BootCamp","https://www.incibe.es/eventos/summer-bootcamp","11.ª ed. 2026, 410 profesionales, 34 países",CONSULT),
 ("GFCE – Cyber4Dev","https://thegfce.org/initiative/cyber4dev","",CONSULT),
 ("OIT – Talent Partnership turismo Marruecos","https://www.ilo.org/resource/news/national-thematic-forum-mobility-skills-and-working-conditions-tourism","",CONSULT),
 ("ETF – Marruecos","https://www.etf.europa.eu/en/regions-and-countries/countries/morocco","Desempleo juvenil 35,8 %; mujeres jóvenes 47,5 %; NEET > 30 %",CONSULT),
 ("Medias24 – Technopark (L. Benmakhlouf)","https://medias24.com/2026/04/09/lamiae-benmakhlouf-35-de-nos-startups-exportent-deja-sur-quatre-continents-1655783/","09/04/2026",CONSULT),
 ("Telquel Impact – suplemento Technopark","https://impact.telquel.ma/wp-content/uploads/2026/05/SUPP-TECHNOPARK.pdf","> 500 empresas acompañadas en 2025",CONSULT),
 ("exchangerate.guru – EUR/MAD (ref. BAM)","https://exchangerate.guru/eur/mad/","10,95 (20/11/2026)",CONSULT),
 ("OFX – EUR/MAD","https://www.ofx.com/en-au/exchange-rates/eur-to-mad/","10,87 (03/12/2026)",CONSULT),
 ("Bank Al-Maghrib","https://www.bkam.ma","Fuente oficial a consultar para el tipo definitivo",CONSULT),
 ("Ley 50/2002 de Fundaciones (BOE)","https://www.boe.es/buscar/act.php?id=BOE-A-2002-25180","Art. 15.4 retribución de patronos por servicios distintos",CONSULT),
 ("Ley 49/2002 de mecenazgo (BOE)","https://www.boe.es/buscar/act.php?id=BOE-A-2002-25039","Art. 25 convenios de colaboración empresarial",CONSULT),
]

HYPOTHESES = [
 ("H-01","La propuesta original 'EUROAFRICA BRIDGE 2027' no estaba adjunta ni en Drive; se ha tomado el encargo como especificación de partida.","Hipótesis","Confirmar con Presidencia si existe un documento previo"),
 ("H-02","Tipo de cambio de planificación 1 EUR = 10,90 MAD.","Hipótesis","Revisar con BAM antes de cada presupuesto en firme"),
 ("H-03","Escenario recomendado 2027: ESTRATÉGICO, ejecutado de forma modular con Go/No-Go.","Decisión propuesta","Aprobación del Patronato"),
 ("H-04","Ninguna institución citada ha confirmado participación ni financiación.","Hecho verificado (archivos internos)","Actualizar CRM tras cada contacto"),
 ("H-05","Los espacios del bootcamp y de las sesiones de Talent se obtienen en especie.","Hipótesis","Confirmar con socio anfitrión"),
 ("H-06","Coste de dirección ejecutiva: 3.200 €/mes-FTE (coste empresa en España).","Hipótesis","Validar con asesoría laboral"),
 ("H-07","Fechas de Erasmus+ 2027 tomadas de fuentes secundarias.","Hipótesis","Confirmar en Funding & Tenders Portal"),
 ("H-08","EuroÁfrica no consta (sin verificar) en el Registro de ONGD de AECID.","Cuestión pendiente","Comprobar en sede electrónica AECID"),
 ("H-09","El bootcamp se celebra en la región Tánger-Tetuán en 2027 y alterna con Baleares desde 2028.","Decisión propuesta","Comité estratégico"),
 ("H-10","Marca 'EUROAFRICA BRIDGE' disponible para registro.","Cuestión pendiente","Búsqueda de anterioridades OEPM/EUIPO/OMPIC"),
 ("H-11","No se crea nueva persona jurídica en 2027: convenio marco + convenios específicos; consorcio formal desde 2028 si hay financiación UE.","Decisión propuesta","Revisión jurídica"),
 ("H-12","Los responsables y cargos de las entidades del CRM no se han verificado nominalmente; se indica el rol objetivo.","Hecho","Verificar en web oficial/LinkedIn antes de contactar"),
]
