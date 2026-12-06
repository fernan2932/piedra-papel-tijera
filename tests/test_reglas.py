"""
Pruebas automáticas de las reglas y del marcador.
Ejecutar con:  python -m unittest
"""
import unittest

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


if __name__ == "__main__":
    unittest.main()
