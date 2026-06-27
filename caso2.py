# caso2
# : sistema de ventas para una tienda
"""Una tienda comercial desea modernizar el proceso de ventas debido a errores frecuentes en los cálculos manuales y pérdidas en el control del inventario. El negocio requiere un software que permita registrar productos, realizar ventas, calcular valores totales, actualizar existencias y generar un resumen de las transacciones realizadas durante el día. El sistema debe ayudar al propietario a tener mayor control sobre los productos disponibles y las ventas efectuadas. """

inventario = {}  # {nombre: {'precio': float, 'cantidad': int}}
ventas = []  # [{'producto': str, 'cantidad': int, 'total': float}]


def mostrar_menu():
    print("\nSeleccione una opción:")
    print("1. Registrar producto")
    print("2. Realizar venta")
    print("3. Calcular valor total de ventas")
    print("4. Actualizar existencias")
    print("5. Generar resumen de ventas")
    print("6. Salir")

while True:
    mostrar_menu()
    opcion = input("Opción: ")
    
    if opcion == "1":
        nombre = input("Ingrese el nombre del producto: ")
        precio = float(input("Ingrese el precio del producto: "))
        cantidad = int(input("Ingrese la cantidad disponible: "))
        inventario[nombre] = {'precio': precio, 'cantidad': cantidad}
        print(f"Producto '{nombre}' registrado exitosamente.")
    
    elif opcion == "2":
        nombre_producto = input("Ingrese el nombre del producto a vender: ")
        if nombre_producto in inventario:
            cantidad_vender = int(input("Ingrese la cantidad a vender: "))
            if cantidad_vender <= inventario[nombre_producto]['cantidad']:
                total_venta = cantidad_vender * inventario[nombre_producto]['precio']
                ventas.append({'producto': nombre_producto, 'cantidad': cantidad_vender, 'total': total_venta})
                inventario[nombre_producto]['cantidad'] -= cantidad_vender
                print(f"Venta realizada. Total: {total_venta}")
            else:
                print("Cantidad insuficiente en inventario.")
        else:
            print("Producto no encontrado.")
    
    elif opcion == "3":
        total_ventas = sum(venta['total'] for venta in ventas)
        print(f"Valor total de ventas: {total_ventas}")
    
    elif opcion == "4":
        nombre_producto = input("Ingrese el nombre del producto a actualizar: ")
        if nombre_producto in inventario:
            nueva_cantidad = int(input("Ingrese la nueva cantidad disponible: "))
            inventario[nombre_producto]['cantidad'] = nueva_cantidad
            print(f"Existencias actualizadas para '{nombre_producto}'.")
        else:
            print("Producto no encontrado.")
    
    elif opcion == "5":
        if ventas:
            print("Resumen de ventas:")
            for venta in ventas:
                print(f"Producto: {venta['producto']}, Cantidad: {venta['cantidad']}, Total: {venta['total']}")
        else:
            print("No se han realizado ventas.")
    
    elif opcion == "6":
        print("Gracias por usar el sistema de ventas. ¡Hasta luego!")
        break
    
    else:
        print("Opción no válida. Por favor, seleccione una opción del 1 al 6.")
