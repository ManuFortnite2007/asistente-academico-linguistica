# Pruebas y trazabilidad del sistema integrado

## Ejecución

Desde la raíz del repositorio:

    python -m unittest discover -s tests -v
    python scripts/demo_integracion.py

La suite incorpora 51 pruebas automatizadas: 37 de infraestructura, lexer, parser y exportación, 10 del analizador semántico y 4 del pipeline completo.

## Cobertura por fase

| Área | Comprobaciones | Archivo |
|---|---|---|
| Modelos y lector | Token, AFD básico, lectura y posiciones | tests/test_base.py |
| Exportación | TXT, CSV, JSON, formatos inválidos y archivos UTF-8 | tests/test_exportador.py |
| Lexer y AFD | Categorías, Unicode, cadenas, escapes, números, posiciones, errores y recuperación | tests/test_lexer.py |
| Parser LL(1) | Comandos válidos, árboles, errores esperados y recuperación por línea | tests/test_parser.py |
| Semántica | Calificaciones, duplicados, filtros, tabla de símbolos, referencias y listas | tests/test_semantico.py |
| Integración | Pipeline válido y errores léxicos, sintácticos y semánticos | tests/test_integracion.py |

## Casos de demostración con archivos

| Archivo | Propósito | Resultado esperado |
|---|---|---|
| ejemplos/integracion_valida.txt | Muestra declaraciones, consulta, búsqueda y filtro válidos | ACEPTADO |
| ejemplos/integracion_semantica_invalida.txt | Calificación fuera de rango, duplicado y filtro incompatible | SEM001, SEM002 y SEM003 |
| ejemplos/sintaxis_invalida.txt | Comandos que incumplen la gramática | Diagnósticos SYN |
| ejemplos/entrada_invalida.txt | Símbolos y cadenas léxicamente incorrectos | Diagnósticos LEX |

## Códigos de diagnóstico

- LEX001–LEX004: símbolo no reconocido, cadena sin cierre, decimal incompleto y escape no admitido.
- SYN001–SYN004: token inesperado, comando incompleto, tokens sobrantes y acción fuera de la gramática.
- SEM001–SEM006: calificación fuera de rango, entidad duplicada, filtro incompatible, referencia local no encontrada, nombre vacío e identificador de lista no válido.

SEM004 es una advertencia; el resto de los códigos semánticos son errores. La clasificación se mantiene explícita en la salida.

## Trazabilidad de requisitos

| Requisito de entrega | Implementación | Evidencia |
|---|---|---|
| Cadena léxica, sintáctica y semántica | cli_integrado.py | test_pipeline_valido_incluye_tres_fases |
| Construcción propia del lexer y parser | AnalizadorLexico y AnalizadorSintactico | tests/test_lexer.py y tests/test_parser.py |
| Validación de tipos y reglas del dominio | AnalizadorSemantico | tests/test_semantico.py |
| Tabla de símbolos | Simbolo y ResultadoSemantico | test_registro_crea_simbolo |
| Tokens y árboles en salida | Generador de reporte | test_pipeline_valido_incluye_tres_fases |
| Pruebas con archivos de texto | ejemplos/ | scripts/demo_integracion.py |
| Sin bibliotecas de terceros de PLN | Biblioteca estándar de Python | requirements.txt sin dependencias externas |

## Criterio de aceptación del pipeline

El comando integrar retorna código 0 cuando no hay errores léxicos, sintácticos ni semánticos. Retorna código 1 si se detecta al menos un error de análisis y código 2 ante problemas de lectura o escritura. Una advertencia semántica no cambia por sí sola el código de aceptación.

GitHub Actions ejecuta la suite con Python 3.10 y 3.12 en Windows y Linux. El resultado debe revisarse en la pestaña Actions del repositorio.
