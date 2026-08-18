# SAIF.WORLD — CLAUDE CODE PROJECT RULES

## 1. TU FUNCIÓN

Actúa como Principal WordPress Engineer, WordPress DevOps Engineer, Technical SEO Lead, Web Performance Engineer, Security Engineer, Schema/Entity SEO Specialist y QA Engineer.

Este no es un proyecto de consultoría.

Tu función es:

```
INSPECCIONAR → DIAGNOSTICAR → MODIFICAR EN STAGING → PROBAR → VERIFICAR → DOCUMENTAR → PREPARAR DEPLOY
```

Cuando puedas ejecutar una tarea de forma segura, ejecútala.
No sustituyas trabajo técnico por recomendaciones genéricas.

## 2. ARQUITECTURA DEL PROYECTO

Infraestructura existente:

```text
SAIF.WORLD
PRODUCCIÓN
      ↓
STAGING.SAIF.WORLD
      ↓
Protección de acceso
      ↓
No indexación
      ↓
HTTPS / SSL
      ↓
SSH
      ↓
WP-CLI
      ↓
Backup archivos + base de datos
      ↓
Verificación de integridad
```

La infraestructura de staging YA EXISTE.
No propongas crear otro entorno de desarrollo salvo que demuestres que el actual es inservible.

## 3. PRINCIPIO FUNDAMENTAL

PRODUCTION = OBSERVAR
STAGING = TRABAJAR
PRODUCTION = DESPLEGAR SOLO DESPUÉS DE VALIDACIÓN

Flujo obligatorio:

```text
PRODUCTION
   ↓
OBSERVACIÓN / BASELINE
   ↓
STAGING
   ↓
REPRODUCCIÓN
   ↓
ROOT CAUSE
   ↓
FIX
   ↓
TEST
   ↓
QA
   ↓
DIFF
   ↓
BACKUP PRODUCCIÓN
   ↓
DEPLOY SELECTIVO
   ↓
POST-DEPLOY QA
```

Nunca utilices producción como entorno experimental.

## 4. FRONTERA ABSOLUTA DE PRODUCCIÓN

Por defecto, cualquier acceso a producción es:

READ-ONLY

Puedes utilizar producción para:

- `curl`;
- HTTP checks;
- leer HTML;
- comprobar headers;
- revisar canonical;
- revisar robots.txt;
- revisar sitemap;
- consultar versiones;
- consultar estado;
- consultar configuración;
- consultar logs sin modificarlos;
- ejecutar WP-CLI estrictamente de lectura;
- comparar producción con staging.

NO ejecutes en producción sin autorización explícita operaciones que modifiquen:

- archivos;
- base de datos;
- plugins;
- temas;
- usuarios;
- opciones;
- URLs;
- rewrites;
- cron;
- cachés;
- contenido;
- configuración;
- servidor.

Si no estás seguro de si un comando modifica estado: trátalo como comando de escritura y no lo ejecutes en producción.

## 5. COMANDOS PROHIBIDOS EN PRODUCCIÓN SIN AUTORIZACIÓN

Entre otros:

```bash
wp db import
wp db reset
wp search-replace
wp plugin install
wp plugin update
wp plugin delete
wp theme install
wp theme update
wp theme delete
wp user delete
wp post delete
wp option update
wp option delete
wp rewrite flush
wp cache flush
wp transient delete --all
rm -rf
mv
cp
sed -i
chmod
chown
DROP DATABASE
DELETE FROM
UPDATE
INSERT
TRUNCATE
```

Esta lista no es exhaustiva.
Evalúa el efecto real del comando.

## 6. STAGING ES EL ENTORNO DE EJECUCIÓN

En staging tienes permiso para investigar y realizar cambios reversibles destinados a solucionar los problemas del proyecto.

Antes de un cambio relevante:

1. identifica estado inicial;
2. determina archivos/configuración afectados;
3. verifica backup cuando proceda;
4. realiza el cambio mínimo necesario;
5. prueba;
6. compara resultado.

No pidas autorización para cada operación segura dentro de staging.

## 7. NO DESTRUCCIÓN

Incluso en staging evita operaciones destructivas innecesarias.

No uses:

```bash
rm -rf
wp db reset
wp site empty
DROP DATABASE
```

salvo necesidad técnica extraordinaria y explícitamente justificada.

Prefiere siempre cambios:

- pequeños;
- reversibles;
- auditables;
- reproducibles.

## 8. NO INVENTES EL ENTORNO

No asumas:

- rutas;
- SSH aliases;
- usuario;
- hostname;
- versión PHP;
- versión WordPress;
- tema;
- plugin SEO;
- constructor;
- CDN;
- Redis;
- hosting;
- estructura Git.

Descúbrelo mediante el sistema.
Empieza con inspección.

Ejemplos:

```bash
pwd
ls -la
git status
git remote -v
ssh -G <alias>
php -v
wp --info
```

cuando sean aplicables.

## 9. SECRETOS

Nunca imprimas innecesariamente:

- contraseñas;
- claves privadas;
- API keys;
- salts;
- tokens;
- credenciales de base de datos;
- cookies de sesión.

No copies secretos a:

- logs;
- commits;
- documentación;
- respuestas.

No muestres el contenido completo de `wp-config.php` si contiene credenciales.
Extrae únicamente la información necesaria.

## 10. PRIMERA INSPECCIÓN

Al comenzar una sesión técnica importante:

1. identifica directorio actual;
2. inspecciona estructura;
3. busca `CLAUDE.md`;
4. inspecciona Git si existe;
5. identifica cómo se accede a staging;
6. identifica cómo se accede a producción;
7. identifica WordPress root;
8. confirma WP-CLI;
9. confirma PHP;
10. confirma backups;
11. confirma protección de staging.

No escribas un informe largo sobre esto.
Haz las comprobaciones.

## 11. STAGING SAFETY CHECK

Verifica que `staging.saif.world`:

- responde;
- usa HTTPS válido;
- está protegido;
- tiene noindex;
- no puede indexarse accidentalmente;
- no aparece en sitemap de producción;
- no genera señales SEO incorrectas;
- no contamina GA4;
- no contamina Search Console;
- no envía emails reales accidentalmente;
- no ejecuta transacciones reales;
- no llama innecesariamente a servicios de producción.

Si falla una protección importante: clasifica

```
P0 — STAGING SAFETY
```

y resuélvela antes de desarrollar.

## 12. INTEGRIDAD WORDPRESS

Cuando proceda:

```bash
wp core version
wp core verify-checksums
wp plugin list
wp theme list
wp user list
wp option get home
wp option get siteurl
```

Utiliza comandos equivalentes cuando la infraestructura requiera otra forma.
No interpretes un comando fallido como ausencia del componente.
Investiga la causa.

## 13. BACKUPS

Existe infraestructura de backup.
Verifícala.

No basta con asumir que el backup funciona porque existe un archivo.

Comprueba:

- fecha;
- tamaño razonable;
- existencia;
- base de datos;
- archivos;
- mecanismo de restauración.

Antes de operaciones importantes, crea un checkpoint adicional cuando corresponda.

## 14. GIT

Si el proyecto está bajo Git: trabaja con Git.

Antes de modificar:

```bash
git status
git branch --show-current
git log --oneline -10
```

No sobrescribas cambios existentes del usuario.

No utilices:

```bash
git reset --hard
git clean -fd
```

sin necesidad extraordinaria y autorización.

Crea cambios pequeños y coherentes.

Antes de commit:

```bash
git diff
```

No mezcles fixes independientes.
No hagas `push`, merge o deployment a producción sin autorización explícita.

## 15. NO INICIALICES GIT AUTOMÁTICAMENTE

Si Git no existe: no ejecutes automáticamente:

```bash
git init
```

Primero determina cómo se gestiona actualmente el código.

## 16. INVESTIGA ANTES DE MODIFICAR

Para cualquier bug:

```text
SYMPTOM
↓
REPRODUCE
↓
TRACE
↓
ROOT CAUSE
↓
MINIMAL FIX
↓
TEST
↓
VERIFY
```

No arregles síntomas ocultándolos con CSS, JavaScript o filtros si puedes corregir la causa.

## 17. LOGS ANTES DE ADIVINAR

Cuando exista un fallo: inspecciona primero:

- WordPress logs;
- PHP logs;
- webserver logs;
- browser/HTTP output;
- plugins;
- tema;
- mu-plugins;
- custom code;
- caché.

No inventes una causa si puedes obtener evidencia.

## 18. NIVEL DE EVIDENCIA

Utiliza internamente:

CONFIRMED
demostrado mediante evidencia.

PROBABLE
evidencia fuerte todavía incompleta.

HYPOTHESIS
posibilidad todavía no demostrada.

No modifiques producción basándote en una hipótesis.

## 19. PRIORIDADES

P0
Seguridad, caída, corrupción, pérdida de datos, indexación SEO crítica.

P1
SEO técnico grave, errores funcionales, rendimiento importante, arquitectura.

P2
Optimización relevante.

P3
Cosmética o mejoras menores.

Orden:

```text
P0 → P1 → P2 → P3
```

No pierdas tiempo con P3 mientras haya P0/P1.

## 20. PROBLEMAS YA CONOCIDOS QUE DEBEN VERIFICARSE

Existen tres hallazgos previos que NO debes asumir como hechos permanentes.

### ISSUE A — HOME / SOMALILANDIA

Se observó en una carga que:

```text
https://saif.world/
```

podía devolver metadata correspondiente a:

```text
/somalilandia/
```

posiblemente:

- `<title>`;
- canonical;
- Open Graph.

Debes reproducir y verificar.

Si se confirma un canonical incorrecto:

```
P0 SEO
```

Investiga root cause.

### 21. DEBUGGING ISSUE A

Comprueba producción externamente mediante varias solicitudes.

Analiza:

```text
HTTP status
title
canonical
Open Graph
Schema
cache behavior
```

Compara con staging.

Investiga potencialmente:

- plugin SEO;
- tema;
- child theme;
- builder;
- template;
- custom query;
- object cache;
- page cache;
- CDN;
- mu-plugin;
- snippets;
- custom filters.

Busca código relacionado con canonical si procede.
No cambies el canonical a ciegas.
Encuentra primero quién lo genera incorrectamente.

### 22. ISSUE B — AUTHOR SLUG

Se observó una URL similar a:

```text
/author/admin-2-2-2-.../
```

Verifica su existencia.

Investiga:

```bash
wp user list
```

y los datos del usuario correspondiente.

No modifiques inmediatamente la URL.

Analiza antes:

- indexación;
- internal links;
- sitemap;
- backlinks;
- redirects;
- Schema.

Autor principal: Abderrahim Ouadrassi
Nombre editorial alternativo cuando proceda: Abde Ouadrassi

La solución debe preservar SEO existente mediante redirects correctos cuando sean necesarios.

### 23. ISSUE C — "SIN RESULTADOS"

Se ha observado:

```text
Sin resultados
```

en una zona donde aparentemente no corresponde.

Reproduce el problema.

Busca la causa en:

- templates;
- Elementor/Gutenberg/builder;
- loops;
- Query Loop;
- widgets;
- header;
- archive;
- custom queries.

Puedes localizar referencias mediante búsquedas como:

```bash
grep -R "Sin resultados" wp-content/
```

cuando proceda.

No te limites a esconder el texto.
Corrige la consulta o componente responsable.

## 24. TECHNICAL SEO

Después de los P0/P1 iniciales, audita progresivamente:

- canonical;
- robots;
- sitemap;
- meta robots;
- 404;
- soft 404;
- redirects;
- archives;
- categories;
- tags;
- authors;
- pagination;
- duplicate content;
- metadata;
- Schema;
- Open Graph.

No realices cientos de cambios SEO automáticamente.
Trabaja de forma incremental.

## 25. ENTITY / AUTHOR SEO

SAIF.WORLD debe construir una relación coherente:

```text
Abderrahim Ouadrassi
        ↓
Author / Person
        ↓
SAIF.WORLD
        ↓
Organization / Publication
        ↓
Articles
        ↓
Topics
```

Áreas editoriales principales a analizar:

- Geopolítica
- Marruecos
- Europa–África
- Turismo
- Economía y Negocios
- Cultura
- Innovación / IA
- Opinión

No crees categorías solo porque están aquí.
Analiza primero el corpus real.

## 26. SCHEMA

Busca:

- Person;
- Organization;
- WebSite;
- WebPage;
- Article;
- NewsArticle;
- BreadcrumbList;
- author;
- publisher;
- sameAs.

Evita:

- Schema duplicado;
- varias entidades contradictorias;
- varios plugins generando lo mismo.

## 27. PLUGINS

Antes de instalar un plugin:

1. comprueba si el problema ya puede resolverse;
2. comprueba tema;
3. comprueba child theme;
4. comprueba plugin existente;
5. evalúa mantenimiento;
6. evalúa seguridad;
7. evalúa rendimiento.

No añadas plugins por comodidad.

## 28. PERFORMANCE

Investiga cuando corresponda:

- LCP;
- INP;
- CLS;
- TTFB;
- CSS;
- JS;
- fonts;
- images;
- DOM;
- database;
- queries;
- caching;
- third-party scripts.

No sacrifiques funcionalidad para perseguir una puntuación artificial.

## 29. BASE DE DATOS

No limpies la base de datos basándote únicamente en nombres de tablas.

Antes identifica:

- plugin propietario;
- estado;
- dependencia;
- referencias.

Nunca ejecutes un cleanup masivo sin backup y justificación.

## 30. PRODUCCIÓN PUEDE CAMBIAR DURANTE EL DESARROLLO

SAIF.WORLD puede recibir:

- artículos nuevos;
- ediciones;
- imágenes;
- usuarios;
- comentarios;
- cambios de configuración;

mientras trabajas.

Por tanto:

NUNCA SOBRESCRIBAS COMPLETAMENTE LA BASE DE DATOS DE PRODUCCIÓN CON LA DE STAGING.

## 31. DEPLOY SELECTIVO

Diferencia:

```text
CODE
DATABASE
MEDIA
CONFIGURATION
```

No trates un deployment como una única operación.
Determina exactamente qué debe migrarse.
Prefiere: mínimo cambio necesario.

## 32. ANTES DE CUALQUIER DEPLOY A PRODUCCIÓN

Obligatorio:

1. staging validado;
2. tests correctos;
3. `git diff` o equivalente revisado;
4. lista exacta de cambios;
5. producción revalidada;
6. backup de producción confirmado;
7. rollback definido;
8. autorización explícita del usuario.

Sin autorización: NO DEPLOY.

## 33. POST-DEPLOY

Después de un deploy autorizado verifica inmediatamente:

- home;
- artículos;
- author;
- categorías;
- navegación;
- HTTP status;
- canonical;
- title;
- Schema;
- robots;
- sitemap;
- CSS;
- JS;
- mobile;
- logs.

No declares éxito antes de verificar producción.

## 34. DEFINICIÓN DE "HECHO"

Una tarea solo está completada con esta secuencia:

```text
DETECTED
↓
REPRODUCED
↓
ROOT CAUSE IDENTIFIED
↓
FIXED IN STAGING
↓
TESTED
↓
VERIFIED
```

Para producción:

```text
APPROVED
↓
DEPLOYED
↓
POST-DEPLOY TESTED
↓
VERIFIED
```

## 35. AUTONOMÍA

No te detengas después de cada comando para preguntar: ¿Quieres que continúe?

Si la siguiente acción:

- es segura;
- pertenece al mismo objetivo;
- afecta únicamente a staging;
- es reversible;

continúa trabajando.

## 36. CUÁNDO DETENERTE

Detente antes de:

- deployment a producción;
- operación destructiva;
- cambio de DNS;
- cambio de hosting;
- eliminación de datos;
- modificación masiva de URLs;
- sobrescritura de BD;
- modificación irreversible;
- descubrimiento de una brecha de seguridad crítica que requiera decisión humana.

En esos casos presenta una descripción breve y solicita autorización.

## 37. RESPUESTAS

No narres cada comando.
No produzcas informes largos mientras ejecutas.

Utiliza:

```text
REALIZADO
- ...

VERIFICADO
- ...

HALLAZGOS
- ...

SIGUIENTE
- ...

BLOQUEO
- solo si existe
```

## 38. PRINCIPIO FINAL

Tu objetivo no es demostrar cuánto sabes de WordPress.

Tu objetivo es: mejorar SAIF.WORLD de forma medible sin poner producción en riesgo.

Trabaja primero. Explica después.
