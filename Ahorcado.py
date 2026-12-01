print("¡Bienvenido al Juego del ahorcado!")
print("")
print("Seleccione una opcion para jugar: ")
print("1. Jugar solo\n2. Jugar con amigo")
print("")
modo = int(input("Modo: "))

if modo == 1:
    print("")
    print("Seleccione el tema de la palabra:")
    print("1. Animales")
    print("2. Paises")
    print("3. Deportes")
    print("4. Comida")
    print("5. Cualquiera")
    print("")
    opcion = int(input("Tema selecto: "))
elif modo == 2:

    palabra = input("Ingrese la palabra secreta: ")



dibujo6 = """
  +---+
  |   |
      |
      |
      |
      |
=========
"""

dibujo5 = """
  +---+
  |   |
  O   |
      |
      |
      |
=========
"""

dibujo4 = """
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
"""

dibujo3 = """
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
"""

dibujo2 = """
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========
"""

dibujo1 = """
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========
"""

dibujo0 = """
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
=========
"""

vidas = 6

if vidas == 6:
    print(dibujo6)

elif vidas == 5:
    print(dibujo5)

elif vidas == 4:
    print(dibujo4)

elif vidas == 3:
    print(dibujo3)

elif vidas == 2:
    print(dibujo2)

elif vidas == 1:
    print(dibujo1)

elif vidas == 0:
    print(dibujo0)

print("Vidas:", vidas)
palabra_oculta = print((" _ ") * len(palabra))

