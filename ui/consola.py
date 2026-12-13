"""
InterfazConsola (capa 1: presentación).

Es la única parte del programa que usa input() y print().
No sabe quién gana: le pide eso al ControladorJuego.
"""
from modelos import Jugada, Resultado

# Textos que el usuario puede escribir para cada jugada.
OPCIONES_JUGADA = {
    "1": Jugada.PIEDRA, "piedra": Jugada.PIEDRA,
    "2": Jugada.PAPEL, "papel": Jugada.PAPEL,
    "3": Jugada.TIJERA, "tijera": Jugada.TIJERA, "tijeras": Jugada.TIJERA,
}

NOMBRES = {
    Jugada.PIEDRA: "Piedra",
    Jugada.PAPEL: "Papel",
    Jugada.TIJERA: "Tijera",
}


class InterfazConsola:
    """Menú, lectura del teclado y mensajes en pantalla."""

    def __init__(self, controlador):
        self.controlador = controlador

    # ------------------------------------------------------------------
    # Bucle principal
    # ------------------------------------------------------------------
    def iniciar(self):
        """Muestra el menú una y otra vez hasta que el usuario elige salir."""
        print("\n=== PIEDRA, PAPEL O TIJERA ===")
        salir = False
        while not salir:                      # bucle del menú principal
            opcion = self.mostrar_menu()
            if opcion == "1":
                self.jugar()                  # CU01 Jugar ronda
            elif opcion == "2":
                self.mostrar_reglas()         # CU03 Consultar reglas
            elif opcion == "3":
                self.mostrar_marcador()       # CU02 Ver marcador
            elif opcion == "4":
                salir = True                  # CU04 Salir del juego
            else:
                print("Opción no válida. Escribe un número del 1 al 4.")
        self.despedir()

    def mostrar_menu(self):
        print("\n--- MENÚ PRINCIPAL ---")
        print("1. Jugar")
        print("2. Ver reglas")
        print("3. Ver marcador")
        print("4. Salir")
        return input("Elige una opción: ").strip()

    # ------------------------------------------------------------------
    # Una ronda
    # ------------------------------------------------------------------
    def jugar(self):
        jugada = self.pedir_jugada()
        ronda = self.controlador.jugar_ronda(jugada)
        self.mostrar_resultado(ronda)

    def pedir_jugada(self):
        """
        Pide la jugada hasta que el usuario escriba una válida
        (caso de uso CU09 "Validar entrada").
        """
        while True:                           # se repite mientras la entrada sea inválida
            print("\n¿Qué eliges?  1. Piedra   2. Papel   3. Tijera")
            texto = input("Tu jugada: ").strip().lower()
            if texto in OPCIONES_JUGADA:
                return OPCIONES_JUGADA[texto]
            print("Opción no válida. Escribe piedra, papel o tijera (o 1, 2, 3).")

    def mostrar_resultado(self, ronda):
        print(f"\nTú elegiste:            {NOMBRES[ronda.jugada_usuario]}")
        print(f"La computadora eligió:  {NOMBRES[ronda.jugada_pc]}")
        motivo = self.controlador.reglas.explicar(ronda.jugada_usuario, ronda.jugada_pc)
        if ronda.resultado == Resultado.GANA_USUARIO:
            print(f"{motivo}. ¡Ganaste!")
        elif ronda.resultado == Resultado.GANA_PC:
            print(f"{motivo}. Gana la computadora.")
        else:
            print(f"{motivo}. ¡Empate!")

    # ------------------------------------------------------------------
    # Otras opciones del menú
    # ------------------------------------------------------------------
    def mostrar_reglas(self):
        print("\n--- REGLAS ---")
        print("- La piedra rompe la tijera.")
        print("- La tijera corta el papel.")
        print("- El papel envuelve la piedra.")
        print("- Si ambos eligen lo mismo, es empate.")
        print("Cada juego es de una sola ronda.")

    def mostrar_marcador(self):
        r = self.controlador.obtener_marcador().resumen()
        print("\n--- MARCADOR ---")
        if r["total"] == 0:
            print("Todavía no has jugado ninguna ronda.")
            return
        print(f"Victorias: {r['victorias'][0]}  ({r['victorias'][1]} %)")
        print(f"Derrotas:  {r['derrotas'][0]}  ({r['derrotas'][1]} %)")
        print(f"Empates:   {r['empates'][0]}  ({r['empates'][1]} %)")
        print(f"Rondas jugadas: {r['total']}")
        if r["racha"] >= 2:
            print(f"¡Llevas {r['racha']} victorias seguidas!")

    def despedir(self):
        self.mostrar_marcador()
        print("\n¡Gracias por jugar! Hasta pronto.")
