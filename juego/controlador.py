"""
ControladorJuego (capa 2: control).

Coordina los pasos de una ronda (caso de uso CU01 "Jugar ronda").
No imprime nada en pantalla ni contiene las reglas: solo llama, en orden,
a los componentes de la capa de lógica.
"""
from juego.computadora import JugadorComputadora
from juego.marcador import Marcador
from juego.reglas import MotorReglas
from modelos import ResultadoRonda


class ControladorJuego:
    """Une las reglas, el oponente y el marcador."""

    def __init__(self):
        self.reglas = MotorReglas()
        self.computadora = JugadorComputadora()
        self.marcador = Marcador()

    def jugar_ronda(self, jugada_usuario):
        """
        Ejecuta una ronda completa y devuelve un ResultadoRonda.

        Pasos (igual que en el diagrama de secuencia):
        1. El computador elige su jugada.
        2. El motor de reglas decide el resultado.
        3. El marcador registra el resultado.
        """
        jugada_pc = self.computadora.elegir_jugada()
        resultado = self.reglas.determinar_ganador(jugada_usuario, jugada_pc)
        self.marcador.registrar(resultado)
        return ResultadoRonda(jugada_usuario, jugada_pc, resultado)

    def obtener_marcador(self):
        """Devuelve el marcador para que la interfaz lo muestre."""
        return self.marcador
