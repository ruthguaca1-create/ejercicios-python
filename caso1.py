# caso1: sistema de gestion de biblioteca
"""Una institución educativa presenta constantes problemas en el control de préstamos de libros debido a que toda la información se lleva manualmente. Actualmente no existe claridad sobre qué estudiantes tienen libros prestados, cuáles libros están disponibles ni cuántos préstamos se realizan semanalmente. La institución requiere un sistema que permita registrar libros, almacenar información de estudiantes, controlar préstamos y devoluciones, y consultar el estado actual del inventario bibliográfico. El sistema debe facilitar la administración de la información y reducir la pérdida de registros. 
"""
libros = []  # Lista para almacenar los libros registrados
estudiantes = []  # Lista para almacenar los estudiantes registrados
prestamos = []  # Lista para almacenar los préstamos realizados

def mostrar_menu():
    print("\nSeleccione una opción:")
    print("1. Registrar libro")
    print("2. Registrar estudiante")
    print("3. Realizar préstamo")
    print("4. Realizar devolución")
    print("5. Consultar estado del inventario")
    print("6. Salir")

while True:
    mostrar_menu()
    opcion = input("Opción: ")
    
    if opcion == "1":
        titulo = input("Ingrese el título del libro: ")
        autor = input("Ingrese el autor del libro: ")
        libros.append({"titulo": titulo, "autor": autor, "disponible": True})
        print(f"Libro '{titulo}' registrado exitosamente.")
    
    elif opcion == "2":
        nombre = input("Ingrese el nombre del estudiante: ")
        estudiantes.append({"nombre": nombre})
        print(f"Estudiante '{nombre}' registrado exitosamente.")
    
    elif opcion == "3":
        nombre_estudiante = input("Ingrese el nombre del estudiante que realiza el préstamo: ")
        titulo_libro = input("Ingrese el título del libro a prestar: ")
        # Lógica para realizar el préstamo (verificar disponibilidad, actualizar estado, etc.)
    
    elif opcion == "4":
        nombre_estudiante = input("Ingrese el nombre del estudiante que realiza la devolución: ")
        titulo_libro = input("Ingrese el título del libro a devolver: ")
        # Lógica para realizar la devolución (actualizar estado, etc.)
    
    elif opcion == "5":
        print("Estado actual del inventario:")
        for libro in libros:
            estado = "Disponible" if libro["disponible"] else "Prestado"
            print(f"Título: {libro['titulo']}, Autor: {libro['autor']}, Estado: {estado}")
    
    elif opcion == "6":
        print("Saliendo del programa. ¡Hasta luego!")
        break
    
    else:
        print("Opción no válida. Por favor, seleccione una opción del 1 al 6.")
        