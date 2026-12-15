# Asistente Académico — Sistema integrado de análisis de lenguaje

Proyecto integrador de Lingüística Computacional. Implementa un lenguaje académico controlado y procesa sus comandos mediante tres fases: análisis léxico, sintáctico y semántico.

**Carrera:** Ingeniería en Sistemas Computacionales  
**Profesor:** Alejandro Isidoro Madariaga  
**Integrantes:** Manuel Pool, Jorge Medina e Isaac Cardos

## Estado de la entrega

La rama principal incluye el lexer basado en autómatas finitos deterministas, el parser descendente recursivo LL(1), el analizador semántico y una interfaz de consola que presenta un reporte integrado. El proyecto utiliza únicamente la biblioteca estándar de Python; no emplea generadores ni bibliotecas externas de procesamiento de lenguaje.

## Funcionalidades

- Reconocimiento de palabras reservadas, identificadores Unicode, números enteros y decimales, cadenas, operadores y delimitadores.
- Diagnósticos léxicos LEX001–LEX004 con ubicación y recuperación.
- Validación sintáctica de los comandos mostrar, agregar, consultar y buscar.
- Construcción de árboles sintácticos con lexemas y posiciones.
- Validaciones semánticas de rangos numéricos, nombres vacíos, duplicados, concordancia entre objetos y filtros e identificadores de listas.
- Tabla de símbolos local al documento.
- Reporte por consola y exportación del reporte integrado a TXT.
- Interfaz gráfica Tkinter para la fase léxica y visualizador paso a paso de AFD.
- Pruebas unitarias y de integración con unittest.
- Script de demostración automatizada sobre archivos de texto.

## Requisitos e instalación

- Python 3.10 o superior.
- Tkinter es necesario únicamente para abrir la interfaz gráfica.
- No se requiere instalar paquetes externos ni ejecutar pip install.

Clonar la rama principal:

    git clone https://github.com/ManuFortnite2007/asistente-academico-linguistica.git
    cd asistente-academico-linguistica
    python --version
    python -m unittest discover -s tests -v

En Windows también puede utilizarse el comando py en lugar de python. En Linux puede ser necesario usar python3. Para instalar Tkinter en Arch/CachyOS: sudo pacman -S tk. En Debian/Ubuntu: sudo apt install python3-tk.

## Ejecutar el pipeline integrado

El comando integrar ejecuta las tres fases sobre el mismo archivo y muestra tokens, árboles sintácticos, tabla de símbolos, diagnósticos semánticos y un resumen final.

    python main.py integrar ejemplos/integracion_valida.txt
    python main.py integrar ejemplos/integracion_semantica_invalida.txt
    python main.py integrar ejemplos/sintaxis_invalida.txt
    python main.py integrar ejemplos/entrada_invalida.txt

Guardar el reporte en un archivo:

    python main.py integrar ejemplos/integracion_valida.txt --salida reporte_integrado.txt

Omitir los árboles cuando se necesita una salida compacta:

    python main.py integrar ejemplos/integracion_valida.txt --sin-arbol

Códigos de salida del comando integrar: 0 si las tres fases no detectan errores, 1 si existe algún error léxico, sintáctico o semántico, y 2 si no se puede leer el archivo o guardar el reporte. Las advertencias semánticas se presentan sin invalidar por sí solas el análisis.

## Reglas semánticas

| Código | Regla |
|---|---|
| SEM001 | La calificación debe ser numérica y estar entre 0 y 100, inclusive. |
| SEM002 | Evita declarar dos veces una entidad de la misma categoría con el mismo nombre normalizado. |
| SEM003 | Comprueba que el filtro corresponda al objeto académico; por ejemplo, materias no admite pendientes. |
| SEM004 | Advierte cuando una referencia no aparece en una categoría ya declarada en el documento. |
| SEM005 | Rechaza nombres o criterios vacíos. |
| SEM006 | Rechaza identificadores de lista no positivos o repetidos. |

La tabla de símbolos guarda categoría, nombre original y normalizado, tipo de dato y posición. Su ámbito corresponde al documento analizado. No existe todavía una base de datos ni persistencia entre ejecuciones; por ello, SEM004 es una advertencia local y no una consulta a un catálogo institucional.

## Otros comandos

Análisis exclusivamente léxico:

    python main.py analizar ejemplos/entrada_valida.txt
    python main.py analizar ejemplos/entrada_invalida.txt
    python main.py analizar ejemplos/entrada_avanzada.txt --exportar salida.json
    python main.py --gui

Análisis exclusivamente sintáctico y árboles:

    python main.py sintaxis ejemplos/sintaxis_valida.txt
    python main.py sintaxis ejemplos/sintaxis_invalida.txt

## Demostración automatizada

El script ejecuta cuatro archivos: un caso correcto, uno con errores semánticos, uno con errores sintácticos y uno con errores léxicos. Comprueba los códigos de salida esperados.

    python scripts/demo_integracion.py

## Pruebas automatizadas

Ejecutar toda la suite:

    python -m unittest discover -s tests -v

La suite contiene 51 pruebas: infraestructura y modelos, exportación, autómatas y lexer, parser, analizador semántico y pipeline integrado. GitHub Actions ejecuta las pruebas en Windows y Linux con Python 3.10 y 3.12.

## Arquitectura del código

    src/
    ├── analizadores/
    │   ├── analizador_lexico.py
    │   ├── analizador_sintactico.py
    │   ├── analizador_semantico.py
    │   └── reconocedores.py
    ├── core/
    │   ├── lector_texto.py
    │   └── exportador.py
    ├── gui/
    │   ├── aplicacion.py
    │   └── visualizador_automatas.py
    ├── modelos/
    │   ├── automata.py
    │   ├── diagnostico.py
    │   ├── resultado.py
    │   ├── semantica.py
    │   ├── sintaxis.py
    │   └── token.py
    ├── cli.py
    └── cli_integrado.py

    ejemplos/
    scripts/demo_integracion.py
    tests/
    docs/

## Documentación

- docs/arquitectura.md: componentes y flujo de datos.
- docs/especificacion_lexica.md: categorías, caracteres y errores del lexer.
- docs/especificacion_sintactica.md: gramática LL(1) y recuperación.
- docs/especificacion_semantica.md: reglas, tabla de símbolos y diagnósticos.
- docs/pruebas_y_trazabilidad.md: estrategia y relación de pruebas.

## Limitaciones conocidas

El lenguaje es un subconjunto controlado de comandos académicos, no un intérprete general de español. Los árboles se muestran en la consola. La interfaz gráfica existente presenta la fase léxica; el pipeline completo de las tres fases se ejecuta por consola. La tabla de símbolos es temporal y no reemplaza un catálogo institucional persistente. El programa valida y reporta comandos, pero no ejecuta operaciones académicas ni modifica registros reales.
