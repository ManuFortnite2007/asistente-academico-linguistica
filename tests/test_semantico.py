import unittest

from src.analizadores.analizador_sintactico import AnalizadorSintactico
from src.analizadores.analizador_semantico import AnalizadorSemantico


class TestAnalizadorSemantico(unittest.TestCase):
    def setUp(self):
        self.lexer_parser = AnalizadorSintactico()
        self.semantico = AnalizadorSemantico()

    def analizar(self, texto):
        lexico, sintaxis = self.lexer_parser.analizar_texto(texto)
        return lexico, sintaxis, self.semantico.analizar(sintaxis)

    def test_calificacion_dentro_de_rango(self):
        _, sintaxis, resultado = self.analizar("agregar calificacion 95.5")
        self.assertTrue(sintaxis.exitoso)
        self.assertTrue(resultado.exitoso)
        self.assertFalse(resultado.diagnosticos)

    def test_calificacion_mayor_a_cien(self):
        _, _, resultado = self.analizar("agregar calificacion 100.1")
        self.assertEqual([d.codigo for d in resultado.errores], ["SEM001"])

    def test_calificacion_negativa_no_pasa_gramatica(self):
        _, sintaxis, resultado = self.analizar("agregar calificacion -5")
        self.assertFalse(sintaxis.exitoso)
        self.assertEqual(len(resultado.simbolos), 0)

    def test_registro_crea_simbolo(self):
        _, _, resultado = self.analizar('agregar tarea "Entregar proyecto"')
        self.assertTrue(resultado.exitoso)
        self.assertEqual(len(resultado.simbolos), 1)
        self.assertEqual(resultado.simbolos[0].categoria, "tarea")
        self.assertEqual(resultado.simbolos[0].nombre, "Entregar proyecto")

    def test_detecta_entidad_duplicada_sin_distinguir_acentos(self):
        _, _, resultado = self.analizar(
            'agregar materia "Matemáticas"\nagregar materia "matematicas"'
        )
        self.assertEqual([d.codigo for d in resultado.errores], ["SEM002"])

    def test_filtro_incompatible(self):
        _, _, resultado = self.analizar("mostrar materias pendientes")
        self.assertEqual([d.codigo for d in resultado.errores], ["SEM003"])

    def test_consulta_referencia_declarada(self):
        _, _, resultado = self.analizar(
            'agregar materia "Redes"\nconsultar horario de "Redes"'
        )
        self.assertTrue(resultado.exitoso)
        self.assertFalse(resultado.advertencias)

    def test_consulta_referencia_no_declarada_advierte(self):
        _, _, resultado = self.analizar(
            'agregar materia "Redes"\nconsultar horario de "Matemáticas"'
        )
        self.assertEqual([d.codigo for d in resultado.advertencias], ["SEM004"])

    def test_lista_rechaza_identificador_repetido(self):
        _, _, resultado = self.analizar("mostrar tareas [1, 1]")
        self.assertEqual([d.codigo for d in resultado.errores], ["SEM006"])

    def test_nombre_vacio_se_rechaza(self):
        _, _, resultado = self.analizar('agregar tarea ""')
        self.assertEqual([d.codigo for d in resultado.errores], ["SEM005"])

    def test_lista_rechaza_identificador_no_positivo(self):
        _, _, resultado = self.analizar("mostrar tareas [0, 2]")
        self.assertEqual([d.codigo for d in resultado.errores], ["SEM006"])

    def test_busqueda_no_exige_existencia_previa(self):
        _, _, resultado = self.analizar('buscar tarea "Pendiente por registrar"')
        self.assertTrue(resultado.exitoso)


if __name__ == "__main__":
    unittest.main()
