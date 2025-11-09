import random

numero_secreto = random.randint(1, 100)
cant_intentos = 0
cant_max_intentos = 5
adivinado = False

print("¡Bienvenido al juego de adivinar el número secreto! Solo tienes 5 intentos.")

while not adivinado and cant_intentos < cant_max_intentos:
    entrada = input("Introduce un número del 1 al 100: ")
    numero = int(entrada)
    
    if numero == numero_secreto:
        print(" ¡Felicidades! Has adivinado el número secreto.")
        adivinado = True
    elif numero < numero_secreto:
        print("El número secreto es mayor al ingresado.")
    else:
        print("El número secreto es menor al ingresado.")
    
    cant_intentos += 1

if not adivinado:
    print("Game Over: no pudiste adivinar el número secreto luego de cinco intentos.")
    print(f"El número secreto era: {numero_secreto}")

