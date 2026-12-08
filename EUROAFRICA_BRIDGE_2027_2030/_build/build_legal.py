# -*- coding: utf-8 -*-
import os, data
from lib_docx import Doc, ROOT

F = data.FOUNDATION
OUT = lambda n: os.path.join(ROOT, "08_LEGAL_AND_GOVERNANCE", n)
WARN = "> !Borrador para revisión jurídica\n> Este documento es un modelo editable. No debe firmarse sin revisión de abogado en España y, cuando intervenga una entidad marroquí, de asesor jurídico en Marruecos. Los campos [●] deben completarse."
WARN_FR = "> !Projet soumis à revue juridique\n> Ce document est un modèle modifiable. Il ne doit pas être signé sans revue par un avocat en Espagne et un conseil juridique au Maroc. Les champs [●] sont à compléter."
EA = f"**{F['name']}**, con NIF {F['nif']}, domicilio en {F['seat']}, inscrita en el {F['registry']}, representada por D. {F['president']}, en su calidad de Presidente (en adelante, «EuroÁfrica»)"
EA_FR = f"**La Fondation EuroÁfrica** (Fundación para la Cooperación Empresarial, Social y Cultural entre África y Europa), NIF {F['nif']}, dont le siège est situé {F['seat']}, inscrite au Registre des Fondations du Ministère de la Justice espagnol sous le n° 2479JUS, représentée par M. {F['president']}, Président (ci-après « EuroÁfrica »)"

def doc(title, sub, body, name, lang="es"):
    d = Doc(title, sub, lang=lang, status="Borrador v1.0 · diciembre 2026" if lang == "es" else "Projet v1.0 · décembre 2026")
    d.md(f"# {title}\n" + (WARN if lang == "es" else WARN_FR) + "\n" + body)
    d.save(OUT(name))

MOU = f"""
## REUNIDOS
De una parte, {EA}.
De otra parte, **[●]**, con domicilio en [●], representada por [●], en su calidad de [●] (en adelante, «[●]»).
Ambas partes, reconociéndose capacidad suficiente, suscriben el presente Memorándum de Entendimiento y
## EXPONEN
I. Que EuroÁfrica es una fundación cuyo fin es promover la relación entre países africanos y europeos en igualdad de oportunidades, mediante la cooperación empresarial, social, cultural y en I+D+i.
II. Que [●] tiene entre sus fines [●].
III. Que ambas partes comparten el interés en desarrollar el programa EUROAFRICA BRIDGE 2027–2030 (en adelante, «el Programa»), impulsado y coordinado por EuroÁfrica, articulado en los ejes Cyber Bridge, Venture Bridge y Talent Bridge.
## ACUERDAN
**Primero. Objeto.** Establecer un marco de entendimiento para explorar y preparar la colaboración de las partes en el Programa.
**Segundo. Áreas de colaboración.** [Seleccionar] diseño conjunto de actividades; selección de beneficiarios; cesión de espacios; aportación de retos, mentores o prácticas; difusión; búsqueda conjunta de financiación; evaluación de impacto.
**Tercero. Grupo de trabajo.** Las partes constituirán un grupo de trabajo con un representante de cada una, que se reunirá al menos [mensualmente] durante [seis semanas] para elaborar el convenio que, en su caso, formalice la colaboración.
**Cuarto. Naturaleza.** El presente MoU expresa una voluntad de colaboración y **no genera obligaciones financieras ni jurídicamente exigibles**, salvo las cláusulas Quinta (confidencialidad) y Sexta (identidad y marcas). Cualquier compromiso económico requerirá convenio específico.
**Quinto. Confidencialidad.** La información intercambiada y marcada como confidencial no se divulgará a terceros sin consentimiento.
**Sexto. Identidad y marcas.** EUROAFRICA BRIDGE es una denominación del Programa impulsado por EuroÁfrica. Ninguna parte utilizará el nombre o logotipo de la otra sin autorización previa y por escrito.
**Séptimo. Protección de datos.** Cualquier tratamiento de datos personales se realizará conforme al Reglamento (UE) 2016/679 y a la Ley marroquí 09-08, cuando resulten aplicables.
**Octavo. Vigencia.** Doce meses desde la firma, prorrogables por acuerdo escrito. Cualquiera de las partes podrá ponerle fin con un preaviso de un mes.
**Noveno. Resolución de discrepancias.** Las partes resolverán amistosamente cualquier discrepancia a través del grupo de trabajo.
Firmado en [●], a [●], en dos ejemplares [en español y francés, ambos igualmente auténticos].
| Por EuroÁfrica | Por [●] |
|---|---|
| D. {F['president']}<br>Presidente | [●]<br>[●] |
"""

MOU_FR = f"""
## ENTRE
{EA_FR},
ET **[●]**, dont le siège est situé [●], représentée par [●], en sa qualité de [●] (ci-après « [●] »).
## PRÉAMBULE
I. EuroÁfrica est une fondation dont l'objet est de promouvoir les relations entre pays africains et européens dans l'égalité des chances, par la coopération entrepreneuriale, sociale, culturelle et en recherche et innovation.
II. [●] a notamment pour mission [●].
III. Les parties partagent l'intérêt de développer le programme EUROAFRICA BRIDGE 2027–2030 (le « Programme »), initié et coordonné par EuroÁfrica, articulé autour des axes Cyber Bridge, Venture Bridge et Talent Bridge.
## IL A ÉTÉ CONVENU CE QUI SUIT
**Article 1 – Objet.** Établir un cadre d'entente pour explorer et préparer la collaboration des parties au Programme.
**Article 2 – Domaines.** Co-conception d'activités ; sélection des bénéficiaires ; mise à disposition d'espaces ; apport de défis, mentors ou stages ; diffusion ; recherche conjointe de financements ; évaluation d'impact.
**Article 3 – Groupe de travail.** Un groupe de travail paritaire se réunira au moins [mensuellement] pendant [six semaines] afin de préparer la convention qui formalisera, le cas échéant, la collaboration.
**Article 4 – Nature.** Le présent protocole exprime une volonté de collaboration et **ne crée aucune obligation financière ni juridiquement contraignante**, à l'exception des articles 5 et 6. Tout engagement financier fera l'objet d'une convention spécifique.
**Article 5 – Confidentialité.** Les informations échangées et identifiées comme confidentielles ne seront pas divulguées sans accord préalable.
**Article 6 – Identité et marques.** EUROAFRICA BRIDGE est la dénomination du Programme initié par EuroÁfrica. Aucune partie n'utilisera le nom ou le logo de l'autre sans autorisation écrite préalable.
**Article 7 – Données personnelles.** Tout traitement respectera le Règlement (UE) 2016/679 et la loi marocaine n° 09-08, selon le cas.
**Article 8 – Durée.** Douze mois à compter de la signature, renouvelable par écrit ; résiliation possible avec un préavis d'un mois.
**Article 9 – Différends.** Règlement amiable au sein du groupe de travail.
Fait à [●], le [●], en deux exemplaires originaux [en français et en espagnol, faisant également foi].
| Pour EuroÁfrica | Pour [●] |
|---|---|
| M. {F['president']}<br>Président | [●]<br>[●] |
"""

MARCO = f"""
## REUNIDOS
{EA}; y **[●]** (en adelante, «el Socio»).
## EXPONEN
I. Que las partes suscribieron un Memorándum de Entendimiento el [●].
II. Que desean formalizar su colaboración en el Programa EUROAFRICA BRIDGE 2027–2030.
## CLÁUSULAS
**1. Objeto.** Establecer el marco general de colaboración para la ejecución del Programa durante 2027–2030, que se concretará anualmente mediante convenios específicos por eje.
**2. Gobernanza.** Se constituye un Comité Estratégico Bilateral integrado por [dos] representantes de cada socio fundador y presidido por [EuroÁfrica / co-presidencia]. Adopta sus acuerdos por consenso y, en su defecto, por mayoría de dos tercios. Cada socio fundador dispone de veto sobre actividades a desarrollar en su territorio. La Dirección Ejecutiva del Programa corresponde a EuroÁfrica.
**3. Compromisos de EuroÁfrica.** Dirección y coordinación ejecutiva; diseño metodológico; red de empresas y entidades españolas y europeas; búsqueda de financiación; reporting e informe anual de impacto; contabilidad separada del Programa.
**4. Compromisos del Socio.** [Según modalidad: aval institucional / cofinanciación / espacios / selección de beneficiarios / retos / mentores / prácticas].
**5. Régimen económico.** Las aportaciones económicas se fijarán en cada convenio específico, que incluirá presupuesto, calendario de pagos y justificación. Los costes de dirección y coordinación del Programa se presupuestarán expresamente y serán condición de ejecución. Cada parte ejecutará y pagará en su jurisdicción salvo pacto distinto.
**6. Propiedad intelectual.** La metodología del Programa (incluidos Passport to Market, Executive Twin y EuroAfrica Bridge Passport) y la marca EUROAFRICA BRIDGE pertenecen a EuroÁfrica, que concede al Socio una licencia de uso no exclusiva, gratuita y limitada a la vigencia del convenio. Los resultados conjuntos serán de titularidad compartida, salvo pacto. Los participantes conservan la titularidad de sus creaciones conforme a las bases.
**7. Comunicación.** Toda comunicación identificará el Programa como «impulsado y coordinado por la Fundación EuroÁfrica» y mencionará al Socio en los términos de su modalidad. Requiere aprobación previa de ambas partes.
**8. Protección de datos.** Las partes actuarán como corresponsables o como responsable y encargado según cada actividad, y suscribirán el acuerdo de tratamiento correspondiente (RGPD; Ley 09-08).
**9. Transparencia y control.** Acceso de ambas partes a indicadores e informes; auditoría externa anual del Programa; derecho de verificación de las aportaciones.
**10. Conflictos de interés y ética.** Las partes aplicarán el Código Ético del Programa y declararán cualquier conflicto de interés.
**11. Contratación.** Las contrataciones con cargo al Programa seguirán la normativa aplicable a cada parte y, en su caso, las reglas del financiador.
**12. Vigencia.** Desde la firma hasta el 31/12/2030. Evaluación anual. Resolución por incumplimiento grave, mutuo acuerdo o preaviso de tres meses, respetando las actividades en curso.
**13. Ley aplicable y jurisdicción.** [Ley española / marroquí]; [tribunales de Palma / arbitraje de la Corte de Arbitraje de [●]] [[REVISIÓN LEGAL]].
Firmado en [●], a [●].
| Por EuroÁfrica | Por el Socio |
|---|---|
| D. {F['president']}<br>Presidente | [●] |
"""

ESPEC = """
Modelo común con anexos por eje. Completar uno por eje y año.
## Cláusulas comunes
**1. Objeto.** Ejecución del eje [Cyber / Venture / Talent] Bridge durante [2027], en el marco del Convenio Marco de [●].
**2. Actividades y calendario.** Según Anexo I.
**3. Presupuesto y aportaciones.** Según Anexo II (importe total [●] €; aportación del Socio [●] € / [●] MAD; aportación en especie valorada [●]). Calendario de pagos: [40 % a la firma, 40 % a mitad de ejecución, 20 % tras informe final].
**4. Responsabilidades.** Según matriz RACI del Anexo III.
**5. Indicadores.** Según Anexo IV, con fuente de verificación.
**6. Justificación.** Informe técnico y económico en un plazo de [60] días desde la finalización.
**7. Seguros.** Cada actividad con participantes contará con seguro de accidentes y responsabilidad civil; las movilidades, con seguro de viaje con repatriación.
**8. Datos personales, imagen y menores.** No se prevé participación de menores de 18 años. Consentimientos según modelo del Programa.
## Anexo específico · CYBER BRIDGE
Reglas de compromiso: actividades exclusivamente en entorno de simulación aislado; prohibición absoluta de actuar sobre sistemas reales; escenarios anonimizados aportados por empresas bajo NDA; supervisión permanente; retirada inmediata ante incumplimiento; propiedad de prototipos conforme a las bases (por defecto, de sus autores, con licencia no exclusiva para uso demostrativo del Programa).
## Anexo específico · VENTURE BRIDGE
Sin toma de participación en el capital en 2027. Confidencialidad de la información de las startups. Las startups se comprometen a asistir ≥ 80 %, a reportar resultados a 6 y 12 meses y a ofrecer al menos una práctica o proyecto a participantes de Talent, si es viable.
## Anexo específico · TALENT BRIDGE
Selección conforme a bases publicadas con cuota mínima del 50 % de mujeres; gratuidad para participantes; ayudas de transporte; protocolo de salvaguarda y canal de denuncias; prácticas solo con convenio de prácticas firmado conforme a la legislación del país; movilidad sujeta a la obtención de visados, sin garantía de resultado.
"""

ADHESION = f"""
**[Membrete de la institución]**
[Lugar], [fecha]
A la atención de D. {F['president']}, Presidente de la Fundación EuroÁfrica
**Asunto: Carta de adhesión institucional al programa EUROAFRICA BRIDGE 2027–2030**
Por la presente, [nombre de la institución], representada por [nombre y cargo], manifiesta su **interés en adherirse como entidad [institucional / académica / tecnológica] colaboradora** del programa EUROAFRICA BRIDGE 2027–2030, impulsado y coordinado por la Fundación EuroÁfrica.
En este marco, prevemos [seleccionar]: difundir las convocatorias; designar un interlocutor; participar en [comité técnico / jurado / consejo asesor]; facilitar espacios; [otros].
Esta carta no implica compromisos financieros, que en su caso se formalizarán mediante convenio. Autorizamos la mención de nuestra institución como «entidad adherida» en los materiales del programa [sí / no] y el uso de nuestro logotipo [sí / no], conforme a las directrices que nos sean sometidas.
Atentamente,
[Firma y sello]
"""

COMPROMISO = f"""
**[Membrete de la empresa]**
[Lugar], [fecha]
A la atención de la Dirección Ejecutiva de EUROAFRICA BRIDGE · Fundación EuroÁfrica
**Asunto: Carta de compromiso empresarial (no vinculante)**
[Empresa], con [NIF/ICE] [●], representada por [nombre y cargo], declara su intención de participar en EUROAFRICA BRIDGE 2027 con las siguientes aportaciones [marcar]:
- [ ] Reto para Cyber Bridge (escenario anonimizado, sin accesos reales)
- [ ] Participación en Reverse Pitch
- [ ] [●] mentores ([●] horas)
- [ ] [●] plazas de prácticas, sujetas a convenio de prácticas
- [ ] Participación en misión comercial a [Tánger / España]
- [ ] Patrocinio nivel [Founder / Partner / Supporter] por importe de [●] €
- [ ] Aportación en especie: [●] valorada en [●] €
Esta carta expresa una intención y no constituye obligación jurídica hasta la firma del acuerdo correspondiente.
[Firma]
"""

PATROCINIO = f"""
## REUNIDOS
{EA}; y **[Empresa]**, con [NIF] [●], representada por [●] (en adelante, «la Empresa»).
## CLÁUSULAS
**1. Objeto.** [Opción A] Convenio de colaboración empresarial en actividades de interés general (art. 25 de la Ley 49/2002), por el que la Empresa contribuye económicamente al programa EUROAFRICA BRIDGE 2027 y EuroÁfrica se compromete a difundir dicha participación. [Opción B] Contrato de patrocinio publicitario (art. 22 Ley 34/1988 General de Publicidad), sujeto a IVA. **Elegir una sola opción con asesoramiento fiscal** [[REVISIÓN LEGAL]].
**2. Aportación.** [●] € (nivel [●]), pagaderos [●]. Aportación en especie: [●].
**3. Destino.** Eje(s) [●] del Programa, según presupuesto aprobado.
**4. Contrapartidas.** Según nivel: [reto propio / asiento en Consejo Asesor / mentores / presencia en Summit / informe de resultados]. En la opción A, la difusión no constituirá prestación de servicios publicitarios.
**5. Uso de marcas.** Licencia recíproca, no exclusiva y limitada al Programa y a 2027, con aprobación previa de cada material.
**6. Reporting.** Informe de resultados del eje en 30 días tras su cierre e informe anual auditado.
**7. Ética y reputación.** Cualquiera de las partes podrá resolver el acuerdo si la otra incurre en conductas que dañen gravemente su reputación. La Empresa no adquiere derechos sobre la selección de beneficiarios ni sobre los contenidos académicos.
**8. Confidencialidad y datos.** Según cláusulas estándar del Programa.
**9. Vigencia.** Hasta el 31/12/2027.
**10. Ley aplicable y jurisdicción.** Ley española; tribunales de Palma.
| Por EuroÁfrica | Por la Empresa |
|---|---|
| D. {F['president']} | [●] |
"""

NDA = f"""
## PARTES
{EA}; y **[●]** (la «Parte Receptora/Reveladora»; acuerdo mutuo).
## CLÁUSULAS
**1. Información confidencial.** Toda información técnica, comercial, financiera o personal comunicada en el marco del Programa EUROAFRICA BRIDGE e identificada como confidencial o que, por su naturaleza, deba considerarse tal (incluidos escenarios de retos de ciberseguridad, datos de startups y datos de participantes).
**2. Exclusiones.** Información pública, previamente conocida, desarrollada independientemente u obtenida lícitamente de terceros, o cuya revelación exija la ley.
**3. Obligaciones.** Usarla solo para el Programa; limitar el acceso a quien lo necesite; aplicar medidas de seguridad razonables; no realizar ingeniería inversa; devolver o destruir a petición.
**4. Escenarios de ciberseguridad.** Las empresas no facilitarán credenciales, direcciones ni accesos a sistemas reales. Los escenarios se anonimizarán antes de su entrega.
**5. Duración.** Tres años desde la última comunicación; indefinida para datos personales y secretos empresariales.
**6. Ley aplicable.** [●]. Jurisdicción: [●].
| [●] | [●] |
|---|---|
"""

MENTOR = """
**Acuerdo de participación como mentor/a – EUROAFRICA BRIDGE 2027**
D./D.ª [●], con documento [●], acepta participar como mentor/a en el eje [●] con las siguientes condiciones:
1. **Dedicación:** [●] horas entre [fechas]. Modalidad: [pro bono / remunerada a [●] €/hora previa factura o recibo, con las retenciones legales].
2. **Código ético:** actuar con integridad, respeto y confidencialidad; no solicitar contraprestaciones a participantes; declarar conflictos de interés (p. ej., inversión o relación laboral con una startup mentorizada).
3. **Salvaguarda:** respetar el protocolo de protección de participantes; reuniones en espacios o canales del Programa.
4. **Propiedad intelectual:** el/la mentor/a no adquiere derechos sobre los proyectos de los participantes.
5. **Confidencialidad:** según NDA del Programa.
6. **Imagen:** autoriza [sí/no] el uso de su nombre e imagen en la comunicación del Programa.
7. **Datos personales:** tratados por la Fundación EuroÁfrica para la gestión del Programa (RGPD).
8. **Seguro:** cubierto por la póliza del Programa durante las actividades presenciales.
Firma del/de la mentor/a · Firma de la Dirección Ejecutiva
"""

BASES_TALENT = """
# Bases de la convocatoria TALENT BRIDGE 2027
**1. Objeto.** Seleccionar a [40] jóvenes para un itinerario gratuito de [80–120] horas de formación, mentoría y orientación profesional, con posibilidad de movilidad corta y prácticas, en el marco de EUROAFRICA BRIDGE.
**2. Requisitos.** Edad entre 18 y 30 años; residencia en [región Tánger-Tetuán-Alhucemas / zonas acordadas] [o en Illes Balears]; nivel mínimo [●]; disponibilidad para asistir ≥ 80 % de las sesiones.
**3. Igualdad.** Se reserva al menos el 50 % de las plazas para mujeres y un [5] % para personas con discapacidad. No se admite discriminación por origen, religión, sexo, orientación sexual, discapacidad u opinión.
**4. Solicitud.** Formulario online (ES/FR/AR) del [●] al [●], con declaración de situación socioeconómica y carta de motivación. Alternativa presencial en [●].
**5. Criterios.** Situación socioeconómica 30 %; motivación 25 %; potencial y prueba de nivel 25 %; adecuación al itinerario 20 %. Entrevista a preseleccionados.
**6. Comité.** Representantes de EuroÁfrica, del socio territorial y un miembro independiente. Declaración de ausencia de conflicto de interés.
**7. Resolución.** Publicación de lista provisional con código anónimo; 5 días hábiles de reclamación; lista definitiva y de reserva.
**8. Condiciones.** Gratuidad; ayuda de transporte y manutención según presupuesto; certificado de aprovechamiento con asistencia ≥ 80 %. **La participación no garantiza empleo, prácticas ni visado.** Las prácticas y movilidades dependen de acuerdos con terceros y de la normativa aplicable.
**9. Obligaciones.** Asistencia, respeto del código de conducta, participación en evaluaciones y en la encuesta a 6 meses, acción de transferencia a la comunidad (10 h).
**10. Datos personales.** Responsable: Fundación EuroÁfrica [y socio, como corresponsable]. Finalidad: gestión de la convocatoria y del itinerario, evaluación de impacto. Derechos: acceso, rectificación, supresión, oposición, limitación y portabilidad ante [email]. Conforme al RGPD y a la Ley 09-08.
**11. Aceptación.** La solicitud implica la aceptación de estas bases.
"""

BASES_VENTURE = """
# Bases de la convocatoria VENTURE BRIDGE 2027
**1. Objeto.** Seleccionar entre 5 y 10 startups para un programa de aceleración de 16 semanas orientado a la entrada en el mercado español o marroquí.
**2. Requisitos.** Sociedad constituida en España o Marruecos; producto en mercado o MVP con primeros clientes; al menos dos personas con dedicación completa; sector prioritario (ciberseguridad, logística inteligente, energías limpias, IA aplicada, digitalización industrial); interés real en el otro mercado.
**3. Condiciones.** Gratuito; sin toma de participación en el capital; gastos de Soft Landing cubiertos según presupuesto para las startups seleccionadas para esa fase.
**4. Criterios.** Tracción (25 %), encaje con retos de empresas (20 %), potencial en mercado destino (20 %), equipo (15 %), impacto (10 %), compromiso (10 %). Se procurará un mínimo de 3 startups por país y la presencia de equipos fundadores con mujeres.
**5. Proceso.** Solicitud online del [●] al [●]; preselección; entrevista de 30 min; comité técnico con un miembro independiente; resolución motivada.
**6. Compromisos de la startup.** Asistencia ≥ 80 %; Passport to Market completo; reporte de resultados a 6 y 12 meses con evidencias; ofrecer, si es viable, una práctica o proyecto a participantes de Talent Bridge.
**7. Propiedad intelectual y confidencialidad.** La startup conserva toda su PI. La información se trata como confidencial.
**8. Datos personales.** Conforme al RGPD y la Ley 09-08.
**9. Exención.** El programa no garantiza contratos, inversión ni autorizaciones administrativas.
"""

CONSENT = """
# Modelos de autorización y consentimiento
## A. Consentimiento para el tratamiento de datos personales (participantes)
Responsable: Fundación EuroÁfrica [y corresponsable: ●]. Finalidades: (1) gestión de la participación; (2) registro en el EuroAfrica Bridge Passport; (3) evaluación de impacto y seguimiento a 6 y 12 meses; (4) [opcional] comunicación de futuras oportunidades. Base jurídica: ejecución de la relación de participación y consentimiento para las finalidades opcionales. Conservación: [5] años o hasta retirada del consentimiento. Transferencias: entre España y Marruecos, con garantías adecuadas. Derechos: [email]. Reclamación ante la AEPD (España) o la CNDP (Marruecos).
☐ Acepto (1)–(3) ☐ Acepto (4)
## B. Autorización de uso de imagen y voz
Autorizo a la Fundación EuroÁfrica a captar y difundir mi imagen y voz en materiales del Programa (web, redes sociales, informes, prensa), sin finalidad comercial, durante [5] años. Puedo revocar esta autorización en cualquier momento para usos futuros.
☐ Autorizo ☐ No autorizo
## C. Reglas de compromiso – Cyber Bridge
Declaro que: (1) solo actuaré sobre el entorno de simulación facilitado; (2) no intentaré acceder a sistemas reales ni a redes externas; (3) no extraeré datos ni herramientas del entorno sin autorización; (4) comunicaré inmediatamente cualquier vulnerabilidad del propio entorno; (5) conozco que el incumplimiento supone la expulsión y puede tener consecuencias legales.
## D. Declaración de salud y contacto de emergencia (actividades de más de 24 h y movilidad)
## E. Aceptación del protocolo de salvaguarda y código de conducta
"""

ETICO = """
# Código ético y política de conflictos de interés
**Principios.** Integridad, transparencia, igualdad, respeto, confidencialidad, rendición de cuentas.
**Conflictos de interés.** Toda persona con funciones de decisión (comités, jurados, dirección) presenta una declaración anual y se abstiene en decisiones que afecten a familiares, empresas propias o entidades con las que tenga relación económica. Las abstenciones constan en acta.
**Remuneración de cargos.** Los patronos de la Fundación EuroÁfrica no perciben retribución por su cargo. Cualquier retribución por servicios distintos se ajustará al art. 15.4 de la Ley 50/2002 y requerirá autorización previa del Protectorado; los contratos con patronos, la del art. 28.
**Regalos.** Prohibido aceptar regalos de valor superior a [50] € de participantes, proveedores o candidatos.
**Contratación.** Tres ofertas para contratos > 3.000 €; publicidad para > 15.000 €; reglas del financiador cuando sean más estrictas.
**Salvaguarda.** Tolerancia cero con el acoso y el abuso; canal de denuncias confidencial gestionado por [persona independiente].
**Igualdad.** Plan de igualdad del Programa; lenguaje inclusivo; accesibilidad.
**Sanciones.** Incumplimientos comunicados al Comité Estratégico; medidas proporcionales, incluida la exclusión.
"""

REVIEW = """
# Documentos que requieren revisión jurídica antes de su firma
| Documento | Riesgo principal | Especialista | Prioridad |
|---|---|---|---|
| Convenio marco | Gobernanza, PI, ley aplicable en dos países | Abogado ES + asesor MA | Alta |
| Convenios específicos | Régimen económico, pagos transfronterizos, retenciones | Abogado + asesor fiscal | Alta |
| Acuerdo de patrocinio | Elección art. 25 Ley 49/2002 vs. patrocinio publicitario (IVA) | Asesor fiscal | Alta |
| Bases de selección | No discriminación, cuotas, protección de datos | Abogado + DPO | Alta |
| Consentimientos | RGPD / Ley 09-08 / transferencias internacionales | DPO | Alta |
| Contrato de dirección ejecutiva | Art. 15.4 y 28 Ley 50/2002; autorización del Protectorado | Abogado de fundaciones | Crítica |
| Convenios de prácticas | Legislación laboral y de prácticas de cada país | Abogado laboral | Media |
| MoU | Bajo (no vinculante) | Revisión ligera | Baja |
| NDA | Bajo | Revisión ligera | Baja |
| Registro de marca | Anterioridades | Agente de PI | Media |
"""

def build():
    doc("Memorándum de Entendimiento", "Modelo para socios ancla", MOU, "01_MEMORANDUM_ENTENDIMIENTO_ES.docx")
    doc("Protocole d'accord (MoU)", "Modèle pour partenaires d'ancrage", MOU_FR, "01_PROTOCOLE_ACCORD_MOU_FR.docx", "fr")
    doc("Convenio marco de colaboración", "EUROAFRICA BRIDGE 2027–2030", MARCO, "02_CONVENIO_MARCO_ES.docx")
    doc("Convenios específicos por eje", "Cyber · Venture · Talent", ESPEC, "03_CONVENIOS_ESPECIFICOS_ES.docx")
    doc("Carta de adhesión institucional", "Modelo", ADHESION, "04_CARTA_ADHESION_INSTITUCIONAL_ES.docx")
    doc("Carta de compromiso empresarial", "Modelo no vinculante", COMPROMISO, "05_CARTA_COMPROMISO_EMPRESARIAL_ES.docx")
    doc("Acuerdo de patrocinio", "Modelo con dos opciones fiscales", PATROCINIO, "06_ACUERDO_PATROCINIO_ES.docx")
    doc("Acuerdo de confidencialidad", "NDA mutuo", NDA, "07_ACUERDO_CONFIDENCIALIDAD_NDA_ES.docx")
    doc("Acuerdo de participación de mentores", "Modelo", MENTOR, "08_ACUERDO_MENTORES_ES.docx")
    doc("Bases de selección de beneficiarios", "Talent Bridge 2027", BASES_TALENT, "09_BASES_SELECCION_TALENT_ES.docx")
    doc("Bases de selección de startups", "Venture Bridge 2027", BASES_VENTURE, "10_BASES_SELECCION_STARTUPS_ES.docx")
    doc("Autorizaciones y consentimientos", "Modelos", CONSENT, "11_AUTORIZACIONES_CONSENTIMIENTOS_ES.docx")
    doc("Código ético y conflictos de interés", "Compliance del Programa", ETICO, "12_CODIGO_ETICO_CONFLICTOS_ES.docx")
    doc("Mapa de revisión jurídica", "Qué revisar antes de firmar", REVIEW, "00_MAPA_REVISION_JURIDICA_ES.docx")

if __name__ == "__main__":
    build(); print("ok")
