citas = {}

while True:
    print("\nCITAS MÉDICAS")
    print("1. Registrar paciente")
    print("2. Consultar citas")
    print("3. Cancelar cita")
    print("4. Agenda del día")
    print("5. Salir")

    opcion = input("Seleccione: ")

    if opcion == "1":
        paciente = input("Nombre del paciente: ")
        hora = input("Hora de la cita: ")

        if hora not in citas:
            citas[hora] = paciente
            print("Cita registrada.")
        else:
            print("Ese horario ya está ocupado.")

    elif opcion == "2":
        hora = input("Hora: ")

        if hora in citas:
            print("Paciente:", citas[hora])
        else:
            print("Horario disponible.")

    elif opcion == "3":
        hora = input("Hora: ")

        if hora in citas:
            del citas[hora]
            print("Cita cancelada.")
        else:
            print("No existe esa cita.")

    elif opcion == "4":
        print("\nAGENDA")

        for hora, paciente in citas.items():
            print(hora, "-", paciente)

    elif opcion == "5":
        break