"""
Una tienda de productos tecnológicos necesita un sistema que permita registrar productos con su nombre, precio y cantidad disponible. El programa debe permitir consultar todos los productos registrados, buscar productos específicos y calcular el valor total del inventario disponible en la tienda. La información debe permanecer organizada durante toda la ejecución del sistema.
"""
inventario = {} # {nombre: (precio, cantidad)}
opcion = ""
while True:
    print("\nSeleccione una opción:")
    print("1. Registrar producto")
    print("2. Consultar productos")
    print("3. Buscar producto")
    print("4. Calcular valor total del inventario")
    print("5. Salir")
    opcion = input("Opción: ")
    
    if opcion == "1":
        nombre = input("Ingrese el nombre del producto: ")
        precio = float(input("Ingrese el precio del producto: "))
        cantidad = int(input("Ingrese la cantidad disponible: "))
        inventario[nombre] = (precio, cantidad)
        print(f"Producto '{nombre}' registrado exitosamente.")
    
    elif opcion == "2":
        if not inventario:
            print("No hay productos registrados.")
        else:
            print("Productos registrados:")
            for nombre, (precio, cantidad) in inventario.items():
                print(f"Nombre: {nombre}, Precio: {precio}, Cantidad: {cantidad}")
    
    elif opcion == "3":
        nombre_buscar = input("Ingrese el nombre del producto a buscar: ")
        if nombre_buscar in inventario:
            precio, cantidad = inventario[nombre_buscar]
            print(f"Producto encontrado - Nombre: {nombre_buscar}, Precio: {precio}, Cantidad: {cantidad}")
        else:
            print(f"Producto '{nombre_buscar}' no encontrado.")
    
    elif opcion == "4":
        valor_total = sum(precio * cantidad for precio, cantidad in inventario.values())
        print(f"Valor total del inventario: {valor_total}")
    
    elif opcion == "5":
        print("Gracias por usar el sistema de inventario. ¡Hasta luego!")
        break
    
    else:
        print("Opción no válida. Por favor, seleccione una opción del 1 al 5.")
