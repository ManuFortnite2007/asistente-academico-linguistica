"""Analizador semántico para el lenguaje académico controlado.

Recibe árboles sintácticos ya construidos por el parser. Mantiene una tabla
de símbolos local al documento y valida tipos, rangos, filtros y referencias.
No ejecuta acciones ni requiere bibliotecas externas.
"""
from __future__ import annotations

import unicodedata

from src.modelos.semantica import (
    DiagnosticoSemantico,
    ResultadoSemantico,
    Simbolo,
)


FILTROS_POR_OBJETO = {
    "tareas": frozenset({"pendientes", "completadas", "proximos"}),
    "proyectos": frozenset({"pendientes", "completadas", "proximos"}),
    "examenes": frozenset({"pendientes", "completadas", "proximos"}),
    "recordatorios": frozenset({"pendientes", "completadas", "proximos"}),
    "horarios": frozenset({"proximos"}),
}
OBJETOS_LISTABLES = frozenset({
    "tareas", "materias", "examenes", "proyectos", "recordatorios",
    "calificaciones",
})
CATEGORIA_REFERENCIA = {
    "horario": "materia",
    "horarios": "materia",
    "materia": "materia",
    "materias": "materia",
    "tarea": "tarea",
    "tareas": "tarea",
    "examen": "examen",
    "examenes": "examen",
    "calificacion": "calificacion",
    "calificaciones": "calificacion",
}


def _normalizar(texto: str) -> str:
    descompuesto = unicodedata.normalize("NFD", texto.casefold())
    return "".join(c for c in descompuesto if unicodedata.category(c) != "Mn")


def _terminales(nodo):
    """Devuelve los nodos terminales del subárbol, en orden de lectura."""
    if nodo is None:
        return []
    if getattr(nodo, "token", None) is not None:
        return [nodo]
    resultado = []
    for hijo in getattr(nodo, "hijos", ()):
        resultado.extend(_terminales(hijo))
    return resultado


def _buscar(nodo, simbolo: str):
    if nodo is None:
        return None
    if getattr(nodo, "simbolo", None) == simbolo:
        return nodo
    for hijo in getattr(nodo, "hijos", ()):
        encontrado = _buscar(hijo, simbolo)
        if encontrado is not None:
            return encontrado
    return None


def _texto_token(token) -> str:
    """Retira comillas exteriores sin interpretar escapes del usuario."""
    if token.tipo.name == "CADENA" and len(token.lexema) >= 2:
        return token.lexema[1:-1]
    return token.lexema


class AnalizadorSemantico:
    """Valida la coherencia académica de los comandos aceptados por el parser.

    SEM001: calificación fuera del intervalo 0..100.
    SEM002: declaración duplicada de una entidad en el mismo documento.
    SEM003: filtro incompatible con el objeto consultado.
    SEM004: referencia no encontrada en una categoría declarada (advertencia).
    SEM005: nombre académico vacío.
    SEM006: identificador de lista no positivo o repetido.
    """

    def analizar(self, estructura) -> ResultadoSemantico:
        comandos = getattr(estructura, "comandos", ())
        diagnosticos = []
        simbolos = []
        indice_simbolos = {}

        for comando in comandos:
            contenedor = _buscar(comando.arbol, "Comando")
            if contenedor is None or not contenedor.hijos:
                continue
            produccion = contenedor.hijos[0]
            if produccion.simbolo == "Agregar":
                self._analizar_agregar(produccion, diagnosticos, simbolos, indice_simbolos)
            elif produccion.simbolo == "Mostrar":
                self._analizar_mostrar(produccion, diagnosticos)
            elif produccion.simbolo == "Consultar":
                self._analizar_consultar(
                    produccion, comando.linea, diagnosticos, indice_simbolos
                )
            elif produccion.simbolo == "Buscar":
                self._analizar_nombre_en(produccion, diagnosticos)

        return ResultadoSemantico(tuple(diagnosticos), tuple(simbolos))

    def _diagnostico(self, salida, codigo, severidad, descripcion, token=None):
        salida.append(DiagnosticoSemantico(
            codigo=codigo,
            severidad=severidad,
            descripcion=descripcion,
            linea=getattr(token, "linea", 1),
            columna=getattr(token, "columna", 1),
            lexema=getattr(token, "lexema", ""),
        ))

    def _analizar_agregar(self, nodo, salida, simbolos, indice):
        carga = _buscar(nodo, "Carga")
        terminales = _terminales(carga)
        if len(terminales) < 2:
            return

        primero = terminales[0].token
        palabra = primero.normalizado or _normalizar(primero.lexema)

        if palabra == "calificacion":
            numero = terminales[-1].token
            try:
                valor = float(numero.lexema)
            except (TypeError, ValueError):
                self._diagnostico(
                    salida, "SEM001", "ERROR",
                    "La calificación debe ser un valor numérico entre 0 y 100.", numero,
                )
                return
            if not 0 <= valor <= 100:
                self._diagnostico(
                    salida, "SEM001", "ERROR",
                    "La calificación está fuera del intervalo permitido (0 a 100).", numero,
                )
            return

        nombre_token = terminales[-1].token
        nombre = _texto_token(nombre_token).strip()
        normalizado = _normalizar(nombre)
        categoria = palabra

        if not normalizado:
            self._diagnostico(
                salida, "SEM005", "ERROR",
                "No se puede registrar una entidad académica con nombre vacío.", nombre_token,
            )
            return

        clave = (categoria, normalizado)
        if clave in indice:
            self._diagnostico(
                salida, "SEM002", "ERROR",
                f"La entidad '{nombre}' ya fue declarada como {categoria} en este documento.",
                nombre_token,
            )
            return

        simbolo = Simbolo(
            categoria=categoria,
            nombre=nombre,
            normalizado=normalizado,
            tipo_dato="ENTIDAD_ACADEMICA",
            linea=nombre_token.linea,
            columna=nombre_token.columna,
        )
        indice[clave] = simbolo
        simbolos.append(simbolo)

    def _analizar_mostrar(self, nodo, salida):
        objeto_nodos = _terminales(_buscar(nodo, "ObjVisual"))
        filtro = _buscar(nodo, "Filtro")
        if not objeto_nodos or filtro is None:
            return
        objeto_token = objeto_nodos[0].token
        objeto = objeto_token.normalizado or _normalizar(objeto_token.lexema)
        filtro_terminales = _terminales(filtro)

        if not filtro_terminales or filtro_terminales[0].simbolo == "ε":
            return

        lista = _buscar(filtro, "Lista")
        if lista is not None:
            if objeto not in OBJETOS_LISTABLES:
                self._diagnostico(
                    salida, "SEM003", "ERROR",
                    f"No es coherente filtrar '{objeto}' mediante una lista de identificadores.",
                    objeto_token,
                )
                return
            self._validar_lista(lista, salida)
            return

        filtro_token = filtro_terminales[0].token
        valor_filtro = filtro_token.normalizado or _normalizar(filtro_token.lexema)
        permitidos = FILTROS_POR_OBJETO.get(objeto, frozenset())
        if valor_filtro not in permitidos:
            opciones = ", ".join(sorted(permitidos)) if permitidos else "ninguno"
            self._diagnostico(
                salida, "SEM003", "ERROR",
                f"El filtro '{valor_filtro}' no corresponde al objeto '{objeto}'. "
                f"Filtros permitidos: {opciones}.",
                filtro_token,
            )

    def _validar_lista(self, lista, salida):
        vistos = set()
        for terminal in _terminales(lista):
            token = terminal.token
            if token.tipo.name not in {"NUMERO_ENTERO", "NUMERO_DECIMAL"}:
                continue
            try:
                valor = float(token.lexema)
            except ValueError:
                continue
            if valor <= 0 or valor in vistos:
                motivo = "no puede ser cero o negativo" if valor <= 0 else "está repetido"
                self._diagnostico(
                    salida, "SEM006", "ERROR",
                    f"El identificador '{token.lexema}' {motivo} dentro de la lista.",
                    token,
                )
            vistos.add(valor)

    def _analizar_consultar(self, nodo, linea, salida, indice):
        objeto_nodos = _terminales(_buscar(nodo, "ObjConsulta"))
        referencia = _buscar(nodo, "RefOpt")
        nombre_nodos = _terminales(_buscar(referencia, "Nombre"))
        if not objeto_nodos or not nombre_nodos:
            return

        objeto_token = objeto_nodos[0].token
        objeto = objeto_token.normalizado or _normalizar(objeto_token.lexema)
        categoria = CATEGORIA_REFERENCIA.get(objeto)
        nombre_token = nombre_nodos[-1].token
        nombre = _normalizar(_texto_token(nombre_token).strip())
        if not categoria or not nombre:
            if not nombre:
                self._diagnostico(
                    salida, "SEM005", "ERROR",
                    "La referencia de consulta no puede estar vacía.", nombre_token,
                )
            return

        declarados = [s for (cat, _), s in indice.items() if cat == categoria]
        # No hay base de datos externa: solo se comprueban referencias cuando
        # el documento ya declaró entidades de esa categoría.
        if declarados and (categoria, nombre) not in indice:
            self._diagnostico(
                salida, "SEM004", "ADVERTENCIA",
                f"No se encontró '{_texto_token(nombre_token)}' entre las entidades "
                f"{categoria} declaradas en este documento. La consulta no se ejecutó.",
                nombre_token,
            )

    def _analizar_nombre_en(self, nodo, salida):
        terminales = _terminales(_buscar(nodo, "Nombre"))
        if terminales:
            token = terminales[-1].token
            if not _normalizar(_texto_token(token).strip()):
                self._diagnostico(
                    salida, "SEM005", "ERROR",
                    "El criterio de búsqueda no puede estar vacío.", token,
                )
