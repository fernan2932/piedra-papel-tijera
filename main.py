"""
Piedra, Papel o Tijera — AVANCE INICIAL (Paso 1).

Ya funcionan:
  - modelos.py            -> tipos de datos (Jugada, Resultado)
  - juego/reglas.py       -> decide quién gana
  - juego/computadora.py  -> jugada aleatoria del PC

Pendiente para el Paso 2:
  - juego/marcador.py     -> contar victorias, derrotas y empates
  - juego/controlador.py  -> coordinar la ronda
  - ui/consola.py         -> menú principal con bucle y validación completa

Ejecutar con:  python main.py
"""
from juego.computadora import JugadorComputadora
from juego.reglas import MotorReglas
from modelos import Jugada, Resultado


def main():
    # Prototipo: una sola ronda, sin menú ni marcador todavía.
    texto = input("Elige piedra, papel o tijera: ").strip().lower()

    # Validación básica (en el Paso 2 se repetirá con un bucle while).
    opciones = {"piedra": Jugada.PIEDRA, "papel": Jugada.PAPEL, "tijera": Jugada.TIJERA}
    if texto not in opciones:
        print("Opción no válida.")
        return

    jugada_usuario = opciones[texto]
    jugada_pc = JugadorComputadora().elegir_jugada()
    resultado = MotorReglas().determinar_ganador(jugada_usuario, jugada_pc)

    print(f"La computadora eligió: {jugada_pc.value}")
    if resultado == Resultado.GANA_USUARIO:
        print("¡Ganaste!")
    elif resultado == Resultado.GANA_PC:
        print("Gana la computadora.")
    else:
        print("¡Empate!")


if __name__ == "__main__":
    main()
