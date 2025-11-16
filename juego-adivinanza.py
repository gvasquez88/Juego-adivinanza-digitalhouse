


import random


numero_secreto = random.randint(0,100)
adivinado = False
cantidad_intentos = 0
cantidad_max_intentos = 5

print("Bienvenido a adinar el numero secreto")

while not adivinado and cantidad_intentos < cantidad_max_intentos:
    entrada = input("Introduce un numero del 0 al 99: ") # TODOO convertir a numero
    numero = int(entrada)

    if numero == numero_secreto:
        print("Ganaste")
        adivinado = True
    elif numero < numero_secreto:
        print("Es menor al numero secreto")
    else:
        print("El numero es mayor al numero secreto")

    cantidad_intentos += 1

if not cantidad_intentos < cantidad_max_intentos:
    print("Game Over")

    


    
