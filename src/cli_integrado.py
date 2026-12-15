"""Salida consolidada del pipeline léxico, sintáctico y semántico."""
from src.analizadores.analizador_lexico import AnalizadorLexico
from src.analizadores.analizador_sintactico import AnalizadorSintactico
from src.analizadores.analizador_semantico import AnalizadorSemantico
from src.core.lector_texto import LectorTexto
import sys


def _tabla_tokens(tokens):
    filas = [("TIPO", "LEXEMA", "LÍNEA", "COLUMNA")]
    filas.extend(
        (t.tipo.name, t.lexema.replace("\n", "\\n"), str(t.linea), str(t.columna))
        for t in tokens
    )
    anchos = [max(len(fila[i]) for fila in filas) for i in range(4)]
    borde = "+" + "+".join("-" * (ancho + 2) for ancho in anchos) + "+"
    salida = [borde]
    for numero, fila in enumerate(filas):
        salida.append("| " + " | ".join(
            valor.ljust(anchos[i]) for i, valor in enumerate(fila)
        ) + " |")
        if numero == 0:
            salida.append(borde)
    salida.append(borde)
    return "\n".join(salida)


def generar_reporte(texto, incluir_arbol=True):
    lexico = AnalizadorLexico().analizar(texto)
    sintaxis = AnalizadorSintactico().analizar(lexico.tokens, lexico.errores)
    semantica = AnalizadorSemantico().analizar(sintaxis)

    lineas = [
        "ASISTENTE ACADÉMICO — ANÁLISIS INTEGRADO",
        "=" * 58,
        "",
        "1. ANÁLISIS LÉXICO — TOKENS",
        _tabla_tokens(lexico.tokens),
    ]
    if lexico.errores:
        lineas.append("Diagnósticos léxicos:")
        lineas.extend(f"  - {error}" for error in lexico.errores)
    else:
        lineas.append("Sin errores léxicos.")

    lineas.extend(["", "2. ANÁLISIS SINTÁCTICO — ÁRBOLES"])
    if sintaxis.comandos:
        for comando in sintaxis.comandos:
            lineas.append(f"[ACEPTADO] Línea {comando.linea}: {comando.texto}")
            if incluir_arbol:
                lineas.append(comando.arbol.arbol_texto())
            lineas.append("")
    else:
        lineas.append("No se generaron árboles: no hubo sentencias sintácticamente válidas.")
    if sintaxis.errores:
        lineas.append("Diagnósticos sintácticos:")
        lineas.extend(f"  - {error}" for error in sintaxis.errores)
    if sintaxis.lineas_omitidas:
        lineas.append(
            "Líneas omitidas por errores léxicos: "
            + ", ".join(map(str, sintaxis.lineas_omitidas))
        )

    lineas.extend(["", "3. ANÁLISIS SEMÁNTICO — VALIDACIONES"])
    if semantica.simbolos:
        lineas.append("Tabla de símbolos:")
        lineas.append("  CATEGORÍA       NOMBRE                         TIPO             POSICIÓN")
        for simbolo in semantica.simbolos:
            lineas.append(
                f"  {simbolo.categoria:<15} {simbolo.nombre[:30]:<30} "
                f"{simbolo.tipo_dato:<16} {simbolo.linea}:{simbolo.columna}"
            )
    else:
        lineas.append("Tabla de símbolos vacía: no se declararon entidades académicas.")
    if semantica.diagnosticos:
        lineas.append("Diagnósticos semánticos:")
        lineas.extend(f"  - {diagnostico}" for diagnostico in semantica.diagnosticos)
    else:
        lineas.append("Sin incoherencias semánticas detectadas.")

    lineas.extend([
        "",
        "4. RESUMEN",
        f"Tokens reconocidos: {len(lexico.tokens) - 1}",
        f"Comandos sintácticamente aceptados: {len(sintaxis.comandos)}",
        f"Errores léxicos: {len(lexico.errores)}",
        f"Errores sintácticos: {len(sintaxis.errores)}",
        f"Errores semánticos: {len(semantica.errores)}",
        f"Advertencias semánticas: {len(semantica.advertencias)}",
    ])
    correcto = (
        not lexico.errores
        and sintaxis.exitoso
        and semantica.exitoso
    )
    lineas.append("RESULTADO FINAL: " + ("ACEPTADO" if correcto else "REVISAR ERRORES"))
    return "\n".join(lineas), correcto


def ejecutar_integrado(args):
    try:
        texto = LectorTexto.desde_archivo(args.archivo).contenido
    except (OSError, UnicodeError, ValueError) as error:
        print(f"Error al leer {args.archivo}: {error}", file=sys.stderr)
        return 2

    reporte, correcto = generar_reporte(texto, incluir_arbol=not args.sin_arbol)
    print(reporte)
    if args.salida:
        try:
            args.salida.write_text(reporte + "\n", encoding="utf-8")
            print(f"\nReporte guardado en: {args.salida.resolve()}")
        except (OSError, ValueError) as error:
            print(f"Error al guardar el reporte: {error}", file=sys.stderr)
            return 2
    return 0 if correcto else 1
