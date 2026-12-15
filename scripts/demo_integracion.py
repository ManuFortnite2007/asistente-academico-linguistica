"""Demostración automatizada del pipeline completo (sin dependencias externas).

Ejecutar desde la raíz del repositorio:
    python scripts/demo_integracion.py
"""
from pathlib import Path
import subprocess
import sys


RAIZ = Path(__file__).resolve().parents[1]
CASOS = (
    ("válido", "ejemplos/integracion_valida.txt", 0),
    ("errores semánticos", "ejemplos/integracion_semantica_invalida.txt", 1),
    ("errores sintácticos", "ejemplos/sintaxis_invalida.txt", 1),
    ("errores léxicos", "ejemplos/entrada_invalida.txt", 1),
)


def main() -> int:
    fallos = 0
    for nombre, archivo, esperado in CASOS:
        print(f"\n{'=' * 18} Caso: {nombre} {'=' * 18}")
        proceso = subprocess.run(
            [sys.executable, "main.py", "integrar", archivo],
            cwd=RAIZ,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        if proceso.returncode == esperado:
            print(f"OK: código de salida {proceso.returncode} (esperado).")
        else:
            fallos += 1
            print(
                f"FALLO: código {proceso.returncode}; "
                f"se esperaba {esperado}."
            )
    print(f"\nResumen de demostración: {len(CASOS) - fallos}/{len(CASOS)} casos correctos.")
    return 0 if fallos == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
