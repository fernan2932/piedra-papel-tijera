"""
MotorReglas (capa 3: lógica del dominio).

Decide quién gana una ronda. Corresponde al caso de uso
CU07 "Determinar ganador de la ronda".
"""
from modelos import Jugada, Resultado

# Diccionario de reglas: cada jugada (clave) vence a la jugada del valor.
# Tener las reglas en un solo lugar permite agregar jugadas nuevas
# (por ejemplo, "lagarto" y "Spock") sin reescribir los condicionales.
VENCE_A = {
    Jugada.PIEDRA: Jugada.TIJERA,   # la piedra rompe la tijera
    Jugada.TIJERA: Jugada.PAPEL,    # la tijera corta el papel
    Jugada.PAPEL: Jugada.PIEDRA,    # el papel envuelve la piedra
}

# Frases para explicar el resultado al usuario.
EXPLICACION = {
    Jugada.PIEDRA: "La piedra rompe la tijera",
    Jugada.TIJERA: "La tijera corta el papel",
    Jugada.PAPEL: "El papel envuelve la piedra",
}


class MotorReglas:
    """Aplica las reglas del juego a dos jugadas."""

    def determinar_ganador(self, jugada_usuario, jugada_pc):
        """
        Compara las dos jugadas y devuelve un Resultado.

        Sigue las mismas decisiones del diagrama de flujo:
        1. ¿Las jugadas son iguales?           -> empate
        2. ¿La del usuario vence a la del PC?  -> gana el usuario
        3. En cualquier otro caso              -> gana el PC
        """
        if jugada_usuario == jugada_pc:
            return Resultado.EMPATE
        elif VENCE_A[jugada_usuario] == jugada_pc:
            return Resultado.GANA_USUARIO
        else:
            return Resultado.GANA_PC

    def explicar(self, jugada_usuario, jugada_pc):
        """Devuelve la frase que explica por qué ganó una jugada."""
        if jugada_usuario == jugada_pc:
            return "Ambos eligieron lo mismo"
        if VENCE_A[jugada_usuario] == jugada_pc:
            return EXPLICACION[jugada_usuario]
        return EXPLICACION[jugada_pc]
