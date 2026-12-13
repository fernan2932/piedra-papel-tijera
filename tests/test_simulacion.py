"""
Prueba estadística: si la computadora elige al azar y las reglas son justas,
tras muchas rondas cada resultado debe salir cerca de 1/3 de las veces.
Ejecutar con:  python -m unittest -v
"""
import random
import unittest

from juego.controlador import ControladorJuego
from modelos import Jugada

RONDAS = 30000


class TestSimulacion(unittest.TestCase):
    def test_resultados_cerca_de_un_tercio(self):
        random.seed(2026)                       # semilla fija: resultado repetible
        controlador = ControladorJuego()
        jugadas = list(Jugada)
        for _ in range(RONDAS):                 # simula un usuario que juega al azar
            controlador.jugar_ronda(random.choice(jugadas))
        r = controlador.obtener_marcador().resumen()
        for clave in ("victorias", "derrotas", "empates"):
            with self.subTest(resultado=clave):
                self.assertAlmostEqual(r[clave][1], 33.3, delta=2.0)

    def test_usuario_que_siempre_elige_piedra(self):
        """Aunque el usuario repita siempre la misma jugada, el PC no la aprovecha."""
        random.seed(7)
        controlador = ControladorJuego()
        for _ in range(RONDAS):
            controlador.jugar_ronda(Jugada.PIEDRA)
        r = controlador.obtener_marcador().resumen()
        self.assertAlmostEqual(r["victorias"][1], 33.3, delta=2.0)


if __name__ == "__main__":
    unittest.main()
