print("ORDENADOR DE 10 NÚMEROS (Mayor a Menor)")
print("=======================================")

# Lista vacía para almacenar los 10 números
numeros = []
num=int(input(f"Ingrese el primer número: "))
numeros.append(num)
# Pedir los 9 números restantes al usuario
for i in range(1,10):
    num = int(input(f"Ingrese el {i+1}º número: "))
    numeros.append(num)
print(f"\n Números ingresados: {numeros}\n")
# Ordenar de MAYOR a MENOR
numeros.sort(reverse=True)
print("RESULTADO - Ordenados de MAYOR a MENOR:\n")
print(f"{numeros}\n")