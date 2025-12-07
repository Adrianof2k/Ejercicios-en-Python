# Programa que compara colores de bandera con RGB
print("COMPARADOR DE COLORES RGB vs BANDERA")
print("===================================")

# creando la lista RGB básica
colores_rgb = ["rojo", "verde", "azul"]
cantidad = int(input("¿Cuántos colores tiene tu bandera? "))
print(f"\n--- Colores de la bandera de ---")
colores_bandera = []
# Pedir colores de la bandera
for i in range(cantidad):
    #usando funciones para quitar espacio y convirtiendo a minusculas por si ingresan mayus.
    color = input(f"Color {i+1}º: ").lower().strip() 
    #agregando los colores ingresados a una lista 
    colores_bandera.append(color)
# ---Contar coincidencias
coincidencias = 0
colores_comunes = []
#recorriendo los colores rgb
for color_bandera in colores_bandera:
    #comparando colores
    if color_bandera in colores_rgb:
        coincidencias += 1
        colores_comunes.append(color_bandera)
print(f"\n=== RESULTADO ===")
print(f"La bandera de tiene {coincidencias} con colores RGB")
print(f"Colores en común: {colores_comunes}")
if coincidencias == 0:
    print("Ningún color RGB encontrado")
elif coincidencias == len(colores_rgb):
    print("¡Todos los colores RGB están en tu bandera!")
else:
    print(f"{coincidencias}/{len(colores_rgb)} colores RGB encontrados")