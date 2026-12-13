"""
Marcador (capa 3: lógica del dominio).

Lleva la cuenta de victorias, derrotas y empates mientras el programa
está abierto. Corresponde al caso de uso CU08 "Actualizar marcador".

Unidad 4 · Programación funcional:
En lugar de tres contadores que se modifican, el marcador guarda el
HISTORIAL de resultados (una lista). Los totales y porcentajes se
calculan con funciones puras usando filter, map, lambda y sum.
"""
from modelos import Resultado


def contar(historial, resultado_buscado):
    """Función pura: cuenta cuántas veces aparece un resultado en el historial."""
    return len(list(filter(lambda r: r == resultado_buscado, historial)))


def porcentaje(parte, total):
    """Función pura: porcentaje redondeado a un decimal (0 si no hay rondas)."""
    return round(parte * 100 / total, 1) if total > 0 else 0.0


def racha_actual(historial):
    """
    Función pura: cuántas victorias seguidas lleva el usuario al final del historial.
    Recorre la lista al revés y se detiene en el primer resultado que no sea victoria.
    """
    racha = 0
    for r in reversed(historial):
        if r != Resultado.GANA_USUARIO:
            break
        racha += 1
    return racha


class Marcador:
    """Guarda el historial de rondas y calcula el marcador a partir de él."""

    def __init__(self):
        self.historial = []          # lista de Resultado, en el orden en que se jugaron

    def registrar(self, resultado):
        """Agrega el resultado de una ronda al historial."""
        self.historial.append(resultado)

    @property
    def victorias(self):
        return contar(self.historial, Resultado.GANA_USUARIO)

    @property
    def derrotas(self):
        return contar(self.historial, Resultado.GANA_PC)

    @property
    def empates(self):
        return contar(self.historial, Resultado.EMPATE)

    def total_rondas(self):
        return len(self.historial)

    def resumen(self):
        """
        Devuelve un diccionario con totales y porcentajes.
        Usa map + lambda para calcular los tres porcentajes de una vez.
        """
        total = self.total_rondas()
        totales = [self.victorias, self.derrotas, self.empates]
        porcentajes = list(map(lambda n: porcentaje(n, total), totales))
        return {
            "victorias": (totales[0], porcentajes[0]),
            "derrotas": (totales[1], porcentajes[1]),
            "empates": (totales[2], porcentajes[2]),
            "racha": racha_actual(self.historial),
            "total": total,
        }
