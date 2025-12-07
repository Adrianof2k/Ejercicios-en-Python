#Inicializamos variables que nos serviran para contar la cantidad de numeros ingresados
positivos = 0
negativos = 0

print("--Ingrese números enteros distintos de 0 o ingrese 0 para terminar--")
#Ciclo que nos permitira ir sumando la cantidad de positivos y negativos, hasta que el usuario ingrese el 0
while True:
    numero = int(input("Ingrese un número: "))
    if numero != 0:
        if numero > 0: positivos += 1
        elif numero < 0: negativos += 1
    else:
        break
#imprimiendo los resultados        
print(f"\n=== RESULTADOS FINALES ===")
print(f"Números POSITIVOS ingresados: {positivos}")
print(f"Números NEGATIVOS ingresados: {negativos}")
print(f"Total de números procesados: {positivos + negativos} sin contar el numero 0 que ingreso para cerrar el programa")