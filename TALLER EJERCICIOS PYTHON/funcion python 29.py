def crear():  
    numero1 = int(input("ingrese un numero: "))
    print("Datos guardados correctamente.\n")
    return numero1

def leer(numero1):
    if numero1 is None:
        print(" No hay datos registrados.\n")
    else:
        if numero1 %2 == 0:
         print("el numero es par")
        else:
         print("el numero es impar")
        

# ======================
# MENÚ PRINCIPAL
# ======================

numero1 = None

while True:
    print("===== MENÚ NUMERO PAR/IMPAR =====")
    print("1. Crear numero")
    print("2. Mostrar resultado (Leer)")
    print("3. Salir")
    
    opcion = input("Seleccione una opción: ")
    print()

    if opcion == "1":
       numero1= crear()
    elif opcion == "2":
        leer(numero1)
    elif opcion == "3":
        print("Saliendo del programa...")
        break
    else:
        print(" Opción no válida.\n")