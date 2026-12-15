# Arquitectura final del sistema

## Diagrama de componentes y flujo de datos

    flowchart TD
        A[Archivo UTF-8 de entrada] --> B[LectorTexto]
        B --> C[Analizador léxico]
        D[AFD y reconocedores] --> C
        C --> E[Tokens + diagnósticos LEX]
        E --> F[Analizador sintáctico LL(1)]
        F --> G[Árboles sintácticos + diagnósticos SYN]
        G --> H[Analizador semántico]
        H --> I[Tabla de símbolos]
        H --> J[Validaciones + diagnósticos SEM]
        E --> K[Generador de reporte]
        G --> K
        I --> K
        J --> K
        K --> L[Consola / archivo TXT]

## Responsabilidades

- **LectorTexto:** carga archivos UTF-8 y mantiene el texto fuente.
- **AnalizadorLexico:** recorre los caracteres, selecciona los AFD y genera tokens con tipo, lexema, línea y columna. También produce diagnósticos y recuperación.
- **Automata y reconocedores:** definen los estados, transiciones y condiciones de aceptación usados por el lexer.
- **AnalizadorSintactico:** agrupa tokens por línea y aplica la gramática LL(1) mediante descenso recursivo. Construye un árbol para cada comando válido y registra errores con símbolos esperados.
- **AnalizadorSemantico:** recibe los árboles de comandos válidos, valida tipos, rangos, concordancia de dominio y duplicados, y construye la tabla de símbolos local al documento.
- **CLI integrado:** coordina las fases y presenta tokens, árboles, símbolos, diagnósticos y resumen final.
- **GUI Tkinter:** conserva la interfaz interactiva y el visualizador de los AFD de la fase léxica.
- **ExportadorResultados:** exporta los resultados léxicos a TXT, CSV o JSON.

## Secuencia de procesamiento

1. El archivo de entrada se lee como UTF-8.
2. El lexer reconoce las unidades léxicas. Si una línea contiene un error léxico, el parser la omite para evitar mezclar diagnósticos de fases distintas.
3. El parser recibe los tokens restantes, valida la gramática, genera árboles y recupera el análisis en la siguiente línea cuando encuentra un error sintáctico.
4. El analizador semántico evalúa únicamente los comandos sintácticamente aceptados. Las declaraciones se agregan a una tabla de símbolos en memoria.
5. El generador muestra un informe único. El resultado es aceptado cuando no existen errores léxicos, sintácticos ni semánticos. Las advertencias SEM004 se muestran, pero no invalidan por sí solas.

## Estructura de módulos

- src/analizadores/analizador_lexico.py
- src/analizadores/analizador_sintactico.py
- src/analizadores/analizador_semantico.py
- src/modelos/semantica.py
- src/cli_integrado.py
- tests/test_semantico.py y tests/test_integracion.py

La arquitectura mantiene separadas las responsabilidades: el lexer no interpreta gramática, el parser no consulta el dominio y el analizador semántico no vuelve a tokenizar el texto.
