print("CONTADOR DE VOCALES")
print("===================")

nombre = input("Ingrese su nombre: ")
nombre_filtro = nombre.lower() #usando la funcion lower para tranformar en minusculas y evitar comparaciones
vocales = "aeiouáéíóú"
contador_vocales = 0

# Contar cada vocal encontrada
for letra in nombre_filtro:
    if letra in vocales:
        contador_vocales += 1
print(f"\n=== RESULTADO ===")
print(f"Tu nombre '{nombre}' tiene {contador_vocales} vocales")
