def crear():  
    cantidad = float(input("ingrese la cantidad de dinero en su cuenta: "))
    print("Datos guardados correctamente.\n")
    return cantidad

def leer(cantidad):
    print("tasa de interes 5%")
    if cantidad is None:
        print(" No hay datos registrados.\n")
    else:
       interes= (cantidad)*(5/100)
       print(f"el capital es de: {cantidad}")
       print(f"el interes es: {interes}\n")
        

# ======================
# MENÚ PRINCIPAL
# ======================

precio = None

while True:
    print("===== MENÚ CANTIDAD =====")
    print("1. Crear cantidad")
    print("2. Mostrar interes (Leer)")
    print("3. Salir")
    
    opcion = input("Seleccione una opción: ")
    print()

    if opcion == "1":
       cantidad= crear()
    elif opcion == "2":
        leer(cantidad)
    elif opcion == "3":
        print("Saliendo del programa...")
        break
    else:
        print(" Opción no válida.\n")