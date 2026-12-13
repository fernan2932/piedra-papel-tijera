# Piedra, Papel o Tijera

**Proyecto integrador:** El impacto de las nuevas tecnologías en la sociedad: desarrollo y proyección de soluciones informáticas

| | |
|---|---|
| **Integrantes** | Enrique Espinel |
| **Carrera** | Ingeniería en Software |
| **Asignatura** | Lógica de programación |
| **Docente** | Liliam Aman |
| **Fecha** | Diciembre de 2026 |
| **Lenguaje** | Python 3.9.13 (solo biblioteca estándar) |
| **Editor (IDE)** | Visual Studio Code con la extensión Python de Microsoft |

## Objetivo del sistema

Desarrollar un juego de consola de **piedra, papel o tijera** contra la computadora que resuelva, de forma **imparcial y verificable**, una tarea cotidiana: elegir al azar o decidir entre dos opciones sin favorecer a nadie. Al mismo tiempo, el proyecto aplica los contenidos de las cuatro unidades de la asignatura: análisis y diseño con diagramas, configuración del entorno y GitHub, estructuras lógicas y repetitivas, y técnicas de programación funcional.

## Descripción de funcionalidades

| Funcionalidad | Descripción |
|---|---|
| **Menú principal** | Se repite hasta que el usuario elige salir: 1. Jugar · 2. Ver reglas · 3. Ver marcador · 4. Salir |
| **Jugar una ronda** | El usuario elige piedra, papel o tijera (por número o por palabra); la computadora elige al azar con probabilidad 1/3; el programa muestra ambas jugadas, explica por qué ganó una de ellas y anuncia el resultado. |
| **Validación de entradas** | Si el usuario escribe algo no válido, el programa lo avisa y vuelve a preguntar, sin detenerse. |
| **Reglas** | Muestra las reglas del juego. |
| **Marcador con estadísticas** | Muestra victorias, derrotas y empates con su porcentaje, el total de rondas y la racha de victorias seguidas. |
| **Salida** | Muestra el marcador final y un mensaje de despedida. |

## Entorno de desarrollo

| Herramienta | Uso |
|---|---|
| **Python 3.9.13** | Lenguaje del programa. Funciona con Python 3.8 o superior y no necesita instalar paquetes adicionales. |
| **Visual Studio Code** | Editor de código, con la extensión **Python** de Microsoft y la terminal integrada para ejecutar el programa y las pruebas. |
| **Git y GitHub** | Control de versiones y publicación del repositorio. |
| **Raptor** | Diagrama de flujo ejecutable del programa. |

## Cómo ejecutarlo

```bash
python main.py
```

Pruebas automáticas (las 9 combinaciones de la matriz de resultados, el marcador y una simulación de 30 000 rondas):

```bash
python -m unittest -v
```

## Estructura del proyecto (arquitectura en capas)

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
│   └── marcador.py         # Capa 3 · Lógica: historial y estadísticas (programación funcional)
├── tests/
│   ├── test_reglas.py      # Matriz de resultados y marcador
│   └── test_simulacion.py  # 30 000 rondas: cada resultado ≈ 33 %
└── docs/
    └── diagramas/          # Flujo, Raptor, casos de uso, arquitectura y secuencia
```

## Limitaciones

| Limitación | Detalle |
|---|---|
| **Azar pseudoaleatorio** | El módulo `random` usa un algoritmo determinista (Mersenne Twister). Es suficiente para un juego, pero no sirve para usos de seguridad; para eso existe el módulo `secrets`. |
| **Sin memoria entre sesiones** | El historial y el marcador se guardan en memoria y se pierden al cerrar el programa. |
| **Solo consola** | No tiene interfaz gráfica; se juega escribiendo en la terminal. |
| **Un jugador y una ronda por juego** | No hay modo de dos jugadores, juego en red ni partidas «al mejor de N». |
| **Oponente no adaptativo** | La computadora elige siempre al azar y no aprende de los patrones del jugador: es justa, pero poco desafiante. |

**Mejoras posibles:** interfaz gráfica o versión web/móvil reutilizando las capas de lógica y modelo, guardar el historial en un archivo, y un modo opcional de oponente que aprenda del jugador.

## Diagramas

| Diagrama | Archivo |
|---|---|
| Diagrama de flujo | [docs/diagramas/diagrama_flujo.png](docs/diagramas/diagrama_flujo.png) |
| Diagrama de flujo en Raptor | archivo `.rap` en la carpeta [docs](docs) |
| Casos de uso | [docs/diagramas/casos_de_uso.png](docs/diagramas/casos_de_uso.png) |
| Arquitectura en capas | [docs/diagramas/arquitectura.png](docs/diagramas/arquitectura.png) |
| Secuencia de una ronda | [docs/diagramas/secuencia_jugar_ronda.png](docs/diagramas/secuencia_jugar_ronda.png) |

![Diagrama de flujo](docs/diagramas/diagrama_flujo.png)

## Contenidos de la asignatura aplicados

| Unidad | Cómo se aplica en el proyecto |
|---|---|
| **1 · Análisis y diseño** | Casos de uso, diagrama de flujo, arquitectura en capas y diagrama de secuencia (`docs/diagramas`). |
| **2 · Entorno y GitHub** | Python + VS Code + Git; control de versiones en este repositorio; diagrama de flujo en Raptor. |
| **3 · Estructuras lógicas y repetitivas** | `if / elif / else` en el menú, las reglas y los mensajes; bucles `while` en el menú y en la validación; `for` en las pruebas. |
| **4 · Programación funcional** | `marcador.py` guarda un historial y calcula los totales con funciones puras, `filter`, `map` y `lambda`. |

## Relación entre el código y los casos de uso

| Caso de uso | Dónde está en el código |
|---|---|
| CU01 Jugar ronda | `InterfazConsola.jugar()` y `ControladorJuego.jugar_ronda()` |
| CU02 Ver marcador | `InterfazConsola.mostrar_marcador()` y `Marcador.resumen()` |
| CU03 Consultar reglas | `InterfazConsola.mostrar_reglas()` |
| CU04 Salir del juego | opción 4 del menú en `InterfazConsola.iniciar()` |
| CU05 Elegir jugada | `InterfazConsola.pedir_jugada()` |
| CU06 Generar jugada del computador | `JugadorComputadora.elegir_jugada()` |
| CU07 Determinar ganador | `MotorReglas.determinar_ganador()` |
| CU08 Actualizar marcador | `Marcador.registrar()` |
| CU09 Validar entrada | bucle `while` de `InterfazConsola.pedir_jugada()` |
