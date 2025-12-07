# En mi primer intento de hacer el programa para determinar ganador 
# entre 3 candidatos pense en anidar los if pero se me empezo a complicar 
# al tratar de ver que pasaba con los empates.
# candidato1 = input("Ingrese el nombre del primer candidato: ")
# votos1 = int(input(f"Ingrese la cantidad de votos para {candidato1}: "))

# candidato2 = input("Ingrese el nombre del segundo candidato: ")
# votos2 = int(input(f"Ingrese la cantidad de votos para {candidato2}: "))

# candidato3 = input("Ingrese el nombre del tercer candidato: ")
# votos3 = int(input(f"Ingrese la cantidad de votos para {candidato3}: "))

# Determinar ganador
# if votos1 == votos2:
#     if votos1 == votos3:
        # print("\n¡TRIPLE EMPATE! Los candidatos tienen la misma cantidad de votos.")
    # elif votos2 == votos3 and :
        # print("\n¡DOBLE EMPATE! Los candidatos {candidato2} y {candidato3} tienen la misma cantidad de votos.")
        # elif votos2 == votos3:
        # print("\n¡TRIPLE EMPATE! Los candidatos tienen la misma cantidad de votos.")
# elif votos1 > votos2:
  #   if votos1 > votos3:
    #     print(f"\n¡{candidato1} es el ganador con {votos1} votos!")
    # else:
      #       print(f"\n¡{candidato1} es el ganador con {votos3} votos!")
# elif votos2 > votos3:
  #           print(f"\n¡{candidato2} es el ganador con {votos2} votos!")
    #     else:
      #       print(f"\n¡{candidato1} es el ganador con {votos3} votos!")

# luego de la complicacion, vi que trabajar los elementos como una tupla o una lista iba a resultar mucho mas simple 
print("=== SISTEMA DE ELECCIÓN DE GOBERNANTES ===")

# Ingresando los datos de los candidatos
candidato1 = input("Ingrese el nombre del candidato 1: ")
votos1 = int(input(f"Ingrese los votos para {candidato1}: "))

candidato2 = input("Ingrese el nombre del candidato 2: ")
votos2 = int(input(f"Ingrese los votos para {candidato2}: "))

candidato3 = input("Ingrese el nombre del candidato 3: ")
votos3 = int(input(f"Ingrese los votos para {candidato3}: "))

print("\n=== RESULTADOS ===")

# Determinar el máximo de votos dentro de la tupla formada por la cantidad de votos de cada candidato
max_votos = max(votos1, votos2, votos3)

# Contar cuántos candidatos tienen el máximo (la variable max_votos) y almacenarlos en la lista de ganadores (la variable ganadores)
ganadores = []
if votos1 == max_votos:
    ganadores.append(candidato1)
if votos2 == max_votos:
    ganadores.append(candidato2)
if votos3 == max_votos:
    ganadores.append(candidato3)

# Mostrar resultado según cantidad de ganadores
if len(ganadores) == 1:
    print(f"¡El ganador es {ganadores[0]} con {max_votos} votos!")
elif len(ganadores) == 2:
    print(f"¡Hay empate entre {ganadores[0]} y {ganadores[1]}!")
else:
    print(f"¡Es un triple empate entre {ganadores[0]}, {ganadores[1]} y {ganadores[2]}!")