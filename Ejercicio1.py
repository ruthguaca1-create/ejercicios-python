estudiantes = []
opcion = ""

while opcion != "2":
    print("1.registrar estudiante")
    print("2.mostrar estudiantes y salir")
    opcion = input("selecione una opcion:")
    if opcion == "1":
        nombre = input("nommbre del estudiante:")
        nota1 = float(input(" ingrese nota1:"))
        nota2 = float(input(" ingrese nota2:"))
        nota3 = float(input("ingrese nota3:"))
        promedio = (nota1 + nota2 + nota3) /3
        
        if promedio >= 3:
            estado = "aprobado"
        else:
            estado = "reprobado"
        estudiante = {
    
            "nombre": nombre,
            "nota1": nota1,
            "nota2": nota2,
            "nota3": nota3,
            "promedio": promedio,
            "estado": estado
        }
        estudiantes.append(estudiante)
        print("estudiante registrado exitosamente")
    elif opcion == "2":
        print("estudiantes registrados:")
        for estudiante in estudiantes:
            print(f"nombre: {estudiante['nombre']}, nota1: {estudiante['nota1']}, nota2: {estudiante['nota2']}, nota3: {estudiante['nota3']}, promedio: {estudiante['promedio']}, estado: {estudiante['estado']}")
