"""Modelos inmutables para símbolos y diagnósticos semánticos."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Simbolo:
    """Entidad académica declarada durante el análisis del documento."""
    categoria: str
    nombre: str
    normalizado: str
    tipo_dato: str
    linea: int
    columna: int


@dataclass(frozen=True)
class DiagnosticoSemantico:
    codigo: str
    severidad: str
    descripcion: str
    linea: int
    columna: int
    lexema: str = ""

    def __str__(self) -> str:
        ubicacion = f"línea {self.linea}, columna {self.columna}"
        detalle = f" [{self.lexema!r}]" if self.lexema else ""
        return f"{self.severidad} {self.codigo} ({ubicacion}): {self.descripcion}{detalle}"


@dataclass(frozen=True)
class ResultadoSemantico:
    diagnosticos: tuple[DiagnosticoSemantico, ...]
    simbolos: tuple[Simbolo, ...]

    @property
    def errores(self) -> tuple[DiagnosticoSemantico, ...]:
        return tuple(d for d in self.diagnosticos if d.severidad == "ERROR")

    @property
    def advertencias(self) -> tuple[DiagnosticoSemantico, ...]:
        return tuple(d for d in self.diagnosticos if d.severidad == "ADVERTENCIA")

    @property
    def exitoso(self) -> bool:
        return not self.errores

    def resumen(self) -> dict[str, int | bool]:
        return {
            "simbolos": len(self.simbolos),
            "errores": len(self.errores),
            "advertencias": len(self.advertencias),
            "exitoso": self.exitoso,
        }
