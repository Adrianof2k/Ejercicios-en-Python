# Programa para determinar ganador de elecciones
candidato1 = input("Ingrese el nombre del primer candidato: ")
votos1 = int(input(f"Ingrese la cantidad de votos para {candidato1}: "))

candidato2 = input("Ingrese el nombre del segundo candidato: ")
votos2 = int(input(f"Ingrese la cantidad de votos para {candidato2}: "))

# Determinar ganador
if votos1 > votos2:
    print(f"\n¡{candidato1} es el ganador con {votos1} votos!")
elif votos2 > votos1:
    print(f"\n¡{candidato2} es el ganador con {votos2} votos!")
else:
    print("\n¡EMPATE! Ambos candidatos tienen la misma cantidad de votos.")