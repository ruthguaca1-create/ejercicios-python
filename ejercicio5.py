contactos = []

while True:
    print("1. registro de contactos")
    print("2. buscar contacto")
    print("3. mostrar contactos")
    print("4. eliminar contactos")
    print("5. salir")
    opcion = input("Seleccione una opción: ")
    if opcion == "1":
        nombre = input("Ingrese el nombre del contacto: ")
        telefono = input("Ingrese el teléfono del contacto: ")
        contactos.append({"nombre": nombre, "telefono": telefono})
        print("Contacto registrado exitosamente.")
    elif opcion == "2":
        nombre_buscar = input("Ingrese el nombre del contacto a buscar: ")
        encontrado = False
        for contacto in contactos:
            if contacto["nombre"] == nombre_buscar:
                print(f"Nombre: {contacto['nombre']}, Teléfono: {contacto['telefono']}")
                encontrado = True
                break
        if not encontrado:
            print("Contacto no encontrado.")
    elif opcion == "3":
        if contactos:
            for contacto in contactos:
                print(f"Nombre: {contacto['nombre']}, Teléfono: {contacto['telefono']}")
        else:
            print("No hay contactos registrados.")
    elif opcion == "4":
        nombre_eliminar = input("Ingrese el nombre del contacto a eliminar: ")
        eliminado = False
        for contacto in contactos:
            if contacto["nombre"] == nombre_eliminar:
                contactos.remove(contacto)
                print("Contacto eliminado exitosamente.")
                eliminado = True
                break
        if not eliminado:
            print("Contacto no encontrado.")
    elif opcion == "5":
        print("Saliendo del programa.")
        break
    else:
        print("Opción no válida. Por favor, seleccione una opción válida.")