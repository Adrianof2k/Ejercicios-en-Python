print("SUMA DE NÚMEROS PRIMOS MENORES A 1000")
print("====================================")

primos = []  # Lista para almacenar primos
suma_primos = 0
contador = 2  # Empezamos desde 2 (primer primo)

print("Buscando primos...")
while contador < 1000:
    es_primo = True  # Asumimos que es primo
# Verificar si contador es divisible por algún número menor a su raiz cuadra(la parte entera) +1 
    for divisor in range(2, int(contador**0.5) + 1): 
        if contador % divisor == 0:
            es_primo = False
            break # si encuentra un divisor de contador se corta el ciclo for y sigue con el siguiente numero (contador+1)
    if es_primo:
        primos.append(contador)
        suma_primos += contador
    contador += 1
print(f"Primos < 1000: {primos}")
print(f"\n=== RESULTADO FINAL ===")
print(f"Cantidad de primos menores a 1000: {len(primos)}")
print(f"Suma total de primos menores a 1000: {suma_primos}")
