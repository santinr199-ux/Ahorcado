import random
import dibujos_banco
import menus


# FUNCIÓN: elegir palabra
def elegir_palabra(modo):
    # Condicional: modo de juego (solo o con amigo)
    if modo == '1':
        opcion = menus.menu_tema()
        # Condicional: elegir tema
        if opcion == '1':
            palabra = random.choice(dibujos_banco.animales)
        elif opcion == '2':
            palabra = random.choice(dibujos_banco.paises)
        elif opcion == '3':
            palabra = random.choice(dibujos_banco.deportes)
        elif opcion == '4':
            palabra = random.choice(dibujos_banco.comida)
        else:
            # Tema cualquiera: junta todas las listas
            cualquiera = (dibujos_banco.animales + dibujos_banco.paises + dibujos_banco.deportes + dibujos_banco.comida)
            palabra = random.choice(cualquiera)
    else:
        # Modo con amigo: el amigo escribe la palabra
        print("")
        palabra = input("Ingrese la palabra secreta: ").lower()
    return palabra


# FUNCIÓN: jugar partida
def jugar_partida(palabra):
    vidas = 6
    palabra_oculta = ["_"] * len(palabra)
    letras_usadas = []

    # Ciclo: repetir turnos mientras queden vidas
    while vidas > 0:
        print("")
        print("VIDAS:", vidas)
        print(dibujos_banco.DIBUJOS[vidas])
        print(" ".join(palabra_oculta))
        print("")

        letra = input("Letra: ").lower()
        # Ciclo: validar que sea una sola letra
        while len(letra) != 1:
            print("")
            # Condicional: letra vacía o con más de un carácter
            if len(letra) == 0:
                print("¡POR FAVOR INGRESE UNA LETRA!")
            elif len(letra) > 1:
                print("Escriba solo una letra")
            letra = input("Letra: ")

        # Condicional: letra repetida (no quita vida)
        if letra in letras_usadas:
            print("")
            print("Ya usaste esa letra, intenta con otra")
            continue
        letras_usadas.append(letra)

        # Condicional: la letra acierta o falla
        if letra in palabra:
            # Ciclo: revelar la letra en todas sus posiciones
            for i in range(len(palabra)):
                if palabra[i] == letra:
                    palabra_oculta[i] = letra
        else:
            vidas -= 1

        # Condicional: revisar si ganó
        if "_" not in palabra_oculta:
            print("")
            print("¡Has ganado!\nLa palabra era:", palabra)
            break
    else:
        # Se acabaron las vidas: perdió
        print("")
        print(dibujos_banco.DIBUJOS[0])
        print("¡Perdiste!\nla palabra era:", palabra)


# Ciclo principal: repetir el juego
jugar = '1'
while jugar == '1':
    modo = menus.menu_modo()
    palabra = elegir_palabra(modo)
    jugar_partida(palabra)
    jugar = menus.menu_repetir()

print("Gracias por jugar")
