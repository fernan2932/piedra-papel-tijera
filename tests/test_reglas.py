"""
Pruebas automáticas de las reglas y del marcador.
Ejecutar con:  python -m unittest
"""
import unittest

from juego.marcador import Marcador
from juego.reglas import MotorReglas
from modelos import Jugada, Resultado

P, A, T = Jugada.PIEDRA, Jugada.PAPEL, Jugada.TIJERA
E, U, C = Resultado.EMPATE, Resultado.GANA_USUARIO, Resultado.GANA_PC


class TestReglas(unittest.TestCase):
    def test_matriz_completa(self):
        """Revisa las 9 combinaciones de la matriz de resultados."""
        esperado = {
            (P, P): E, (P, A): C, (P, T): U,
            (A, P): U, (A, A): E, (A, T): C,
            (T, P): C, (T, A): U, (T, T): E,
        }
        motor = MotorReglas()
        for (usuario, pc), resultado in esperado.items():
            with self.subTest(usuario=usuario, pc=pc):
                self.assertEqual(motor.determinar_ganador(usuario, pc), resultado)


class TestMarcador(unittest.TestCase):
    def test_registrar(self):
        m = Marcador()
        for r in (U, U, C, E):
            m.registrar(r)
        self.assertEqual((m.victorias, m.derrotas, m.empates), (2, 1, 1))
        self.assertEqual(m.total_rondas(), 4)

    def test_resumen_y_racha(self):
        m = Marcador()
        for r in (C, U, U, U):
            m.registrar(r)
        resumen = m.resumen()
        self.assertEqual(resumen["victorias"], (3, 75.0))
        self.assertEqual(resumen["racha"], 3)

    def test_marcador_vacio(self):
        self.assertEqual(Marcador().resumen()["victorias"], (0, 0.0))


if __name__ == "__main__":
    unittest.main()
