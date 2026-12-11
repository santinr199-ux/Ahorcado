# Juego del Ahorcado

Versión en consola del clásico juego del ahorcado, escrita en Python. Se puede jugar solo, con una palabra elegida al azar por el programa, o con un amigo que escribe la palabra secreta.

## Datos del proyecto

| Campo | Detalle |
|---|---|
| Nombre del proyecto | Juego del Ahorcado: proyecto integrador |
| Integrantes | Santiago Nicolás Núñez Romero |
| Materia | Lógica de programación |
| Universidad | Universidad Internacional del Ecuador (UIDE) |
| Fecha | 13 de diciembre de 2026 |

## Objetivo del sistema

Desarrollar en Python un juego del ahorcado que funcione en la terminal y que permita jugar solo o con un amigo. El programa aplica lo visto en la materia (variables, condicionales, bucles, listas y funciones) y sigue un diseño hecho antes con diagramas.

## Contexto del proyecto

El proyecto se desarrolló en tres etapas:

| Etapa | Qué se hizo |
|---|---|
| Autónomo 1 | Elección del juego, análisis del problema y diagramas de casos de uso y de arquitectura. |
| Autónomo 2 | Primera versión del programa en un solo archivo (`Ahorcado_1.py`), con su diagrama de flujo. |
| Proyecto integrador | Código reorganizado con funciones y dividido en tres archivos, con los diagramas actualizados. |

## Descripción de funcionalidades

- Dos modos de juego: solo o con un amigo.
- Banco de palabras dividido en cuatro temas, más una opción para mezclar todos.
- Seis vidas y un dibujo del ahorcado que se completa con cada error.
- Validación de las opciones de los menús y de la cantidad de letras ingresadas.
- Mensaje de victoria o derrota, con la palabra revelada al final.
- Opción de volver a jugar sin cerrar el programa.

## Tecnologías

| Herramienta | Uso |
|---|---|
| Python 3 | Lenguaje del programa |
| `random` | Elegir la palabra al azar con `random.choice` |
| Visual Studio Code | Editor usado durante el desarrollo |
| Git y GitHub | Control de versiones |

El programa usa `if`, `elif`, `else`, `for`, `while`, listas y funciones, además de la librería `random`.

## Requisitos

- Python 3.8 o superior
- Una terminal (CMD, PowerShell, Terminal de VS Code o cualquier otra)

No hace falta instalar librerías externas.

## Instalación

```bash
git clone https://github.com/santinr199-ux/Programa-1-El-Ahorcado.git
cd Programa-1-El-Ahorcado
```

## Cómo ejecutarlo

```bash
python Ahorcado.py
```

En algunos sistemas el comando es `python3 Ahorcado.py`. Los tres archivos `.py` deben estar en la misma carpeta, porque **Ahorcado.py** importa a los otros dos.

## Cómo se juega

1. Elige un modo de juego en el menú.
2. Si juegas solo, elige un tema. Si juegas con un amigo, él escribe la palabra secreta.
3. El programa muestra la palabra como guiones bajos, uno por cada letra.
4. En cada turno ingresa una letra. Si está en la palabra, se revela en su posición. Si no está, pierdes una vida y se dibuja una parte más del ahorcado.
5. Ganas si descubres todas las letras antes de quedarte sin vidas. Pierdes si las vidas llegan a cero.
6. Al terminar puedes volver a jugar o salir.

## Modos de juego

| Modo | Opción | Cómo funciona |
|---|---|---|
| Jugar solo | 1 | El programa elige una palabra al azar del tema que escojas |
| Jugar con amigo | 2 | Otra persona escribe la palabra secreta y tú intentas adivinarla |

## Banco de palabras

Cuando juegas solo puedes elegir uno de estos temas. La opción 5 toma una palabra al azar de todos los temas juntos.

| Opción | Tema | Palabras |
|---|---|---|
| 1 | Animales | perro, gato, leon, tigre, conejo |
| 2 | Países | ecuador, colombia, argentina, brasil, mexico |
| 3 | Deportes | futbol, tenis, natacion, basquet, voleibol |
| 4 | Comida | pizza, hamburguesa, ensalada, sopa, arroz |
| 5 | Cualquiera | Todas las anteriores |

Las palabras están escritas en minúscula y sin tildes.

## Organización del código

El programa está dividido en tres archivos, cada uno con una tarea:

| Archivo | Qué contiene |
|---|---|
| **dibujos_banco.py** | Los siete dibujos del ahorcado, la lista **DIBUJOS** y las listas de palabras por tema |
| **menus.py** | Las funciones **menu_modo**, **menu_tema** y **menu_repetir**, con su validación |
| **Ahorcado.py** | Las funciones **elegir_palabra** y **jugar_partida**, y el ciclo principal del juego |

El orden de ejecución es: **menu_modo**, **elegir_palabra**, **jugar_partida** y **menu_repetir**, que se repite mientras el jugador quiera volver a jugar.

## Arquitectura

El diseño sigue el modelo Modelo, Vista y Controlador (MVC):

| Parte | Archivo | Qué hace |
|---|---|---|
| Vista | **menus.py** y las entradas y salidas por consola | Muestra los menús y recibe lo que escribe el jugador |
| Controlador | **Ahorcado.py** | Decide qué ocurre en cada momento de la partida |
| Modelo | **dibujos_banco.py** | Guarda los datos del juego: dibujos y palabras |

## Diagramas

El repositorio incluye los diagramas del proyecto:

| Diagrama | Qué representa |
|---|---|
| Casos de uso | Las acciones que cada jugador puede hacer con el sistema |
| Flujo | Una sección por función (**menu_modo**, **menu_tema**, **elegir_palabra**, **jugar_partida** y **menu_repetir**) y el flujo principal |
| Arquitectura | La organización en Modelo, Vista y Controlador |

## Estructura del repositorio

```text
.
├── Ahorcado.py        # Ciclo principal, elegir_palabra y jugar_partida
├── menus.py           # Menús de modo, tema y volver a jugar
├── dibujos_banco.py   # Dibujos del ahorcado y banco de palabras
├── Diagramas del Juego #Diagramas de flujo y arquitectura
└── README.md
```

## Ejemplo de ejecución

```text
¡Bienvenido al Juego del ahorcado!
Seleccione un modo de juego:
1. Jugar solo
2. Jugar con amigo
MODO: 1

Seleccione el tema de la palabra:
1. Animales
2. Paises
3. Deportes
4. Comida
5. Cualquiera
TEMA: 1

VIDAS: 6

  +---+
  |   |
      |
      |
      |
      |
=========

_ _ _ _

Letra: a
```

## Limitaciones conocidas

- La letra ingresada solo se valida por cantidad: un número o un símbolo también cuenta como intento.
- En el modo con amigo, la palabra secreta se ve en pantalla mientras se escribe y no se valida: si se deja vacía, el programa da la victoria apenas se ingresa una letra.
- Solo hay cinco palabras por tema.

## Autor

Santiago Nicolás Núñez Romero
Estudiante de Ingeniería en Ciberseguridad, primer ciclo, Universidad Internacional del Ecuador (UIDE)
GitHub: [santinr199-ux](https://github.com/santinr199-ux)
