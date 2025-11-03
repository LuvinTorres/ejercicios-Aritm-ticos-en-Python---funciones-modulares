def crear():
       
    numero = float(input("ingrese un numero: "))
    print("Datos guardados correctamente.\n")
    return numero

def leer(numero):
    if numero is None:
        print(" No hay datos registrados.\n")
    else:
        raiz_cuadrada =(numero**0.5)
        
        print(f"numero: {numero}")
        print(f"la raiz cuadrada es: {raiz_cuadrada}\n")

# ==============================
# MENÚ PRINCIPAL
# ==============================

numero = None

while True:
    print("===== MENÚ RAIZ CUADRADA =====")
    print("1. Crear numero")
    print("2. Mostrar raiz cuadrada (Leer)")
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