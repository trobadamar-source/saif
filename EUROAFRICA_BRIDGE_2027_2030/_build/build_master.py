# -*- coding: utf-8 -*-
import os, data
from lib_docx import Doc, ROOT
from content_common import *

def bootcamp_rows():
    return [["Hora", "Bloque", "Contenido y responsables"],
     ["V 08:00–09:00", "Acreditación", "Registro con ID Passport, firma de reglas de compromiso y consentimiento; kit; reparto de credenciales del cyber range"],
     ["V 09:00–09:45", "Apertura", "Bienvenida institucional (10 min máx.), reglas éticas y legales, presentación de los 4 retos por las empresas"],
     ["V 09:45–10:30", "Formación de equipos", "Equipos mixtos ES–MA de 5 (perfiles técnico, negocio, comunicación); asignación de reto y mentor"],
     ["V 10:30–13:00", "Sprint 1 · Comprensión", "Análisis del escenario, mapa de activos de la pyme simulada, hipótesis de riesgo"],
     ["V 13:00–14:00", "Comida", "Mesa de mentores abierta"],
     ["V 14:00–18:00", "Sprint 2 · Defensa", "Detección, endurecimiento, respuesta a incidente inyectado (escenario de ransomware en TMS/WMS simulado)"],
     ["V 18:00–18:30", "Checkpoint 1", "Revisión de 5 min por equipo con jurado técnico (no puntúa)"],
     ["V 18:30–20:00", "Masterclass", "IA defensiva aplicada a SOC de pymes; factor humano"],
     ["V 20:00–00:00", "Sprint 3 · Solución", "Diseño del prototipo (herramienta, playbook, formación o servicio)"],
     ["S 00:00–07:00", "Turno nocturno", "Espacio de descanso obligatorio; máx. 2 personas por equipo activas; supervisión permanente"],
     ["S 07:00–08:00", "Desayuno", ""],
     ["S 08:00–12:00", "Sprint 4 · Continuidad", "Inyección de segundo incidente (cadena de suministro / proveedor comprometido); plan de continuidad operativa"],
     ["S 12:00–13:00", "Checkpoint 2", "Pitch técnico de 3 min y feedback de mentores de negocio"],
     ["S 13:00–14:00", "Comida", ""],
     ["S 14:00–19:00", "Sprint 5 · Producto", "Prototipo funcional, modelo de coste para pymes, plan de despliegue"],
     ["S 19:00–20:00", "Factor humano", "Taller de cultura de ciberseguridad y comunicación de crisis"],
     ["S 20:00–D 06:00", "Sprint 6 · Pulido", "Documentación, demo grabada de respaldo, descanso escalonado"],
     ["D 06:00–08:00", "Entrega", "Cierre del repositorio a las 08:00; verificación de que nada se ha ejecutado fuera del entorno"],
     ["D 08:00–09:00", "Fin de las 48 h", "Desayuno; preparación de pitch"],
     ["D 09:00–11:30", "Demo empresarial", "7 min demo + 5 min preguntas por equipo ante jurado mixto (empresas, academia, institución)"],
     ["D 11:30–12:15", "Deliberación", "Rúbrica pública: impacto pyme 30 %, calidad técnica 30 %, viabilidad 20 %, trabajo en equipo binacional 20 %"],
     ["D 12:15–13:00", "Clausura", "Premios, anuncio de prototipos seleccionados para acompañamiento y acceso directo a Venture Bridge"]]

def venture_rows():
    return [["Semana", "Fase", "Actividad", "Entregable"],
     ["0", "Onboarding", "Acuerdo de participación, diagnóstico 360°, asignación de Executive Twin", "Informe de diagnóstico"],
     ["1–2", "Mercado", "Análisis del mercado objetivo, segmentación y clientes ideales", "Passport to Market – secciones 1–2"],
     ["3–4", "Regulación", "Requisitos regulatorios, fiscales y de protección de datos (ES/MA/UE)", "Matriz regulatoria"],
     ["5", "Reverse Pitch", "Empresas ancla presentan sus problemas; las startups eligen y responden", "3 retos priorizados por startup"],
     ["6–8", "Validación comercial", "Entrevistas a 15–20 clientes potenciales; propuesta de valor adaptada", "Evidencias de validación"],
     ["9", "Pricing y finanzas", "Modelo de ingresos, costes de implantación, necesidades de financiación", "Modelo financiero 24 meses"],
     ["10–11", "Preparación comercial", "Material en idioma del mercado, agenda de reuniones, propuesta de piloto", "Agenda B2B confirmada"],
     ["12 (o semana de Soft Landing)", "Soft Landing / misión inversa", "5 días en el mercado destino: reuniones, visitas, socios jurídicos y bancarios", "Informe de reuniones"],
     ["13–14", "Pilotos", "Negociación de pilotos, cartas de intención, condiciones", "LOI o piloto firmado"],
     ["15", "Inversión", "Preparación para inversores y fondos públicos (ENISA, Tamwilcom, etc., según elegibilidad)", "Data room básico"],
     ["16", "Demo Day", "Presentación de resultados verificados ante compradores e inversores", "Ficha de resultados"],
     ["+6 m / +12 m", "Seguimiento", "Encuesta y evidencia documental de contratos, empleo e ingresos", "Informe de seguimiento"]]

def talent_rows():
    return [["Módulo", "Horas (80 / 100 / 120)", "Contenido", "Evaluación"],
     ["M1 · Competencias digitales y IA aplicada al empleo", "16 / 20 / 24", "Ofimática avanzada, datos, IA generativa responsable para búsqueda de empleo y productividad", "Proyecto práctico"],
     ["M2 · Logística e industria 4.0", "16 / 20 / 24", "Cadena de suministro, puerto y zona franca, seguridad laboral, calidad, visitas técnicas", "Test + visita documentada"],
     ["M3 · Fundamentos de ciberseguridad y continuidad", "8 / 10 / 12", "Higiene digital, phishing, protección de datos; puente al Cyber Bridge", "Simulación"],
     ["M4 · Comunicación, liderazgo y trabajo en equipo intercultural", "12 / 14 / 16", "Comunicación profesional, negociación, trabajo binacional", "Presentación oral"],
     ["M5 · Idiomas profesionales (ES/FR/EN técnico)", "16 / 20 / 24", "Vocabulario sectorial, entrevistas, correo profesional", "Prueba de nivel pre/post"],
     ["M6 · Proyecto de transferencia a la comunidad", "8 / 10 / 12", "Cada participante diseña una acción de transferencia (taller, mentoría a menores, apoyo a cooperativa)", "Ficha de actividad"],
     ["M7 · Empleabilidad y emprendimiento", "4 / 6 / 8", "CV, entrevistas con empresas, autoempleo, derechos laborales", "Simulación de entrevista"],
     ["Mentoría individual (transversal)", "≥ 6 h por persona", "Mentor profesional asignado durante el itinerario y 3 meses después", "Plan individual"]]

def build():
    d = Doc("MASTER PROJECT", "Programa institucional de cooperación económica, tecnológica y humana España–Marruecos · 2027–2030",
            audience="Patronato, socios potenciales, autoridades, financiadores")
    d.cover(tags=["PROPUESTA"])
    S, P, I = T["S"]["total"], T["P"]["total"], T["I"]["total"]
    d.md(f"""
# Cómo leer este documento
Este Master Project transforma la propuesta inicial EUROAFRICA BRIDGE 2027 en un programa ejecutable. Distingue en todo momento entre hechos, hipótesis, propuestas, objetivos y decisiones pendientes:
> {TAGS_LEGEND}
**Fecha de corte de la investigación:** {data.CONSULT}. **Tipo de cambio de planificación:** 1 EUR = {str(data.FX).replace('.', ',')} MAD [[HIPÓTESIS]].
**Compromisos confirmados a la fecha:** ninguno con instituciones externas. Los convenios previos de la Fundación (p. ej. con la Association of Cooperation Tetouan, 21/01/2025) se citan como antecedentes, no como compromisos con este programa.
## Contenido
1. Resumen ejecutivo · 2. Revisión crítica de la propuesta inicial · 3. Identidad y posicionamiento · 4. Contexto y evidencias OSINT · 5. Benchmarking internacional · 6. Arquitectura integrada y EuroAfrica Bridge Passport · 7. Eje 1 Cyber Bridge · 8. Eje 2 Venture Bridge · 9. Eje 3 Talent Bridge · 10. Alianza con la Fundación Tanger Med · 11. Mapa de actores · 12. Financiación y sostenibilidad · 13. Protección de los intereses de EuroÁfrica · 14. Gobernanza, marco jurídico y compliance · 15. Plan operativo 2027 · 16. Medición de impacto · 17. Comunicación, Summit y Awards · 18. Red team y control de calidad · 19. Riesgos críticos · 20. Hoja de ruta 2028–2030 · 21. Decisiones pendientes
---
# 1. Resumen ejecutivo
**EUROAFRICA BRIDGE** es un programa plurianual (2027–2030) de la Fundación EuroÁfrica para convertir la proximidad entre España y Marruecos en resultados medibles: personas empleables, startups con clientes en el otro mercado y pymes más resilientes. Se articula en tres ejes conectados entre sí por un instrumento común, el **EuroAfrica Bridge Passport**.
| Eje | Qué hace | Resultado clave 2027 (escenario estratégico) |
|---|---|---|
| 1 · Cyber Bridge | Bootcamp binacional de 48 h sobre retos reales de ciberresiliencia logística e industrial, en entorno aislado, con acompañamiento posterior | 60 participantes · 12 equipos mixtos · 6 prototipos · 3 acompañados |
| 2 · Venture Bridge | Aceleración de 16 semanas orientada a ventas, con Passport to Market, Executive Twin y Soft Landing bidireccional | 8 startups · 40 reuniones B2B · 6 pilotos o LOI |
| 3 · Talent Bridge | Itinerarios de 80–120 h con mentoría, prácticas y movilidad; integra Women in Tomorrow's Industries | 40 jóvenes (≥ 50 % mujeres) · 10 ofertas de prácticas · 6 movilidades |
**Presupuesto 2027 recalculado** [[PROPUESTA]]: Piloto **{eur(P)}** · Estratégico **{eur(S)}** · Internacional **{eur(I)}** (incluye 7 % de indirectos y 5 % de contingencia). El cálculo de abajo arriba confirma los costes directos orientativos (≈ 50 k€ / 110 k€ / 190 k€); los totales suben al añadir indirectos, contingencia y una dirección profesional remunerada.
**Recomendación**: aprobar el **escenario estratégico** con ejecución modular y dos puntos Go/No-Go (31/03 y 30/06/2027). Si a 31/03 no se ha asegurado al menos el 60 % del escenario elegido, se ejecuta el **lanzamiento mínimo viable** (piloto) sin poner en riesgo a la Fundación.
**Socio ancla prioritario**: Fundación Tanger Med, con una propuesta de alianza en tres modalidades que posiciona a EuroÁfrica como aportadora de capacidades —red empresarial española y balear, metodología de aceleración bidireccional, acceso a financiación europea y cooperación descentralizada—, no como solicitante de fondos.
> !Decisiones que se solicitan al Patronato
> 1) Aprobar el programa y el escenario estratégico modular. 2) Autorizar la ronda de negociación de 30 días. 3) Aprobar la contratación de la dirección ejecutiva conforme a la Ley 50/2002 y a los estatutos. 4) Autorizar el registro de la marca EUROAFRICA BRIDGE. 5) Aprobar la aportación propia de {eur(data.FUNDING[0][4])}.
---
# 2. Revisión crítica de la propuesta inicial
La propuesta inicial tenía una intuición sólida —el Estrecho como espacio de oportunidad compartida— y tres ejes pertinentes. El análisis detectó siete debilidades que este documento corrige:
| Debilidad detectada | Riesgo | Corrección aplicada |
|---|---|---|
| Ejes concebidos como proyectos paralelos | Dispersión y triple coste de gestión | Arquitectura integrada con flujos de talento y prototipos entre ejes y un Passport único |
| Énfasis en eventos | Percepción de "foro de discursos" | Indicadores de resultado (pilotos, contratos, prácticas) y Summit solo como escaparate de resultados |
| Aceleradora genérica | Baja tracción comercial | Passport to Market, Reverse Pitch y Soft Landing con agenda B2B pre-cualificada |
| Unidireccionalidad implícita (Marruecos → España) | Pérdida de interés de socios marroquíes | Misión inversa: empresas españolas al ecosistema marroquí con el mismo método |
| Presupuestos sin base de cálculo | Infra o sobrefinanciación | Modelo de costes unitarios con fórmulas, tres escenarios y análisis de sensibilidad |
| Dependencia de grandes instituciones | Parálisis si una dice no | Go/No-Go y lanzamiento mínimo viable con socios ya vinculados (ACT Tetuán) |
| Rol de EuroÁfrica difuso | Aportar red y trabajo sin reconocimiento | Dirección ejecutiva remunerada conforme a ley, titularidad de marca, voto en comité estratégico |
---
# 3. Identidad y posicionamiento
## 3.1 Naming
Se **conserva EUROAFRICA BRIDGE** como denominación de referencia [[DECISIÓN]]. Se evaluaron alternativas ("Strait Bridge", "Gibraltar Talent Corridor", "Two Shores Program"): ninguna supera a la original en coherencia con la marca de la Fundación, comprensión en cuatro idiomas y capacidad de escalar a otros corredores euroafricanos. Arquitectura de marca: *EUROAFRICA BRIDGE* + *Cyber / Venture / Talent* + *Passport*. Registro recomendado en OEPM/EUIPO y OMPIC [[PENDIENTE]] tras búsqueda de anterioridades.
## 3.2 Concepto rector
> {TAGLINE}
## 3.3 Misión, visión y objetivos
**Misión.** {MISSION}
**Visión 2030.** {VISION}
| Código | Ámbito | Objetivo |
|---|---|---|
""" + "\n".join(f"| {o[0]} | {o[1]} | {o[2]} |" for o in OBJECTIVES) + f"""
## 3.4 Propuesta de valor por actor
| Actor | Problema que tiene | Lo que EUROAFRICA BRIDGE le resuelve |
|---|---|---|
| Fundación Tanger Med | Necesidad de prolongar su acción formativa hacia la inserción y la internacionalización | Puente operativo con empresas españolas, movilidad, metodología de aceleración y financiación europea complementaria |
| Empresas logísticas e industriales | Escasez de talento técnico y riesgo cibernético en la cadena de suministro | Acceso a talento pre-formado, soluciones de bajo coste a retos reales, visibilidad |
| Startups | Dificultad para vender fuera de su país | Agenda de compradores cualificada y apoyo regulatorio en el mercado destino |
| Universidades y escuelas | Necesidad de proyectos reales e internacionalización | Retos empresariales, movilidad, co-certificación, investigación aplicada |
| Jóvenes y mujeres | Barreras de acceso a empleo cualificado | Itinerario gratuito con mentoría, contacto directo con empresas y movilidad |
| Autoridades | Necesidad de resultados visibles de la cooperación bilateral | Indicadores auditables de empleo, innovación y cooperación |
## 3.5 Elementos diferenciales
""" + "\n".join("- " + x for x in DIFFERENTIATORS) + f"""
## 3.6 Narrativa institucional
Catorce kilómetros separan Europa de África en el Estrecho de Gibraltar. Por ese espacio circulan cada día mercancías, energía y datos; el reto ya no es mover cosas, sino conectar capacidades. EUROAFRICA BRIDGE parte de una tesis que la Fundación ha defendido en foros académicos: *la cooperación madura cuando deja de administrar proximidades y empieza a diseñar capacidades*. El programa no pide a nadie que comparta lo que ya tiene: propone construir juntos lo que ninguno de los dos lados podría construir solo.
![corridor.png](16)
## 3.7 Argumentario breve
- **Para autoridades:** cooperación bilateral con indicadores públicos, empleo juvenil y femenino, innovación aplicada; coste por beneficiario conocido.
- **Para empresas:** soluciones a problemas reales, talento pre-formado, acceso a mercado, visibilidad con retorno medible.
- **Para universidades:** retos reales para estudiantes, movilidad, publicaciones y transferencia.
- **Para financiadores:** marco lógico, gobernanza bilateral, cofinanciación diversificada y plan de sostenibilidad 2030.
## 3.8 Modelo de crecimiento internacional
2027: piloto Tánger–Tetuán / Baleares · 2028: segunda sede del bootcamp en Palma y apertura a Andalucía · 2029: réplica del método en un segundo corredor (p. ej. Senegal–Canarias o Túnez–Italia, a validar) · 2030: plataforma con franquicia metodológica y financiación UE plurianual.
---
# 4. Contexto y evidencias OSINT
La investigación se realizó en español, francés e inglés con fuentes oficiales y prensa económica; las fuentes en árabe se identifican como tarea pendiente para el anexo OSINT (no se localizaron documentos institucionales en árabe que alteren las conclusiones). Registro completo en **13_OSINT_AND_SOURCES**.
## 4.1 Ecosistema marroquí
- [[HECHO]] La Fundación Tanger Med concentra su acción en educación, salud, formación e inserción, infraestructura básica y actividades socioculturales, con fuerte foco en la provincia de Fahs Anjra (tangermed.ma, consulta {data.CONSULT}).
- [[HECHO]] En 2025 desarrolló jornadas de orientación con la Cité des Métiers et des Compétences de Tánger (OFPPT) (16/07/2025), un *Girls' Day* con la GIZ para unas 60 alumnas (24/05/2025) y apoyo a la inserción profesional de jóvenes con autismo (05/2025).
- [[HECHO]] El Grupo Tanger Med y la UM6P impulsan el campus 1337 MED en Tetuán (Parc Tetouan Shore, Martil), abierto en 2022; el 29/07/2025 firmaron un nuevo acuerdo que amplía la colaboración e incluye el *AI Tanger Med Program* con retos industriales reales.
- [[HECHO]] El Technopark (MITC) gestiona sedes en Casablanca, Rabat, Tánger y Agadir; acompañó a más de 500 empresas innovantes en 2025 y su directora general señala que existen startups marroquíes de ciberseguridad que ya exportan (Telquel Impact 05/2026; Medias24 09/04/2026).
- [[HECHO]] Según la ETF, el desempleo juvenil en Marruecos alcanza el 35,8 % (47,5 % entre mujeres jóvenes) y más del 30 % de los jóvenes de 15–29 años son NEET; el país ha desplegado Cités des Métiers et des Compétences en sus 12 regiones.
- [[HIPÓTESIS]] ENSA Tánger y la Universidad Abdelmalek Essaâdi disponen de perfiles de informática y redes adecuados para el Cyber Bridge; no se localizó una oferta específica de ciberseguridad en las fuentes consultadas [[PENDIENTE]].
**Implicación de diseño:** el ecosistema formativo y digital ya existe; el valor diferencial de EuroÁfrica está en la **conexión con empresas y mercados españoles**, la **movilidad** y la **orientación a resultados comerciales**. El programa debe derivar talento hacia 1337 MED, CMC y Technopark, no competir con ellos.
## 4.2 Ecosistema español
- [[HECHO]] INCIBE organiza con la OEA y la Universidad de León el Cybersecurity Summer BootCamp; la 11.ª edición (2026) reunió a 410 profesionales de 34 países, con 220 horas en 5 itinerarios.
- [[HECHO]] La AECID prevé cinco convocatorias en 2026 alineadas con el Plan Director 2024–2027; la convocatoria de *acciones de innovación* 2026 se publicó el 29/04/2026 e incluye a Marruecos en el grupo "Mundo Árabe"; las ONGD deben estar inscritas en el Registro de ONGD.
- [[HIPÓTESIS]] El ecosistema balear (ParcBit, UIB, Cámara de Comercio de Mallorca, empresas turísticas y de movilidad marítima) puede servir de base de *Soft Landing* y de patrocinio, dada la sede de la Fundación en Palma.
## 4.3 Ecosistema internacional
- [[HECHO]] Horizon Europe abrió la *Africa Initiative IV* (programa de trabajo 2026–2027, ≈ 605 M€), orientada a consorcios de investigación: encaje bajo como líder.
- [[HECHO]] La tercera y última convocatoria de Interreg NEXT MED 2021–2027 (turismo sostenible) cerró el 29/10/2026: no es una vía para 2027.
- [[HECHO]] Erasmus+ mantiene en 2027 las líneas de *Capacity Building* en juventud y en FP para el Mediterráneo Sur; plazos según fuentes secundarias: 02/03/2027 (juventud) y 12/05/2027 (FP) [[PENDIENTE]] confirmación en el Funding & Tenders Portal.
- [[HECHO]] La UE y Marruecos desarrollan una *Talent Partnership*; en turismo, un foro nacional con la OIT definió una hoja de ruta que incluye el desarrollo de competencias de mujeres y jóvenes.
---
# 5. Benchmarking internacional
Se analizaron doce iniciativas comparables. La tabla resume su modelo y lo que EUROAFRICA BRIDGE adapta sin copiar.
| Iniciativa | Modelo | Lección | Adaptación en EUROAFRICA BRIDGE |
|---|---|---|---|
""" + "\n".join(f"| {b[0]} | {b[2]} | {b[6]} | {b[7]} |" for b in data.BENCH) + f"""
**Síntesis.** Los programas que funcionan comparten tres rasgos: (1) retos y clientes reales desde el primer día; (2) gobernanza con socios que aportan recursos propios; (3) medición pública de resultados. Los errores recurrentes son la dependencia de una sola subvención, la formación genérica sin conexión con empleadores y la ausencia de seguimiento post-programa. EUROAFRICA BRIDGE incorpora los tres rasgos y blinda los tres errores mediante financiación mixta, Reverse Pitch y seguimiento a 6 y 12 meses.
---
# 6. Arquitectura integrada
![integration.png](16)
## 6.1 Flujos entre ejes
- **Talent → Cyber:** los participantes de Talent con mejor desempeño en el módulo M3 acceden a plazas reservadas (20 %) en el bootcamp.
- **Cyber → Venture:** los dos mejores prototipos acceden directamente a la siguiente cohorte de Venture Bridge o a un "pre-acelerador" de 4 semanas.
- **Venture → Talent:** cada startup se compromete a ofrecer al menos una práctica o un proyecto remunerado a participantes de Talent [[OBJETIVO]].
- **Empresas → todo el programa:** retos (Cyber), Reverse Pitch (Venture), prácticas y mentores (Talent).
- **Universidades:** rigor académico, evaluación pre/post y certificado conjunto de aprovechamiento (sujeto a convenio).
## 6.2 EuroAfrica Bridge Passport
Instrumento transversal que registra, para cada participante, un **ID único**, las competencias acreditadas, los proyectos realizados, las movilidades y las oportunidades recibidas. Evita el doble cómputo de beneficiarios y convierte el programa en una red persistente de *alumni*.
| Dimensión | Evaluación | Decisión |
|---|---|---|
| Tecnológica | Viable con credenciales digitales abiertas (estándar Open Badges / credenciales verificables) y un CRM; sin necesidad de desarrollo a medida en 2027 | MVP en 2027 con herramientas existentes; plataforma propia solo si hay financiación UE |
| Jurídica | Tratamiento de datos personales en dos jurisdicciones (RGPD y Ley marroquí 09-08 / CNDP); transferencias internacionales | Consentimiento explícito, minimización, contrato de encargo, evaluación de impacto si se escala [[REVISIÓN LEGAL]] |
| Económica | {eur(2000)} (estratégico) – {eur(5000)} (internacional) en 2027 | Incluido en presupuesto (línea E1) |
| Operativa | Requiere disciplina de registro en cada actividad | Responsable de datos designado; registro en el acto de acreditación |
## 6.3 Cinco innovaciones adicionales
| Innovación | Utilidad | Coste 2027 | Dificultad | Riesgos | Impacto previsto |
|---|---|---|---|---|---|
| **Reverse Pitch empresarial** | Las empresas exponen problemas; las startups compiten por resolverlos | 1.500 € | Baja | Empresas que no participen | Alto: genera pilotos |
| **Executive Twin** | Cada startup recibe un mentor directivo del otro país y uno del propio | Pro bono + 80 €/h | Media | Disponibilidad de directivos | Alto: abre redes |
| **Bridge Fellows** | Alumni de 2027 actúan como mentores junior y embajadores en 2028 | Simbólico (certificado, viaje al Summit) | Baja | Abandono | Medio-alto: sostenibilidad |
| **Strait Resilience Index** | Diagnóstico anónimo de ciberresiliencia de 30 pymes logísticas ES/MA elaborado por los equipos | 1.000–2.000 € (en S/I) | Media | Confidencialidad | Alto: visibilidad y valor para empresas |
| **Community Transfer Credits** | Cada participante de Talent devuelve 10 h a su comunidad de origen (talleres, mentoría escolar) | 0 € adicional (M6) | Baja | Seguimiento | Medio: impacto territorial |
| **Open Results Dashboard** | Indicadores del programa públicos y actualizados trimestralmente | Incluido en E2 | Baja | Exposición si no se cumplen metas | Alto: confianza de financiadores |
---
# 7. Eje 1 · EUROAFRICA CYBER BRIDGE
## 7.1 Propósito
Programa de ciberresiliencia aplicada a logística, industria e infraestructuras digitales, con un **bootcamp transfronterizo de 48 horas** como núcleo, precedido de formación preparatoria y seguido de acompañamiento de prototipos. Enfoque: **defensa, continuidad y factor humano en pymes**, no ofensiva.
> !Regla de seguridad no negociable
> Todos los ejercicios se realizan en un entorno de simulación aislado (cyber range) diseñado para el evento. Ningún participante actúa sobre sistemas reales de empresas o terceros. Cada participante firma reglas de compromiso. Las empresas aportan escenarios anonimizados, nunca credenciales ni accesos reales.
## 7.2 Perfiles y criterios de selección
| Perfil | Proporción | Requisitos |
|---|---|---|
| Estudiantes y titulados en informática, redes, telecomunicaciones | 50 % | Último curso o titulación reciente; prueba técnica online |
| Perfiles de negocio, logística, derecho, comunicación | 30 % | Motivación y proyecto; prueba de caso |
| Profesionales junior de pymes y operadores logísticos | 20 % | Propuesta de la empresa |
Criterios: 40 % prueba técnica o de caso, 25 % motivación, 20 % diversidad (objetivo ≥ 35 % mujeres), 15 % complementariedad del equipo. Paridad de nacionalidad ES/MA (±10 %). Reserva del 20 % para participantes de Talent Bridge.
## 7.3 Formación preparatoria (20 h, online, septiembre–octubre)
Fundamentos de seguridad de redes y sistemas OT/IT en logística · Gestión de incidentes y continuidad de negocio (marco ISO 22301 / NIST CSF, nivel introductorio) · IA defensiva: detección de anomalías y análisis de registros · Seguridad de la cadena de suministro y proveedores · Factor humano, ingeniería social y cultura de seguridad · Marco legal ES/MA/UE (incluida la Ley marroquí 05-20 sobre ciberseguridad y la Directiva NIS2, a nivel divulgativo).
## 7.4 Retos tipo (a validar con empresas)
1. **Ransomware en un sistema de gestión de almacenes** de una pyme logística simulada: contención y recuperación.
2. **Proveedor comprometido** en la cadena de suministro portuaria: detección y aislamiento.
3. **Phishing dirigido a personal de aduanas/expedición**: programa de concienciación de bajo coste.
4. **Continuidad operativa de una pyme industrial** sin equipo de TI: kit mínimo de resiliencia.
## 7.5 Programa minuto a minuto
""")
    d.table(bootcamp_rows(), widths=[2.8, 3.3, 10.5])
    d.md(f"""
## 7.6 Necesidades técnicas
Cyber range aislado con máquinas virtuales por equipo · red Wi-Fi segregada · 1 portátil por participante (propio, con verificación) · repositorio cerrado · sala principal para 60–80 personas + salas de equipo · zona de descanso · soporte técnico 24 h · protocolo de seguridad física y sanitario.
## 7.7 Mentoría, premios y acompañamiento
Ratio 1 mentor/2 equipos. Premios orientados a la continuidad (no monetarios en lo esencial): acceso a Venture Bridge, 3 meses de acompañamiento técnico, certificaciones o formación, presentación ante empresas en el Summit. Los prototipos seleccionados reciben un plan de trabajo de 3 meses con una empresa ancla.
## 7.8 Certificación
Certificado conjunto de aprovechamiento EuroÁfrica + entidad académica, **sujeto a convenio** [[PENDIENTE]]. No se presenta como título oficial.
## 7.9 Presupuesto y evaluación
Coste del eje: Piloto {eur(AX['Cyber']['P'])} · Estratégico {eur(AX['Cyber']['S'])} · Internacional {eur(AX['Cyber']['I'])}. Evaluación: test pre/post, rúbrica de jurado, encuesta de satisfacción, seguimiento de prototipos a 3 y 6 meses.
## 7.10 Empresas y entidades a implicar
| Aporte | Perfil de entidad (ejemplos a contactar, sin compromiso) |
|---|---|
| Retos | Operadores portuarios y logísticos de Tanger Med, navieras del Estrecho, industria de automoción de Tanger Automotive City |
| Mentores | INCIBE, empresas de ciberseguridad españolas y marroquíes, startups exportadoras del Technopark |
| Herramientas | Proveedores de cyber range y soluciones de seguridad (aportación en especie) |
| Patrocinio | Telecomunicaciones, banca, energía, aseguradoras |
| Prácticas | Integradores TI, SOC gestionados, departamentos TI de operadores logísticos |
---
# 8. Eje 2 · EUROAFRICA VENTURE BRIDGE
## 8.1 Propósito
Aceleradora transfronteriza de **5–10 startups** cuyo objetivo principal es generar **oportunidades comerciales verificables** en el mercado del otro país. Sectores prioritarios: ciberseguridad, logística inteligente, energías limpias, IA aplicada y digitalización industrial.
## 8.2 Convocatoria y bases (resumen)
Elegibles: sociedades constituidas en España o Marruecos, producto en mercado o MVP con clientes, equipo con dedicación completa de al menos dos personas, voluntad de implantación en el otro mercado. Composición objetivo: ≥ 3 startups de cada país. Sin cuota de inscripción y **sin toma de participación** en 2027 [[DECISIÓN]]. Bases completas en 08_LEGAL_AND_GOVERNANCE.
**Criterios de selección:** tracción y clientes (25 %), encaje con retos de empresas ancla (20 %), potencial en el mercado destino (20 %), equipo (15 %), impacto (empleo, sostenibilidad, inclusión) (10 %), compromiso con el programa (10 %).
## 8.3 Programa de 16 semanas
""")
    d.table(venture_rows(), widths=[2.2, 3.2, 7.2, 4.0])
    d.md(f"""
## 8.4 Passport to Market (por startup)
Documento de trabajo vivo con ocho secciones: (1) análisis del mercado objetivo; (2) clientes potenciales identificados con nombre de organización y decisor tipo; (3) competencia; (4) requisitos regulatorios; (5) estrategia comercial y precio; (6) agenda de reuniones; (7) propuesta de implantación (filial, socio, distribuidor o venta directa); (8) indicadores de resultado. Plantilla en 09_OPERATIONAL_PLANNING/Manual.
## 8.5 Bidireccionalidad
- **Soft Landing en España** (Palma y, según sector, Madrid, Barcelona o Algeciras): 5 días con agenda B2B, asesoría jurídica y bancaria, visita a clientes.
- **Misión inversa a Marruecos**: 2–5 empresas o startups españolas visitan Tánger-Tetuán con agenda preparada por socios locales (CRI, Technopark, Cámara Española de Comercio) para explorar clientes, socios industriales o implantación.
- **Executive Twin**: cada startup tiene un mentor directivo del mercado destino y otro de su propio ecosistema.
## 8.6 Seguimiento
A 6 y 12 meses: contratos firmados, ingresos en mercado destino, empleo creado, financiación captada. Se solicita evidencia documental y se publica de forma agregada.
## 8.7 Presupuesto
Piloto {eur(AX['Venture']['P'])} · Estratégico {eur(AX['Venture']['S'])} · Internacional {eur(AX['Venture']['I'])}.
---
# 9. Eje 3 · EUROAFRICA TALENT BRIDGE
## 9.1 Propósito
Programa de movilidad social, formación y empleabilidad para jóvenes de 18–30 años de la región Tánger-Tetuán-Alhucemas (con prioridad a las zonas de intervención de la Fundación Tanger Med, a acordar) y, en escala internacional, para jóvenes residentes en Baleares, incluidas personas migrantes jóvenes, línea en la que la Fundación ya tiene experiencia.
## 9.2 Diagnóstico territorial (abril–mayo 2027)
Entrevistas a 10–15 empleadores, revisión de datos de ANAPEC/OFPPT, grupos focales con jóvenes y asociaciones, mapa de oferta formativa existente para evitar duplicidades. Resultado: perfiles prioritarios y ajuste del itinerario.
## 9.3 Selección transparente
Convocatoria pública en ES/FR/AR · criterios publicados · comité mixto con miembro independiente · puntuación: situación socioeconómica (30 %), motivación (25 %), potencial y prueba de nivel (25 %), adecuación al itinerario (20 %) · cuota mínima del 50 % de mujeres · reserva para personas con discapacidad · resolución motivada y vía de reclamación.
## 9.4 Itinerario modular (80, 100 o 120 horas)
""")
    d.table(talent_rows(), widths=[4.6, 2.6, 6.4, 3.0])
    d.md(f"""
## 9.5 Women in Tomorrow's Industries
Línea integrada con: cuota ≥ 50 %, mentoras profesionales, módulo de liderazgo, visitas a entornos industriales con referentes femeninas, conciliación (horarios y apoyo a transporte), y continuidad del itinerario iniciado por acciones de orientación ya existentes en la zona, como el *Girls' Day* de la Fundación Tanger Med con la GIZ.
## 9.6 Movilidad, prácticas e inserción
- Movilidad corta (7 días) a España para un grupo seleccionado: visitas a empresas, centros de FP y universidades.
- Prácticas: **solo se ofrecen las formalizadas por escrito** por empresas [[REVISIÓN LEGAL]]. No se prometen empleos, visados ni prácticas no acordados.
- Acompañamiento individualizado durante 3 meses tras el itinerario; encuesta de inserción a 6 meses.
## 9.7 Protección, igualdad y seguridad
Protocolo de prevención del acoso y de protección de personas vulnerables · seguro de accidentes y responsabilidad civil para todas las actividades · seguro de viaje con repatriación en movilidades · cartas de invitación, asistencia en el trámite de visado Schengen de corta duración y plan B virtual en caso de denegación · consentimiento informado, también para imagen · canal de denuncias confidencial · cumplimiento de la normativa laboral de ambos países para prácticas.
## 9.8 Presupuesto
Piloto {eur(AX['Talent']['P'])} · Estratégico {eur(AX['Talent']['S'])} · Internacional {eur(AX['Talent']['I'])}.
---
# 10. Alianza estratégica con la Fundación Tanger Med
Dossier completo en francés en **04_TANGER_MED_PARTNERSHIP**. Síntesis:
**Necesidades que EuroÁfrica puede cubrir sin duplicar:** (1) prolongar la orientación y la formación hacia la inserción real con empresas; (2) internacionalizar las iniciativas con una red española y europea; (3) atraer financiación europea y de cooperación descentralizada complementaria; (4) movilidad formativa hacia España; (5) metodología de aceleración bidireccional para el ecosistema de startups ligado al complejo portuario.
| | Modalidad 1 · Socio institucional | Modalidad 2 · Socio estratégico y cofinanciador | Modalidad 3 · Socio fundador de la plataforma |
|---|---|---|---|
| Aportación | Aval institucional, difusión, espacios | Cofinanciación anual + espacios + retos + mentores | Cofinanciación plurianual 2027–2030 + co-diseño |
| Responsabilidades | Participación en comité asesor | Co-dirección del Talent Bridge en territorio; selección conjunta | Co-presidencia del Comité Estratégico; co-titularidad de resultados |
| Gobernanza | Voz en comité asesor | Voto en Comité Estratégico | Voto + co-presidencia + derecho de veto sobre actividades en su territorio |
| Financiación orientativa | 0 € en caja | 30–45 k€/año | 60–90 k€/año (4 años) |
| Comunicación | Mención como entidad colaboradora | Co-branding en el eje Talent y en el Summit | Co-branding en todo el programa ("en alianza con") |
| Beneficios | Visibilidad internacional | Resultados en su territorio, red española, informes de impacto | Plataforma propia de cooperación euroafricana con proyección 2030 |
---
# 11. Mapa de actores y estrategia de captación
El CRM (10_CRM_AND_STAKEHOLDERS) contiene **más de 60 entidades** clasificadas en socios fundadores, institucionales, académicos, tecnológicos, industriales, patrocinadores, financiadores, de movilidad, de empleabilidad y de comunicación. Los responsables nominales y los datos de contacto **no se han inventado**: se indica el rol a contactar y el estado de verificación.
## 11.1 TOP 15 interlocutores prioritarios
| # | Entidad | País | A quién | Qué ofrecer / pedir | Compromiso concreto |
|---|---|---|---|---|---|
""" + "\n".join(f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]} |" for r in TOP15) + f"""
---
# 12. Financiación y sostenibilidad económica
## 12.1 Presupuesto 2027 por escenario
""")
    d.table(budget_summary_table(), widths=[2.3, 2.0, 1.9, 2.0, 2.1, 2.3, 1.9, 2.0], size=8.2)
    d.md("""*Tipo de cambio: """ + data.FX_NOTE + """*
![budget_axis.png](15)
""")
    d.table(axis_table(), widths=[6.6, 3.3, 3.3, 3.3])
    d.md("""
## 12.2 Plan de financiación
Ninguna fuente está confirmada. El plan distingue **confirmada / potencial / pendiente** y deja visible el déficit a cubrir.
""")
    d.table(funding_table(), widths=[6.0, 3.3, 2.4, 2.4, 2.4], size=8.2)
    d.md(f"""
![funding_mix.png](13)
## 12.3 Las cinco oportunidades de financiación más adecuadas
| # | Oportunidad | Plazo | Encaje | Próximo paso |
|---|---|---|---|---|
| 1 | Fundación Tanger Med – alianza plurianual (negociación directa) | Enero–marzo 2027 | Muy alto | Reunión exploratoria |
| 2 | Erasmus+ CB VET – Mediterráneo Sur (ERASMUS-EDU-2027-CB-VET-SMC) | 12/05/2027 (a confirmar) | Alto (Talent + Cyber) | Sondear OFPPT/CMC y un centro de FP balear |
| 3 | AECID – acciones de innovación (patrón 2026) | Previsible Q2 2027 | Alto | Verificar inscripción en Registro ONGD |
| 4 | Cooperación descentralizada Illes Balears / Fons Mallorquí | Primer semestre 2027 (a verificar) | Alto | Revisar bases y registro autonómico |
| 5 | Patrocinio corporativo por niveles | Ciclos Q4/Q1 | Alto | Primera ola de 20 empresas en enero |
**Descartadas** para 2027: Interreg NEXT MED (convocatoria final cerrada el 29/10/2026); Horizon Europe Africa Initiative IV como líder (orientación investigadora; solo como socio). **Condicionada:** Erasmus+ CB Youth (02/03/2027) solo si el consorcio está cerrado antes del 22/01/2027.
## 12.4 Sostenibilidad
Objetivo 2030: ningún financiador > 35 % del presupuesto; ≥ 25 % de financiación privada; ≥ 15 % de ingresos por servicios (programas *in company*, ediciones a medida para otras regiones, Strait Resilience Index). El modelo financiero (07_FUNDING_AND_FINANCE) incluye tesorería mensual, sensibilidad y coste por resultado.
---
# 13. Protección de los intereses institucionales de EuroÁfrica
| Riesgo para EuroÁfrica | Mecanismo de protección |
|---|---|
| Aportar red y trabajo sin recursos | Dirección ejecutiva y coordinación **presupuestadas** (línea A) como condición de todo convenio específico |
| Pérdida del reconocimiento como impulsora | Cláusula de identidad: "programa impulsado y coordinado por la Fundación EuroÁfrica" en todo material; marca registrada a nombre de EuroÁfrica con licencia de uso no exclusiva a socios |
| Exclusión de decisiones | Presidencia o co-presidencia del Comité Estratégico y Dirección Ejecutiva; voto de calidad en asuntos operativos |
| Pérdida de acceso a datos y resultados | Derecho de acceso a indicadores y al Passport; co-titularidad de informes |
| Apropiación de la metodología | Propiedad intelectual de la metodología (Passport to Market, Executive Twin, Passport) de EuroÁfrica; licencias por convenio |
| Discontinuidad | Convenio marco 2027–2030 con renovación anual de convenios específicos |
**Compatibilidad legal de la remuneración** [[REVISIÓN LEGAL]]: según el artículo 15.4 de la Ley 50/2002 de Fundaciones, los patronos ejercen su cargo gratuitamente, pero el Patronato puede fijar una retribución adecuada a los patronos que presten servicios distintos de los propios del cargo, **previa autorización del Protectorado** y salvo disposición contraria del fundador. Además, los contratos entre la fundación y sus patronos requieren autorización del Protectorado (art. 28). Opciones: (a) contratar una dirección ejecutiva profesional no patrona; (b) solicitar autorización del Protectorado si la dirección la ejerce un patrono. En ambos casos: proceso documentado, retribución a precio de mercado, contabilidad separada del programa y compatibilidad con las reglas de cada financiador.
---
# 14. Gobernanza, marco jurídico y compliance
![governance.png](15)
## 14.1 Órganos
| Órgano | Composición | Funciones | Frecuencia |
|---|---|---|---|
| Comité Estratégico Bilateral | Socios fundadores ES y MA (2 por parte máx.) + Presidencia EuroÁfrica | Estrategia, presupuesto anual, aprobación de socios, Go/No-Go | Semestral + extraordinarias |
| Dirección Ejecutiva | Fundación EuroÁfrica | Ejecución, contratación, reporting, relaciones institucionales | Continua |
| Comités técnicos (Cyber, Venture, Talent) | Socios académicos, empresas, coordinadores | Diseño de contenidos, selección, evaluación | Mensual durante ejecución |
| Comité Financiero y de Auditoría | Representante de cada socio financiador + miembro independiente | Control presupuestario, tesorería, auditoría | Trimestral |
| Consejo Asesor | Empresas, universidades, expertos | Orientación, red, mentoría | Anual |
## 14.2 Toma de decisiones
Consenso como regla; mayoría de 2/3 del Comité Estratégico para presupuesto y entrada de socios; veto territorial de cada socio fundador sobre actividades en su territorio; decisiones operativas por la Dirección Ejecutiva dentro del presupuesto aprobado; gastos > 5.000 € con doble firma.
## 14.3 Modelo jurídico recomendado
**2027:** convenio marco de colaboración + convenios específicos por eje, sin crear nueva persona jurídica [[DECISIÓN]]. Cada parte contrata y paga en su jurisdicción. **2028+:** si se obtiene financiación UE, acuerdo de consorcio conforme al modelo del programa; valorar una agrupación sin personalidad jurídica con ONGD líder para AECID. **No** se recomienda constituir una fundación binacional hasta que existan tres años de ejecución y financiación plurianual.
**Implicaciones España–Marruecos:** ley aplicable y jurisdicción pactadas por convenio; protección de datos (RGPD y Ley 09-08, autorizaciones de transferencia ante la CNDP si procede); retenciones fiscales de honorarios y convenio para evitar la doble imposición; régimen de prácticas en cada país; visados; seguros; cumplimiento de la Ley 49/2002 en patrocinios (convenio de colaboración empresarial, art. 25) frente a patrocinio publicitario (con IVA).
## 14.4 Compliance
Código ético · política de conflictos de interés con declaración anual · procedimiento de contratación (tres ofertas > 3.000 €; publicidad > 15.000 €; reglas del financiador si son más estrictas) · gestión documental con expediente por actividad · registro de tratamientos de datos · política de igualdad y no discriminación · protocolo de salvaguarda · auditoría anual externa del programa.
## 14.5 Matriz RACI (resumen)
| Actividad | Patronato | Comité Estratégico | Dirección Ejecutiva | Comités técnicos | Comité Financiero | Socio territorial |
|---|---|---|---|---|---|---|
| Aprobar programa y presupuesto | A | R | C | I | C | C |
| Firmar convenios | A | C | R | I | I | R |
| Seleccionar beneficiarios | I | I | A | R | I | C |
| Contratar proveedores | I | I | A/R | C | C | I |
| Reporting e impacto | I | A | R | C | C | I |
| Auditoría | I | I | C | I | A/R | I |
Matriz completa en 09_OPERATIONAL_PLANNING.
## 14.6 Documentos jurídicos preparados
MoU · Convenio marco · Convenios específicos (Cyber, Venture, Talent) · Carta de adhesión institucional · Carta de compromiso empresarial · Acuerdo de patrocinio · NDA · Acuerdo de mentores · Bases de selección (beneficiarios y startups) · Consentimientos. **Todos requieren revisión de abogado antes de su firma**; especialmente: convenio marco, acuerdo de patrocinio (fiscalidad), bases (protección de datos y no discriminación) y consentimientos de menores si se ampliara a < 18 años (no previsto).
---
# 15. Plan operativo 2027
![gantt.png](17)
## 15.1 Hitos
| Fecha | Hito | Condición |
|---|---|---|
| 29/01/2027 | Ronda de 30 días cerrada | ≥ 8 reuniones celebradas |
| 26/02/2027 | MoU con ≥ 1 socio ancla marroquí | Firma |
| 31/03/2027 | **Go/No-Go 1** – elección de escenario | ≥ 60 % del escenario con compromiso escrito |
| 09/05/2027 | Cierre convocatoria Venture | ≥ 15 candidaturas válidas |
| 30/06/2027 | **Go/No-Go 2** – ejecución 2.º semestre | ≥ 80 % de financiación del escenario firmada |
| 22–24/10/2027 | Bootcamp Cyber Bridge | Seguro y entorno validados |
| 25–26/11/2027 | Summit + Demo Day + Awards | Resultados verificados |
| 17/12/2027 | Informe anual de impacto | Evaluación externa |
## 15.2 Sistema Go/No-Go
| Puerta | Pregunta | Go | Go reducido | No-Go |
|---|---|---|---|---|
| G1 (31/03) | ¿Hay socios y financiación? | ≥ 60 % del escenario estratégico | 60 % del piloto | < 60 % del piloto → aplazar a 2028 y mantener solo actividades sin coste |
| G2 (30/06) | ¿Se puede ejecutar el 2.º semestre? | ≥ 80 % firmado | Reducir número de participantes | Cancelar movilidad y Summit; mantener bootcamp y cohorte mínima |
| G3 (15/09) | ¿Están listos bootcamp y cohortes? | Seguridad, espacios y seguros confirmados | Aplazar 4 semanas | Cancelar evento afectado |
## 15.3 Tres planes alternativos
| | Ejecución completa | Financiación parcial | Lanzamiento mínimo viable |
|---|---|---|---|
| Presupuesto | {eur(T['I']['total'])} | {eur(T['S']['total'])} | {eur(T['P']['total'])} |
| Cyber | 80 participantes, 16 equipos | 60 / 12 | 40 / 8 |
| Venture | 10 startups, 5 soft landings | 8 / 3 | 5 / 1 |
| Talent | 60 jóvenes, 3 grupos, 12 movilidades | 40 / 2 / 6 | 25 / 1 / 0 |
| Summit | Summit completo + Awards | Summit ligero | Demo Day integrado |
| Socios mínimos | Tanger Med modalidad 3 + 8 empresas + UE | Tanger Med modalidad 2 + 6 empresas | ACT Tetuán + 1 académico + 3 empresas |
## 15.4 Primeros 90 días
Plan semanal detallado en 14_FIRST_90_DAYS (13 semanas, del 04/01 al 04/04/2027), con responsables, documentos, reuniones y condiciones de aprobación. La hoja de ruta de negociación de 30 días comienza el **14/12/2026**.
---
# 16. Medición de impacto
## 16.1 Teoría del cambio
![toc.png](17)
**Supuesto central:** si jóvenes, startups y pymes de ambas orillas trabajan juntos en problemas reales, con empresas comprometidas desde el inicio y un seguimiento riguroso, se generan oportunidades de empleo y negocio que no surgirían de relaciones bilaterales aisladas.
## 16.2 Marco lógico (resumen)
| Nivel | Lógica | Indicador | Fuente | Supuestos |
|---|---|---|---|---|
| Impacto | Corredor estable de talento e innovación ES–MA | Nº de empresas y personas con relación económica estable a 2030 | Seguimiento Passport | Estabilidad política y económica |
| Resultado 1 | Mejor empleabilidad | Inserción a 6 meses ≥ 40 % | Encuesta | Demanda de empleo en la región |
| Resultado 2 | Oportunidades comerciales | ≥ 6 pilotos/LOI; ≥ 2 contratos a 12 m | Documentos | Empresas ancla comprometidas |
| Resultado 3 | Pymes más resilientes | 6 prototipos; 3 en acompañamiento | Actas | Retos reales disponibles |
| Producto | Personas formadas y aceleradas | 116 beneficiarios únicos (estratégico) | Passport | Convocatorias con demanda |
## 16.3 Indicadores (escenario estratégico)
| Código | Nivel | Eje | Indicador | Meta | Fuente | Periodicidad |
|---|---|---|---|---|---|---|
""" + "\n".join(f"| {k[0]} | {k[1]} | {k[2]} | {k[3]} | {k[5]} | {k[6]} | {k[8]} |" for k in data.KPIS) + f"""
**Regla anti doble cómputo:** cada persona tiene un ID Passport; los beneficiarios se cuentan una sola vez aunque participen en varios ejes; las participaciones se reportan aparte.
## 16.4 Contribución a los ODS
| ODS | Contribución concreta |
|---|---|
| 4 · Educación de calidad | Itinerarios de 80–120 h, competencias digitales certificadas |
| 5 · Igualdad de género | ≥ 50 % mujeres en Talent; Women in Tomorrow's Industries |
| 8 · Trabajo decente | Prácticas formalizadas, inserción, startups con contratos |
| 9 · Industria e innovación | Prototipos de ciberresiliencia para pymes logísticas |
| 10 · Reducción de desigualdades | Selección con criterio socioeconómico, gastos cubiertos |
| 17 · Alianzas | Gobernanza bilateral público-privada |
Modelos de informe trimestral y anual en 12_IMPACT_AND_KPIS.
---
# 17. Comunicación, Summit y Awards
**Mensaje central:** *Dos orillas, un mismo futuro: talento, innovación y prosperidad compartida.*
**Reglas:** solo se citan socios con documento firmado; los logos de socios potenciales no se usan hasta su confirmación; toda cifra publicada es verificable.
Plan 2027: identidad visual coherente con el logotipo de la Fundación (verde y azul) · microsite trilingüe con panel de resultados · LinkedIn como canal principal institucional · medios económicos españoles y marroquíes · campañas de captación por eje (universidades, asociaciones, redes de startups) · documentación audiovisual con consentimiento · historias de impacto trimestrales.
**EuroAfrica Innovation & Impact Summit** (25–26/11/2027, Tánger o Tetuán, sujeto a viabilidad): Demo Day de Venture Bridge · demostraciones de prototipos Cyber · reuniones B2B programadas · testimonios de Talent · presentación del informe de impacto · EuroAfrica Bridge Awards. Sin paneles de discursos institucionales de más de 15 minutos.
**EuroAfrica Bridge Awards:** cinco categorías (Startup puente, Prototipo resiliente, Talento del Estrecho, Empresa comprometida, Mujer en las industrias del mañana). Jurado independiente, criterios publicados y evidencias verificables.
---
# 18. Red team y control de calidad
| Perspectiva | Crítica principal | Corrección incorporada |
|---|---|---|
| Director de la Fundación Tanger Med | "¿Qué aportáis que no tengamos ya con 1337, CMC y nuestros programas?" | Complementariedad explícita: inserción con empresas españolas, movilidad, aceleración bidireccional, financiación UE; derivación en lugar de competencia |
| Responsable europeo de financiación | "Sin consorcio ni trayectoria en fondos UE, la elegibilidad es débil" | 2027 se financia con fuentes nacionales y privadas; la UE entra en 2028 con un consorcio probado en el piloto |
| Empresario | "¿Qué gano por 10.000 €?" | Niveles de patrocinio con retorno medible: reto propio, acceso prioritario a talento, informe de resultados |
| Auditor | "Riesgo de conflicto de interés en la dirección" | Art. 15.4 y 28 Ley 50/2002; comité financiero con miembro independiente; contabilidad separada |
| Director de operaciones | "Demasiadas actividades para un equipo pequeño" | Calendario escalonado (Talent y Venture en paralelo, Cyber en octubre); Plan Mínimo Viable; manual de ejecución |
**Coherencia verificada:** las cifras de participantes, presupuesto, cronograma e indicadores proceden de una única fuente de datos que alimenta todos los documentos y hojas de cálculo. El registro de hipótesis, decisiones y fuentes está en 00_READ_ME y 13_OSINT_AND_SOURCES.
---
# 19. Riesgos críticos
![risk_heat.png](11)
| ID | Riesgo | P | I | Mitigación |
|---|---|---|---|---|
""" + "\n".join(f"| {r[0]} | {r[1]} | {r[3]} | {r[4]} | {r[5]} |" for r in data.RISKS if r[3] * r[4] >= 12) + """
Matriz completa con disparadores y responsables en 09_OPERATIONAL_PLANNING.
---
# 20. Hoja de ruta 2028–2030
| Año | Foco | Escala orientativa |
|---|---|---|
| 2028 | Consolidación: segunda sede del bootcamp en Palma; primera candidatura UE como coordinador o socio | 2 cohortes Talent, 10 startups, 100 participantes Cyber |
| 2029 | Expansión: réplica en un segundo corredor euroafricano a validar; Bridge Fellows activos | 150–200 beneficiarios/año |
| 2030 | Plataforma: financiación plurianual, servicios propios ≥ 15 % del presupuesto, informe de impacto de cuatro años | Programa sostenible y replicable |
---
# 21. Decisiones pendientes de aprobación
1. Escenario 2027 y aportación propia de la Fundación (Patronato).
2. Fórmula de contratación de la dirección ejecutiva y, en su caso, solicitud de autorización al Protectorado.
3. Registro de la marca EUROAFRICA BRIDGE.
4. Inicio de la ronda de contactos de 30 días y envío de las cartas preparadas (nada se envía sin autorización expresa).
5. Decisión sobre la candidatura Erasmus+ CB Youth (fecha límite interna 22/01/2027).
6. Comprobación de la inscripción en el Registro de ONGD de la AECID.
7. Sede del bootcamp 2027 (hipótesis: 1337 MED o ENSA Tánger).
**Antecedentes de la Fundación (archivos internos):**
""" + "\n".join("- " + x for x in data.TRACK_RECORD))
    out = os.path.join(ROOT, "01_MASTER_PROJECT", "EUROAFRICA_BRIDGE_MASTER_PROJECT_2027-2030_ES.docx")
    return d.save(out)

if __name__ == "__main__":
    print(build())
