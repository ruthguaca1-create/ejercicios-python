estudiantes = []

while True:
    print("\nCONTROL ACADÉMICO")
    print("1. Registrar estudiante")
    print("2. Mostrar reporte")
    print("3. Salir")

    opcion = input("Seleccione: ")

    if opcion == "1":
        nombre = input("Nombre: ")

        nota1 = float(input("Nota 1: "))
        nota2 = float(input("Nota 2: "))
        nota3 = float(input("Nota 3: "))

        promedio = (nota1 + nota2 + nota3) / 3

        if promedio >= 3:
            estado = "Aprobado"
        else:
            estado = "Reprobado"

        estudiantes.append([nombre, promedio, estado])

    elif opcion == "2":
        print("\nREPORTE")

        for estudiante in estudiantes:
            print("Nombre:", estudiante[0])
            print("Promedio:", round(estudiante[1],2))
            print("Estado:", estudiante[2])
            print("----------------")

    elif opcion == "3":
        break