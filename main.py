"""
Punto de entrada del programa Piedra, Papel o Tijera.

Crea los objetos de cada capa y arranca el menú.
Ejecutar con:  python main.py
"""
from juego.controlador import ControladorJuego
from ui.consola import InterfazConsola


def main():
    controlador = ControladorJuego()
    interfaz = InterfazConsola(controlador)
    try:
        interfaz.iniciar()
    except (KeyboardInterrupt, EOFError):
        # Si el usuario presiona Ctrl+C, se sale sin mostrar un error.
        print("\n\nJuego terminado.")


if __name__ == "__main__":
    main()
