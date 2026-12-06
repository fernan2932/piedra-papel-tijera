"""
Modelo de datos del juego (capa 4 de la arquitectura).

Aquí solo se definen los tipos de datos que comparten las demás capas.
No hay lógica del juego en este archivo.
"""
from dataclasses import dataclass
from enum import Enum


class Jugada(Enum):
    """Las tres jugadas posibles."""
    PIEDRA = "piedra"
    PAPEL = "papel"
    TIJERA = "tijera"


class Resultado(Enum):
    """Los tres resultados posibles de una ronda."""
    GANA_USUARIO = "gana_usuario"
    GANA_PC = "gana_pc"
    EMPATE = "empate"


@dataclass
class ResultadoRonda:
    """Datos de una ronda terminada. Viaja del controlador a la interfaz."""
    jugada_usuario: Jugada
    jugada_pc: Jugada
    resultado: Resultado
