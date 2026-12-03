import random

# DIBUJOS DEL AHORCADO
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

#banco de palabras
animales = ["perro", "gato", "leon", "tigre", "conejo"]
paises = ["ecuador", "colombia", "argentina", "brasil", "mexico"]
deportes = ["futbol", "tenis", "natacion", "basquet", "voleibol"]
comida = ["pizza", "hamburguesa", "ensalada", "sopa", "arroz"]

jugar = 1 

while jugar == 1:
    print("¡Bienvenido al Juego del ahorcado!")
    print("Seleccione una opcion para jugar: ")
    print("1. Jugar solo\n2. Jugar con amigo")
    modo = int(input("MODO: "))

    while modo != 1 and modo != 2:
        print("Opcion no valida, intente de nuevo")
        modo = int(input("MODO: "))
    

    if modo == 1:
        print("")
        print("Seleccione el tema de la palabra:")
        print("1. Animales")
        print("2. Paises")
        print("3. Deportes")
        print("4. Comida")
        print("5. Cualquiera")
        opcion = int(input("TEMA SELECTO: "))

        while opcion not in [1, 2, 3, 4, 5]:
            print("Opcion no valida, intente de nuevo")
            opcion = int(input("TEMA SELECTO: "))

        if opcion == 1:
            palabra = random.choice(animales)
        elif opcion == 2:
            palabra = random.choice(paises)
        elif opcion == 3:
            palabra = random.choice(deportes)
        elif opcion == 4:
            palabra = random.choice(comida)
        elif opcion == 5:
            cualquiera = animales + paises + deportes + comida
            palabra = random.choice(cualquiera)
    elif modo == 2:
        palabra = input("Ingrese la palabra secreta: ")

    vidas = 6
    palabra_oculta = ["_"] * len(palabra)

    while vidas > 0:
        print("")
        print("VIDAS:", vidas)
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

        print(" ".join(palabra_oculta))
        print("")
        letra = input("Ingrese una letra: ")
        while len(letra) != 1:
            print("Escriba solo una letra")
            letra = input("Ingrese una letra: ")

        if letra in palabra:
            for i in range(len(palabra)):
                if palabra[i] == letra:
                    palabra_oculta[i] = letra
        else:
            vidas -= 1

        if "_" not in palabra_oculta:
            print("")
            
            print("¡Has ganado!\nLa palabra era:", palabra)
            break
    else:
        print("")
        print(dibujo0)
        print("¡Perdiste!\n la palabra era:", palabra)
    print("")
    print("1. Volver a jugar\n2. Salir del juego")
    jugar = int(input("Opcion: "))
    while jugar != 1 and jugar != 2:
        jugar = int(input("Ingrese una opcion valida: "))
    

print("Gracias por jugar")