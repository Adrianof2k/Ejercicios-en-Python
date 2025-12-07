print("SUMA LOS NÚMEROS IMPARES MENORES A 1000")
print("=======================================")
impares = []
suma_impares = 0
contador = 1 
cantidad = 0

print("Números impares encontrados:")
while contador < 1000:
    if contador % 2 != 0:  
        suma_impares += contador
        impares.append(contador)
        cantidad += 1
    contador += 1
print(impares)
print(f"\n=== RESULTADO ===")
print(f"Suma total de impares menores a 1000 = {suma_impares}")
print(f"Cantidad de impares: {cantidad}")
