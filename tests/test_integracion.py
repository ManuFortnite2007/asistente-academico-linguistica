import unittest

from src.cli_integrado import generar_reporte


class TestPipelineIntegrado(unittest.TestCase):
    def test_pipeline_valido_incluye_tres_fases(self):
        texto = (
            'agregar tarea "Entregar proyecto"\n'
            'agregar materia "Lingüística computacional"\n'
            'agregar calificacion 95.5\n'
            'mostrar tareas pendientes\n'
            'consultar materia de "Lingüística computacional"\n'
            'buscar tarea "Entregar proyecto"'
        )
        reporte, correcto = generar_reporte(texto)
        self.assertTrue(correcto)
        self.assertIn("ANÁLISIS LÉXICO", reporte)
        self.assertIn("ANÁLISIS SINTÁCTICO", reporte)
        self.assertIn("ANÁLISIS SEMÁNTICO", reporte)
        self.assertIn("Tabla de símbolos", reporte)
        self.assertIn("RESULTADO FINAL: ACEPTADO", reporte)

    def test_pipeline_reporta_error_semantico(self):
        reporte, correcto = generar_reporte(
            'agregar calificacion 120\nmostrar materias pendientes'
        )
        self.assertFalse(correcto)
        self.assertIn("SEM001", reporte)
        self.assertIn("SEM003", reporte)
        self.assertIn("RESULTADO FINAL: REVISAR ERRORES", reporte)

    def test_pipeline_muestra_error_sintactico(self):
        reporte, correcto = generar_reporte("mostrar pendientes")
        self.assertFalse(correcto)
        self.assertIn("SYN001", reporte)

    def test_pipeline_muestra_error_lexico(self):
        reporte, correcto = generar_reporte("mostrar @ tareas")
        self.assertFalse(correcto)
        self.assertIn("LEX001", reporte)


if __name__ == "__main__":
    unittest.main()
