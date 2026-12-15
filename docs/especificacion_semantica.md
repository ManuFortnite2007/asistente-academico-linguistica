# Fase 4 — Especificación del analizador semántico

## Propósito y alcance

El analizador semántico recibe el resultado del parser LL(1) y valida la coherencia de los comandos aceptados dentro del dominio académico. No sustituye al lexer ni al parser y no ejecuta acciones sobre una base de datos. La tabla de símbolos vive durante el análisis de un documento.

## Reglas implementadas

| Regla | Validación | Diagnóstico |
|---|---|---|
| Tipo y rango de calificación | Una calificación debe ser numérica y estar entre 0 y 100, inclusive. | SEM001 |
| Unicidad de entidades | No se puede declarar dos veces una tarea, materia, examen, proyecto o recordatorio con el mismo nombre normalizado dentro del documento. | SEM002 |
| Concordancia objeto-filtro | Los filtros de estado deben corresponder al objeto académico. Por ejemplo, materias no admite el filtro pendientes. | SEM003 |
| Referencia local | Si ya se declararon entidades de la categoría consultada, se advierte cuando la referencia no aparece en la tabla local. | SEM004 |
| Nombre requerido | No se permiten nombres o criterios de búsqueda vacíos. | SEM005 |
| Identificadores de lista | Los identificadores deben ser positivos y no repetirse en una misma lista. | SEM006 |

### Compatibilidad de filtros

- tareas, proyectos, exámenes y recordatorios: pendientes, completadas, próximos.
- horarios: próximos.
- Los demás objetos no aceptan filtros de estado.
- Las listas de identificadores se admiten para tareas, materias, exámenes, proyectos, recordatorios y calificaciones.

### Tipos y valores

Las declaraciones académicas se almacenan como ENTIDAD_ACADEMICA. Las calificaciones son valores numéricos (entero o decimal) y se validan en el intervalo cerrado [0, 100]. La forma original del nombre se conserva; para comparar se utiliza una versión normalizada en minúsculas y sin diacríticos.

## Tabla de símbolos

Cada símbolo contiene categoría, nombre original, nombre normalizado, tipo de dato y ubicación (línea y columna). La clave de búsqueda es (categoría, nombre_normalizado), por lo que una tarea y una materia pueden compartir nombre sin colisionar, mientras que dos declaraciones equivalentes de la misma categoría se consideran duplicadas.

El ámbito es el documento analizado. No existe persistencia entre ejecuciones ni catálogo académico externo. Por ello, SEM004 es una advertencia de referencia local, no una afirmación de que la entidad no exista en una base de datos real. Las búsquedas no exigen que el elemento ya esté declarado: su finalidad puede ser localizar una entidad aún no registrada.

## Integración del pipeline

1. AnalizadorLexico produce tokens y diagnósticos léxicos.
2. AnalizadorSintactico consume esos tokens y construye árboles S para los comandos válidos; omite líneas con errores léxicos.
3. AnalizadorSemantico recibe ResultadoSintactico, inspecciona sus nodos y crea símbolos y diagnósticos.
4. cli_integrado.py presenta tokens, árboles, tabla de símbolos, diagnósticos y resultado final.

## Códigos y severidad

Los códigos SEM001, SEM002, SEM003, SEM005 y SEM006 son errores y hacen que el análisis integrado sea rechazado. SEM004 es advertencia informativa: se muestra en el reporte, pero no invalida por sí sola el resultado.

## Limitaciones

La tabla de símbolos no representa un catálogo persistente ni una base de datos. Tampoco se realizan operaciones CRUD ni se comprueba la existencia de materias o tareas fuera del texto actual. Esas capacidades requerirían una capa de persistencia y una especificación adicional del dominio.
