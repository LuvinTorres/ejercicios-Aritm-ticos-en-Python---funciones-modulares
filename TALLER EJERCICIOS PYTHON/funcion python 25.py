def crear():
       
    numero1 = int(input("ingrese un numero: "))
    numero2 = int(input("Ingrese otro numero: "))
    print("Datos guardados correctamente.\n")
    return numero1, numero2

def leer(numero1, numero2):
    if numero1 is None or numero2 is None:
        print(" No hay datos registrados.\n")
    else:
        division =numero1/numero2
        
        print(f"numero 1: {numero1}")
        print(f"numero 2: {numero2}")
        print(f"la division de los numeros es: {division}\n")

# ==============================
# MENÚ PRINCIPAL
# ==============================

numero1 = None
numero2 = None

while True:
    print("===== MENÚ DIVISION =====")
    print("1. Crear numeros")
    print("2. Mostrar division (Leer)")
    print("3. Salir")
    
    opcion = input("Seleccione una opción: ")
    print()

    if opcion == "1":
       numero1, numero2= crear()
    elif opcion == "2":
        leer(numero1, numero2)
    elif opcion == "3":
        print("Saliendo del programa...")
        break
    else:
        print(" Opción no válida.\n")