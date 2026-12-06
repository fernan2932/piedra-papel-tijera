"""
JugadorComputadora (capa 3: lógica del dominio).

Elige la jugada del computador. Corresponde al caso de uso
CU06 "Generar jugada del computador".
"""
import random

from modelos import Jugada


class JugadorComputadora:
    """Oponente automático que elige al azar."""

    def elegir_jugada(self):
        """
        Devuelve una jugada al azar.

        random.choice da a cada jugada la misma probabilidad (1/3),
        por lo que el computador no favorece ninguna opción.
        """
        return random.choice(list(Jugada))
