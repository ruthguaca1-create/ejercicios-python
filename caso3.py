habitaciones = {}

while True:
    print("\nHOTEL")
    print("1. Registrar habitación")
    print("2. Reservar")
    print("3. Cancelar reserva")
    print("4. Consultar habitaciones")
    print("5. Salir")

    opcion = input("Seleccione: ")

    if opcion == "1":
        numero = input("Número habitación: ")
        habitaciones[numero] = "Disponible"

    elif opcion == "2":
        numero = input("Habitación: ")

        if numero in habitaciones and habitaciones[numero] == "Disponible":
            habitaciones[numero] = "Reservada"
            print("Reserva realizada.")
        else:
            print("No disponible.")

    elif opcion == "3":
        numero = input("Habitación: ")

        if numero in habitaciones:
            habitaciones[numero] = "Disponible"
            print("Reserva cancelada.")

    elif opcion == "4":
        for numero, estado in habitaciones.items():
            print(numero, estado)

    elif opcion == "5":
        break