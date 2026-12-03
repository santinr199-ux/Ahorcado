# Juego del Ahorcado

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Interfaz](https://img.shields.io/badge/interfaz-consola-lightgrey)
![Materia](https://img.shields.io/badge/materia-L%C3%B3gica%20de%20programaci%C3%B3n-blue)
![Estado](https://img.shields.io/badge/estado-funcional-brightgreen)

Versión en consola del clásico juego del ahorcado, escrita en Python. Se puede jugar solo, con una palabra elegida al azar por el programa, o con un amigo que escribe la palabra secreta.

## Contexto del proyecto

Este programa nació como actividad de aprendizaje autónomo de la materia Lógica de programación, en la UIDE. Primero se diseñó el juego en papel, con diagramas, y después se programó siguiendo ese diseño. Por eso el repositorio incluye el código y también el PDF con los diagramas.

## Características

- Dos modos de juego: solo o con un amigo.
- Banco de palabras dividido en cuatro temas, más una opción para mezclar todos.
- Seis vidas y un dibujo del ahorcado que se completa con cada error.
- Validación de las opciones del menú y de la letra ingresada.
- Opción de volver a jugar sin cerrar el programa.

## Tecnologías

| Herramienta | Uso |
|---|---|
| Python 3 | Lenguaje del programa |
| `random` | Elegir la palabra al azar con `random.choice` |
| Visual Studio Code | Editor usado durante el desarrollo |

El programa solo usa `if`, `for` y `while`, además de la librería `random`, que es lo visto hasta ahora en clase.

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

En algunos sistemas el comando es `python3 Ahorcado.py`.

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

## Diagramas

El archivo [`Diagramas_de_el_ahorcado.pdf`](Diagramas_de_el_ahorcado.pdf) contiene el diagrama de flujo del juego, hecho antes de programar. Se divide en tres partes:

| Parte | Qué representa |
|---|---|
| 1 | Elección del modo de juego y del tema, con sus validaciones |
| 2 | Ciclo de la partida: pedir una letra, revisar si pertenece a la palabra y actualizar vidas y dibujo |
| 3 | Final de la partida: volver a jugar o salir |

## Estructura del repositorio

```text
.
├── Ahorcado.py                    # Código del juego
├── Diagramas_de_el_ahorcado.pdf   # Diagramas de flujo del diseño
└── README.md
```

## Ejemplo de ejecución

```text
¡Bienvenido al Juego del ahorcado!
Seleccione una opcion para jugar:
1. Jugar solo
2. Jugar con amigo
MODO: 1

Seleccione el tema de la palabra:
1. Animales
2. Paises
3. Deportes
4. Comida
5. Cualquiera
TEMA SELECTO: 1

VIDAS: 6

  +---+
  |   |
      |
      |
      |
      |
=========

_ _ _ _

Ingrese una letra: a
```

## Limitaciones conocidas

El programa es una primera versión y todavía tiene cosas por mejorar:

- En el modo con amigo, la palabra secreta no se valida: acepta números, mayúsculas y símbolos, y se ve en pantalla mientras se escribe.
- Si ingresas una letra en mayúscula, el programa no la reconoce porque las palabras del banco están en minúscula.
- Repetir una letra que ya fallaste te quita otra vida.
- Si escribes algo que no es un número en los menús, el programa se detiene con un error.
- Solo hay cinco palabras por tema.

## Autor

Santiago Nicolás Nuñez Romero
Estudiante de Ingeniería en Ciberseguridad, primer ciclo, Universidad Internacional del Ecuador (UIDE)
GitHub: [santinr199-ux](https://github.com/santinr199-ux)
