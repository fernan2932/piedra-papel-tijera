# Piedra, Papel o Tijera

> **Estado: avance inicial (Paso 1).** Ya funcionan las reglas del juego y la jugada aleatoria de la computadora, con un prototipo de una ronda en `main.py`. Falta el menú, el marcador y el controlador (Paso 2).

Juego de consola en Python: el jugador elige **piedra, papel o tijera**, la computadora elige al azar y el programa muestra quién ganó. Cada juego es de **una sola ronda**; después se vuelve al menú, que también permite ver las reglas, ver el marcador acumulado o salir.

## Requisitos

- Python 3.8 o superior (solo usa la biblioteca estándar, no hay que instalar paquetes)

## Cómo ejecutarlo

```bash
python main.py
```

Pruebas automáticas (revisan las 9 combinaciones de la matriz de resultados):

```bash
python -m unittest -v
```

## Estructura del proyecto

```
piedra-papel-tijera/
├── main.py                 # Punto de entrada: crea los objetos y arranca el menú
├── modelos.py              # Capa 4 · Modelo: Jugada, Resultado, ResultadoRonda
├── ui/
│   └── consola.py          # Capa 1 · Presentación: menú, input() y print()
├── juego/
│   ├── controlador.py      # Capa 2 · Control: coordina cada ronda
│   ├── reglas.py           # Capa 3 · Lógica: quién gana (diccionario VENCE_A)
│   ├── computadora.py      # Capa 3 · Lógica: jugada aleatoria del PC
│   └── marcador.py         # Capa 3 · Lógica: victorias, derrotas y empates
├── tests/
│   └── test_reglas.py      # Pruebas de reglas y marcador
└── docs/
    ├── Analisis_y_diagramas.pdf
    └── diagramas/          # Flujo, casos de uso, arquitectura y secuencia
```

## Diagramas

| Diagrama | Archivo |
|---|---|
| Diagrama de flujo | [docs/diagramas/diagrama_flujo.png](docs/diagramas/diagrama_flujo.png) |
| Casos de uso | [docs/diagramas/casos_de_uso.png](docs/diagramas/casos_de_uso.png) |
| Arquitectura en capas | [docs/diagramas/arquitectura.png](docs/diagramas/arquitectura.png) |
| Secuencia de una ronda | [docs/diagramas/secuencia_jugar_ronda.png](docs/diagramas/secuencia_jugar_ronda.png) |

![Diagrama de flujo](docs/diagramas/diagrama_flujo.png)

## Relación entre el código y los diagramas

| Caso de uso | Dónde está en el código |
|---|---|
| CU01 Jugar ronda | `InterfazConsola.jugar()` y `ControladorJuego.jugar_ronda()` |
| CU02 Ver marcador | `InterfazConsola.mostrar_marcador()` |
| CU03 Consultar reglas | `InterfazConsola.mostrar_reglas()` |
| CU04 Salir del juego | opción 4 del menú en `InterfazConsola.iniciar()` |
| CU05 Elegir jugada | `InterfazConsola.pedir_jugada()` |
| CU06 Generar jugada del computador | `JugadorComputadora.elegir_jugada()` |
| CU07 Determinar ganador | `MotorReglas.determinar_ganador()` |
| CU08 Actualizar marcador | `Marcador.registrar()` |
| CU09 Validar entrada | bucle `while` de `InterfazConsola.pedir_jugada()` |

## Estructuras usadas

- **Condicionales (`if / elif / else`)**: menú principal, decisión del ganador, actualización del marcador.
- **Bucles (`while`)**: menú que se repite hasta elegir "Salir" y validación que repite la pregunta mientras la jugada no sea válida.
- **Diccionarios**: reglas (`VENCE_A`) y traducción del texto escrito a una jugada.
