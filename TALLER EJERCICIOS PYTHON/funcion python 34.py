def crear():  
    precio = float(input("ingrese el precio del articulo: "))
    print("Datos guardados correctamente.\n")
    return precio

def leer(precio):
    if precio is None:
        print(" No hay datos registrados.\n")
    else:
       descuento= (precio)-(precio*0.10)  
       print(f"el precio neto es: {precio}")
       print("descuento 10%")
       print(f"el precio con descuento es de: {descuento}\n")
        

# ======================
# MENÚ PRINCIPAL
# ======================

precio = None

while True:
    print("===== MENÚ PRECIO =====")
    print("1. Crear precio")
    print("2. Mostrar descuento (Leer)")
    print("3. Salir")
    
    opcion = input("Seleccione una opción: ")
    print()

    if opcion == "1":
       precio= crear()
    elif opcion == "2":
        leer(precio)
    elif opcion == "3":
        print("Saliendo del programa...")
        break
    else:
        print(" Opción no válida.\n")