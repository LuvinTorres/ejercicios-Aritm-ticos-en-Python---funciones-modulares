def crear():
       
    hora = int(input("ingrese el numero de horas: "))
    print("Datos guardados correctamente.\n")
    return hora

def leer(hora):
    if hora is None:
        print(" No hay datos registrados.\n")
    else:
        minutos = hora*60
        
        print(f"horas: {hora}")
        print(f"{hora} horas son {minutos} minutos.\n")

# ==============================
# MENÚ PRINCIPAL
# ==============================

hora = None

while True:
    print("===== MENÚ HORA =====")
    print("1. Crear hora")
    print("2. Mostrar minutos (Leer)")
    print("3. Salir")
    
    opcion = input("Seleccione una opción: ")
    print()

    if opcion == "1":
       hora= crear()
    elif opcion == "2":
        leer(hora)
    elif opcion == "3":
        print("Saliendo del programa...")
        break
    else:
        print(" Opción no válida.\n")