
# Segun google un año es bisiesto cuando 
# es divisible por 4 (como 2024, 2028), excepto si es divisible 
# por 100 (como 1900, 2100, 2200) a menos que también sea divisible 
# por 400 (como 2000, 2400), añadiendo un día extra (el 29 de febrero) 
# para sincronizar el calendario con la órbita terrestre, 
# ya que el año solar dura aproximadamente 365.24 días. 

print("VERIFICADOR DE AÑO BISIESTO")
print("=============================")

año = int(input("Ingrese su año de nacimiento (entre 1-2025): \n"))
if año > 0 and año < 2026:
 # Reglas para año bisiesto
    bisiesto = (año % 4 == 0 and año % 100 != 0) or (año % 400 == 0)
    if bisiesto:
        print(f"\n¡{año} SÍ fue un año BISIESTO!\n")
    else:
        print(f"\n{año} NO fue un año bisiesto.\n")
else:
    print("¡Error! no ingreso un año válido (1-2025).")