def crear():
       
    numero = float(input("ingrese el radio deL CIRCULO: "))
    print("Datos guardados correctamente.\n")
    return numero

def leer(numero):
    if numero is None:
        print(" No hay datos registrados.\n")
    else:
        circunferencia = 2*3.1416*numero
        
        print(f"numero: {numero}")
        print(f"la circunferencia es: {circunferencia}\n")

# ==============================
# MENÚ PRINCIPAL
# ==============================

numero = None

while True:
    print("===== MENÚ CIRCUNFERENCIA =====")
    print("1. Crear numero")
    print("2. Mostrar circunferencia (Leer)")
    print("3. Salir")
    
    opcion = input("Seleccione una opción: ")
    print()

    if opcion == "1":
       numero= crear()
    elif opcion == "2":
        leer(numero)
    elif opcion == "3":
        print("Saliendo del programa...")
        break
    else:
        print(" Opción no válida.\n")