while True:
    nota = int(input("Ingrese nota (0-20): "))

    if 0 <= nota <= 20:  # Nota válida: salir del bucle
        break
    else:
        print("Error: nota debe ser entre 0 y 20.")

# Clasificar la nota válida
if nota >= 18:  # Excelente
    print("Clasificación: EXCELENTE")

elif nota >= 14:  # Bueno
    print("Clasificación: BUENO")

elif nota >= 11:  # Regular
    print("Clasificación: REGULAR")

else:
    print("Clasificación: DESAPROBADO")