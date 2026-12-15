# Asistente Académico — Analizador léxico, sintáctico y semántico

Proyecto integrador de **Lingüística Computacional**. El sistema procesa comandos académicos escritos en un lenguaje controlado y aplica una cadena de tres fases: análisis léxico, análisis sintáctico LL(1) y análisis semántico.

**Carrera:** Ingeniería en Sistemas Computacionales  
**Asignatura:** Lingüística Computacional  
**Profesor:** Alejandro Isidoro Madariaga  
**Integrantes:** Manuel Pool, Jorge Medina e Isaac Cardos

---

## Índice

1. [Descripción general](#1-descripción-general)
2. [Objetivos y alcance](#2-objetivos-y-alcance)
3. [Funcionalidades del sistema](#3-funcionalidades-del-sistema)
4. [Requisitos e instalación](#4-requisitos-e-instalación)
5. [Inicio rápido: ejecutar las tres fases](#5-inicio-rápido-ejecutar-las-tres-fases)
6. [Lenguaje de comandos y ejemplos](#6-lenguaje-de-comandos-y-ejemplos)
7. [Cómo funciona el análisis](#7-cómo-funciona-el-análisis)
8. [Reglas del analizador semántico](#8-reglas-del-analizador-semántico)
9. [Interfaz gráfica](#9-interfaz-gráfica)
10. [Comandos disponibles por consola](#10-comandos-disponibles-por-consola)
11. [Archivos de ejemplo](#11-archivos-de-ejemplo)
12. [Pruebas unitarias y de integración](#12-pruebas-unitarias-y-de-integración)
13. [Estructura del proyecto](#13-estructura-del-proyecto)
14. [Documentación técnica complementaria](#14-documentación-técnica-complementaria)
15. [Diagnósticos y códigos de salida](#15-diagnósticos-y-códigos-de-salida)
16. [Limitaciones conocidas](#16-limitaciones-conocidas)
17. [Solución de problemas](#17-solución-de-problemas)

---

## 1. Descripción general

El **Asistente Académico** reconoce y valida instrucciones textuales relacionadas con tareas, materias, horarios, exámenes, proyectos, recordatorios y calificaciones.

El usuario escribe sus instrucciones en un archivo de texto UTF-8. El programa identifica las unidades léxicas, comprueba que cada comando cumpla la gramática definida y, finalmente, verifica que la instrucción tenga coherencia con las reglas del dominio académico.

La implementación se construyó con Python y su biblioteca estándar. Los autómatas, el parser y las reglas semánticas forman parte del código del proyecto; no se utilizan generadores de analizadores ni bibliotecas externas de procesamiento de lenguaje.

### Ruta rápida para revisar el proyecto

Para ejecutar la demostración principal:

    python main.py integrar ejemplos/integracion_valida.txt

Para mostrar los casos correctos e incorrectos de las tres fases:

    python scripts/demo_integracion.py

Para ejecutar todas las pruebas automatizadas:

    python -m unittest discover -s tests -v

---

## 2. Objetivos y alcance

### Objetivo general

Desarrollar un sistema de procesamiento de comandos académicos que integre analizadores léxico, sintáctico y semántico, con construcción propia de sus mecanismos de reconocimiento y validación.

### Objetivos específicos

- Reconocer palabras reservadas, identificadores, números, cadenas, operadores y delimitadores.
- Validar la estructura de los comandos mediante una gramática libre de contexto analizada con un parser descendente recursivo LL(1).
- Construir árboles sintácticos para representar la estructura de los comandos aceptados.
- Validar tipos, rangos y coherencia entre las entidades y filtros del dominio académico.
- Mantener una tabla de símbolos durante el análisis de cada documento.
- Presentar tokens, árboles, diagnósticos y resultados en un reporte integrado.
- Comprobar el funcionamiento mediante pruebas unitarias, pruebas de integración y archivos de demostración.

### Alcance funcional

El sistema analiza y reporta comandos; no ejecuta operaciones reales sobre un sistema escolar. La tabla de símbolos es temporal y se construye con las declaraciones encontradas en el documento actual. No existe conexión con una base de datos institucional ni persistencia entre ejecuciones.

---

## 3. Funcionalidades del sistema

| Módulo | Función principal | Resultado |
|---|---|---|
| Analizador léxico | Reconoce caracteres y unidades léxicas mediante AFD. | Tokens y diagnósticos LEX. |
| Analizador sintáctico | Valida comandos mediante gramática LL(1). | Árboles sintácticos y diagnósticos SYN. |
| Analizador semántico | Comprueba tipos, rangos, filtros, duplicados y referencias locales. | Tabla de símbolos y diagnósticos SEM. |
| CLI integrado | Coordina las tres fases sobre un archivo. | Reporte completo en consola o TXT. |
| Interfaz gráfica | Permite trabajar con el analizador léxico y visualizar los AFD. | Editor, tokens y diagnósticos léxicos. |
| Exportador | Guarda resultados del análisis léxico. | Archivos TXT, CSV o JSON. |

---

## 4. Requisitos e instalación

### Requisitos

- Python 3.10 o superior.
- Git para clonar el repositorio.
- Tkinter únicamente si se desea abrir la interfaz gráfica.
- No se necesitan paquetes externos de Python.

El archivo requirements.txt documenta que el proyecto no tiene dependencias externas de procesamiento de lenguaje.

### Descargar el repositorio

Clonar la rama principal:

    git clone https://github.com/ManuFortnite2007/asistente-academico-linguistica.git

Entrar en la carpeta:

    cd asistente-academico-linguistica

Comprobar la versión de Python:

    python --version

En Windows también puede utilizarse el comando py. En Linux, si python no está disponible, utilice python3.

### Verificar la instalación

Ejecutar la suite de pruebas:

    python -m unittest discover -s tests -v

No es necesario ejecutar pip install para instalar bibliotecas de procesamiento de lenguaje.

### Requisito adicional para la interfaz gráfica

En Windows, Tkinter suele incluirse con la instalación habitual de Python.

En Arch Linux o CachyOS:

    sudo pacman -S tk

En Debian o Ubuntu:

    sudo apt install python3-tk

La modalidad de consola puede utilizarse aunque Tkinter no esté instalado.

---

## 5. Inicio rápido: ejecutar las tres fases

La forma recomendada de utilizar el sistema completo es el subcomando **integrar**. Este recibe un archivo de texto y ejecuta, en orden, el lexer, el parser y el analizador semántico.

### Caso válido

    python main.py integrar ejemplos/integracion_valida.txt

El reporte presenta cuatro apartados:

1. **Análisis léxico:** tabla de tokens con tipo, lexema, línea y columna.
2. **Análisis sintáctico:** comandos aceptados y sus árboles sintácticos.
3. **Análisis semántico:** tabla de símbolos, validaciones y diagnósticos.
4. **Resumen:** cantidades de tokens, comandos, errores y advertencias, junto con el resultado final.

Cuando no se encuentran errores, el reporte termina con:

    RESULTADO FINAL: ACEPTADO

### Caso con errores semánticos

    python main.py integrar ejemplos/integracion_semantica_invalida.txt

Este archivo contiene una calificación fuera de rango, una declaración duplicada y un filtro incompatible. El sistema debe mostrar diagnósticos SEM001, SEM002 y SEM003.

### Guardar el reporte integrado

    python main.py integrar ejemplos/integracion_valida.txt --salida reporte_integrado.txt

El archivo TXT se guarda en la ruta indicada. El reporte incluye los tokens, árboles y validaciones semánticas.

### Omitir los árboles sintácticos

    python main.py integrar ejemplos/integracion_valida.txt --sin-arbol

Esta opción conserva las validaciones y el resto del reporte, pero omite la impresión de los árboles para producir una salida más compacta.

---

## 6. Lenguaje de comandos y ejemplos

El sistema utiliza un lenguaje académico controlado. Cada comando se escribe en una línea independiente.

### Comandos admitidos

| Acción | Propósito | Ejemplo |
|---|---|---|
| mostrar | Consultar elementos visualizables. | mostrar tareas pendientes |
| agregar | Declarar una entidad académica o una calificación. | agregar tarea "Entregar proyecto" |
| consultar | Consultar un objeto académico y, opcionalmente, una referencia. | consultar el horario de redes |
| buscar | Buscar una entidad por categoría y nombre. | buscar tarea "Proyecto de redes" |

### Ejemplos de entrada

Mostrar tareas pendientes:

    mostrar tareas pendientes

Agregar una tarea:

    agregar tarea "Entregar proyecto"

Agregar una materia:

    agregar materia "Matemáticas"

Registrar una calificación:

    agregar calificacion 95.5

Consultar un horario:

    consultar el horario de redes

Buscar un proyecto:

    buscar tarea "Proyecto de redes"

Mostrar elementos mediante una lista numérica:

    mostrar recordatorios [1, 2, 3]

### Reglas generales de escritura

- La entrada se guarda como texto UTF-8.
- Se procesa un comando por línea.
- Las cadenas de texto se escriben entre comillas dobles.
- Se admiten comentarios iniciados con # o // hasta el final de la línea.
- Los espacios y tabulaciones separan unidades léxicas.
- Las palabras se comparan sin distinguir mayúsculas ni diacríticos; el lexema original se conserva.
- Una palabra válida que no pertenece al vocabulario reservado puede reconocerse como IDENTIFICADOR.

### Gramática general

La gramática del parser se resume en las siguientes producciones:

    S             → Comando FIN
    Comando       → Mostrar | Agregar | Consultar | Buscar
    Mostrar       → MOSTRAR ObjVisual Filtro
    Filtro        → PENDIENTES | COMPLETADAS | PROXIMOS | Lista | ε
    Lista         → CORCH_I Num ColaNums CORCH_D
    Agregar       → AGREGAR Carga
    Carga         → TipoAlta Nombre | CALIFICACION Num
    Consultar     → CONSULTAR DetOpt ObjConsulta RefOpt
    Buscar        → BUSCAR TipoBusqueda Nombre
    Nombre        → CADENA | IDENTIFICADOR | SUSTANTIVO
    Num           → NUM_ENTERO | NUM_DECIMAL

La especificación sintáctica complementaria contiene el conjunto completo de símbolos y alternativas de cada producción.

---

## 7. Cómo funciona el análisis

El procesamiento se realiza de forma secuencial. Cada fase recibe el resultado de la fase anterior y tiene una responsabilidad específica.

### 7.1 Análisis léxico

El lexer recorre el texto carácter por carácter y utiliza autómatas finitos deterministas para reconocer identificadores, números y cadenas. También identifica operadores, delimitadores y palabras reservadas del vocabulario académico.

Cada token conserva:

- Tipo de token.
- Lexema original.
- Número de línea.
- Número de columna.
- Forma normalizada, cuando corresponde.

Si encuentra un símbolo o una secuencia no admitida, genera un diagnóstico léxico y trata de continuar con el resto del documento.

### 7.2 Análisis sintáctico

El parser recibe los tokens producidos por el lexer y aplica una gramática libre de contexto mediante descenso recursivo LL(1).

Cada producción está representada por una función que reconoce los símbolos esperados y construye nodos del árbol sintáctico. Cuando una sentencia es válida, el programa presenta su árbol con los símbolos, lexemas y posiciones.

El análisis se realiza por línea. Si una sentencia contiene un error sintáctico, el parser informa el problema y continúa con las siguientes líneas.

### 7.3 Análisis semántico

El analizador semántico recibe los árboles sintácticos de los comandos aceptados. Después comprueba las reglas del dominio académico:

- Que las calificaciones tengan un valor numérico permitido.
- Que no se repitan declaraciones equivalentes de una misma categoría.
- Que los filtros sean coherentes con el objeto consultado.
- Que las referencias puedan contrastarse con las declaraciones del documento.
- Que los nombres no estén vacíos.
- Que los valores numéricos de las listas sean positivos y no se repitan.

Las declaraciones válidas se registran en una tabla de símbolos temporal.

### 7.4 Reporte integrado

El módulo de consola reúne los resultados de las tres fases. El reporte separa los tokens, los árboles sintácticos y los diagnósticos semánticos para que sea posible identificar en qué etapa se produjo cada problema.

El resultado final se considera aceptado cuando no existen errores léxicos, sintácticos ni semánticos. Una advertencia SEM004 no invalida por sí sola el análisis.

---

## 8. Reglas del analizador semántico

El analizador utiliza los siguientes códigos:

| Código | Regla | Severidad |
|---|---|---|
| SEM001 | La calificación debe ser numérica y estar entre 0 y 100, inclusive. | ERROR |
| SEM002 | No se permite declarar dos veces una entidad de la misma categoría con el mismo nombre normalizado dentro del documento. | ERROR |
| SEM003 | El filtro debe corresponder al objeto académico. Por ejemplo, materias no admite pendientes. | ERROR |
| SEM004 | Se advierte cuando una referencia no aparece entre las entidades de la categoría declaradas previamente en el documento. | ADVERTENCIA |
| SEM005 | No se permiten nombres o criterios vacíos. | ERROR |
| SEM006 | Los valores numéricos de una lista deben ser positivos y no repetirse. | ERROR |

### Tabla de símbolos

Cada símbolo contiene los siguientes campos:

| Campo | Descripción |
|---|---|
| categoria | Tipo de entidad: tarea, materia, examen, proyecto o recordatorio. |
| nombre | Nombre original tal como aparece en el texto. |
| normalizado | Nombre utilizado para las comparaciones. |
| tipo_dato | Clasificación del dato almacenado. |
| linea | Línea de origen en el archivo. |
| columna | Columna de origen en el archivo. |

La clave lógica de búsqueda utiliza la categoría y el nombre normalizado. Por ello, dos entidades de categorías distintas pueden compartir un nombre, pero dos declaraciones equivalentes de una misma categoría se consideran duplicadas.

### Alcance de las referencias

La tabla de símbolos existe únicamente durante el análisis del archivo actual. No se consulta un catálogo externo ni una base de datos institucional.

Por esta razón, SEM004 es una advertencia local: si el documento ya declaró entidades de una categoría y después consulta un nombre que no aparece en esa tabla, el sistema muestra la advertencia. No significa que la entidad no exista en la institución.

La especificación completa se encuentra en docs/especificacion_semantica.md.

---

## 9. Interfaz gráfica

Para abrir la interfaz gráfica:

    python main.py --gui

La interfaz Tkinter permite utilizar las funciones del analizador léxico: abrir texto, analizarlo, consultar los tokens y revisar diagnósticos. Incluye un visualizador de los autómatas finitos deterministas para observar sus estados y transiciones.

**Importante:** la interfaz gráfica actual está enfocada en la fase léxica. El procesamiento integrado de las tres fases, incluidos los árboles sintácticos y las validaciones semánticas, se ejecuta mediante el comando de consola integrar.

Si Tkinter no está disponible, los comandos de consola siguen funcionando.

---

## 10. Comandos disponibles por consola

### Ayuda general

    python main.py --help

### Análisis exclusivamente léxico

Entrada válida:

    python main.py analizar ejemplos/entrada_valida.txt

Entrada con errores:

    python main.py analizar ejemplos/entrada_invalida.txt

Exportar resultados léxicos:

    python main.py analizar ejemplos/entrada_avanzada.txt --exportar salida.json

También se admiten los formatos TXT y CSV:

    python main.py analizar ejemplos/entrada_valida.txt --exportar salida.csv
    python main.py analizar ejemplos/entrada_invalida.txt --exportar salida.txt

Ejecutar una traza de un autómata:

    python main.py analizar ejemplos/entrada_valida.txt --traza identificador --entrada-traza curso_2026

### Análisis exclusivamente sintáctico

Mostrar árboles de comandos válidos:

    python main.py sintaxis ejemplos/sintaxis_valida.txt

Mostrar diagnósticos de sintaxis:

    python main.py sintaxis ejemplos/sintaxis_invalida.txt

Guardar el reporte sintáctico:

    python main.py sintaxis ejemplos/sintaxis_valida.txt --salida resultado_parser.txt

Omitir los árboles:

    python main.py sintaxis ejemplos/sintaxis_valida.txt --sin-arbol

### Análisis integrado de las tres fases

    python main.py integrar ejemplos/integracion_valida.txt
    python main.py integrar ejemplos/integracion_semantica_invalida.txt

Guardar el reporte:

    python main.py integrar ejemplos/integracion_valida.txt --salida reporte_integrado.txt

---

## 11. Archivos de ejemplo

La carpeta ejemplos contiene archivos de texto para probar distintos escenarios.

| Archivo | Propósito | Resultado esperado |
|---|---|---|
| entrada_valida.txt | Entrada de referencia para el lexer. | Tokens reconocidos sin errores. |
| entrada_invalida.txt | Símbolos o cadenas con errores léxicos. | Diagnósticos LEX. |
| entrada_avanzada.txt | Identificadores, cadenas, números y otros elementos del lenguaje. | Reporte léxico ampliado. |
| entrada_multilinea.txt | Prueba de varias líneas y posiciones. | Tokens con ubicación correcta. |
| sintaxis_valida.txt | Comandos que cumplen la gramática. | Árboles sintácticos válidos. |
| sintaxis_invalida.txt | Comandos que incumplen la gramática. | Diagnósticos SYN. |
| integracion_valida.txt | Flujo completo de declaraciones, consultas y búsquedas. | Resultado integrado ACEPTADO. |
| integracion_semantica_invalida.txt | Calificación fuera de rango, duplicado y filtro incompatible. | Diagnósticos SEM001, SEM002 y SEM003. |

---

## 12. Pruebas unitarias y de integración

El proyecto utiliza unittest, incluido en la biblioteca estándar de Python.

### Ejecutar todas las pruebas

    python -m unittest discover -s tests -v

La suite está organizada en **53 pruebas automatizadas**:

| Archivo | Cobertura |
|---|---|
| tests/test_base.py | Modelos, lector de texto y autómata básico. |
| tests/test_exportador.py | Exportación, lectura UTF-8 y manejo de archivos. |
| tests/test_lexer.py | Tokens, AFD, Unicode, números, cadenas, posiciones y recuperación. |
| tests/test_parser.py | Comandos válidos, árboles, errores sintácticos y recuperación. |
| tests/test_semantico.py | Rangos, duplicados, filtros, tabla de símbolos, referencias y listas. |
| tests/test_integracion.py | Flujo de las tres fases y diagnósticos léxicos, sintácticos y semánticos. |

### Demostración automatizada

También se proporciona un script que ejecuta cuatro archivos de prueba y verifica el código de salida esperado.

    python scripts/demo_integracion.py

Los escenarios son:

1. Archivo válido para demostrar la aceptación del pipeline.
2. Archivo con errores semánticos.
3. Archivo con errores sintácticos.
4. Archivo con errores léxicos.

El script informa cuántos escenarios se ejecutaron correctamente y termina con código 0 cuando todos producen el resultado esperado.

### Integración continua

GitHub Actions ejecuta la compilación y las pruebas en una matriz de entornos:

- Windows y Linux.
- Python 3.10 y Python 3.12.

El flujo automatizado también ejecuta el script de demostración del pipeline.

El estado de las ejecuciones se puede consultar en la pestaña **Actions** del repositorio.

---

## 13. Estructura del proyecto

La organización principal de carpetas y módulos es la siguiente:

    asistente-academico-linguistica/
    ├── main.py
    ├── README.md
    ├── requirements.txt
    ├── .github/
    │   └── workflows/
    │       └── tests.yml
    ├── docs/
    │   ├── arquitectura.md
    │   ├── automatas.md
    │   ├── especificacion_lexica.md
    │   ├── especificacion_sintactica.md
    │   ├── especificacion_semantica.md
    │   └── pruebas_y_trazabilidad.md
    ├── ejemplos/
    │   ├── entrada_valida.txt
    │   ├── entrada_invalida.txt
    │   ├── entrada_avanzada.txt
    │   ├── entrada_multilinea.txt
    │   ├── sintaxis_valida.txt
    │   ├── sintaxis_invalida.txt
    │   ├── integracion_valida.txt
    │   └── integracion_semantica_invalida.txt
    ├── scripts/
    │   └── demo_integracion.py
    ├── src/
    │   ├── analizadores/
    │   │   ├── analizador_lexico.py
    │   │   ├── analizador_sintactico.py
    │   │   ├── analizador_semantico.py
    │   │   └── reconocedores.py
    │   ├── core/
    │   │   ├── lector_texto.py
    │   │   └── exportador.py
    │   ├── gui/
    │   │   ├── aplicacion.py
    │   │   └── visualizador_automatas.py
    │   ├── modelos/
    │   │   ├── automata.py
    │   │   ├── diagnostico.py
    │   │   ├── resultado.py
    │   │   ├── semantica.py
    │   │   ├── sintaxis.py
    │   │   └── token.py
    │   ├── cli.py
    │   ├── cli_integrado.py
    │   └── cli_sintactico.py
    └── tests/
        ├── test_base.py
        ├── test_exportador.py
        ├── test_lexer.py
        ├── test_parser.py
        ├── test_semantico.py
        └── test_integracion.py

### Responsabilidad de los módulos principales

- **analizador_lexico.py:** reconocimiento de tokens y diagnósticos léxicos.
- **reconocedores.py:** construcción de los AFD empleados por el lexer.
- **analizador_sintactico.py:** parser LL(1), validación gramatical y construcción de árboles.
- **analizador_semantico.py:** reglas del dominio, tabla de símbolos y diagnósticos semánticos.
- **modelos/semantica.py:** estructuras de símbolos y resultados semánticos.
- **cli.py:** punto de entrada y registro de los subcomandos.
- **cli_integrado.py:** reporte de las tres fases.
- **cli_sintactico.py:** reporte sintáctico independiente.
- **scripts/demo_integracion.py:** demostración automatizada de los casos de prueba.

---

## 14. Documentación técnica complementaria

Este README funciona como guía de entrada y de ejecución. Las especificaciones detalladas se encuentran en la carpeta docs:

| Documento | Contenido |
|---|---|
| docs/arquitectura.md | Diagrama de componentes, flujo de datos y responsabilidades. |
| docs/automatas.md | Modelo de los autómatas y sus transiciones. |
| docs/especificacion_lexica.md | Categorías de tokens, caracteres, cadenas y recuperación léxica. |
| docs/especificacion_sintactica.md | Gramática libre de contexto, parser LL(1) y manejo de errores. |
| docs/especificacion_semantica.md | Reglas semánticas, tipos, tabla de símbolos y diagnósticos SEM. |
| docs/pruebas_y_trazabilidad.md | Cobertura, archivos de prueba y relación entre requisitos y pruebas. |

Se recomienda revisar primero este README y después consultar la especificación de la fase que se desee estudiar.

---

## 15. Diagnósticos y códigos de salida

### Códigos léxicos

| Código | Descripción |
|---|---|
| LEX001 | Símbolo no reconocido. |
| LEX002 | Cadena sin comilla de cierre. |
| LEX003 | Número decimal incompleto. |
| LEX004 | Secuencia de escape no admitida. |

### Códigos sintácticos

| Código | Descripción |
|---|---|
| SYN001 | Token inesperado frente a la regla actual. |
| SYN002 | La sentencia terminó antes de completar la regla. |
| SYN003 | Sobran tokens después de una sentencia completa. |
| SYN004 | Acción no admitida por la gramática. |

### Códigos semánticos

Los códigos SEM001 a SEM006 se describen en la sección [Reglas del analizador semántico](#8-reglas-del-analizador-semántico). SEM004 es una advertencia; los demás códigos semánticos representan errores.

### Códigos de salida

| Código | Significado |
|---|---|
| 0 | Análisis correcto según las fases ejecutadas. |
| 1 | Se detectaron errores léxicos, sintácticos o semánticos. |
| 2 | Error al leer el archivo, guardar el reporte o procesar argumentos/entrada. |
| 3 | No se pudo iniciar la interfaz gráfica porque Tkinter no está disponible. |

Un código 1 no significa que el programa haya fallado: significa que terminó el análisis y encontró errores en la entrada. En el pipeline integrado, una advertencia SEM004 por sí sola no cambia el resultado a inválido.

---

## 16. Limitaciones conocidas

- El lenguaje es un subconjunto controlado de comandos académicos; no es un intérprete general del español.
- El parser procesa un comando por línea.
- La tabla de símbolos se construye en memoria para el documento actual y no persiste entre ejecuciones.
- Las referencias semánticas se comparan con las declaraciones encontradas en el mismo documento; no existe conexión con una base de datos institucional.
- El sistema valida y reporta instrucciones, pero no ejecuta operaciones académicas reales.
- La interfaz gráfica actual presenta el análisis léxico; el pipeline completo de las tres fases se ejecuta por consola.
- Los árboles sintácticos se muestran en el reporte de consola y pueden guardarse dentro del archivo TXT generado.

Estas limitaciones delimitan el alcance actual y permiten identificar las posibles extensiones del proyecto.

---

## 17. Solución de problemas

**El comando python no se reconoce en Windows.**  
Pruebe utilizando py en lugar de python. Si tampoco está disponible, revise la instalación de Python y la opción para agregarlo al PATH.

**El programa indica que no encuentra un archivo.**  
Ejecute los comandos desde la carpeta raíz del proyecto, donde se encuentra main.py. Compruebe que la ruta del archivo de ejemplo esté escrita correctamente.

**El comando termina con código 1.**  
Es el resultado esperado cuando el archivo contiene errores de análisis. Revise los diagnósticos LEX, SYN o SEM que aparecen en el reporte.

**Aparece un error relacionado con tkinter.**  
Instale Tkinter mediante el gestor de paquetes de su sistema. Los comandos de consola seguirán disponibles.

**Los caracteres acentuados se muestran incorrectamente.**  
Guarde el archivo de entrada con codificación UTF-8 y utilice una terminal compatible con Unicode.

**No se genera un árbol sintáctico para una línea.**  
Compruebe que el comando cumpla la gramática y que no tenga errores léxicos. El parser construye árboles para las sentencias aceptadas.

---

## Repositorio

Código fuente, documentación, ejemplos, pruebas y flujo de integración continua:

https://github.com/ManuFortnite2007/asistente-academico-linguistica

**Rama principal de entrega:** main  
**Rama de integración de la Fase 4:** feat/semantic-fase4-integrado
