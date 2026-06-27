saldo = ("saldo inicial: 700000.00") 
print("Bienvenido al cajero automático")
print(saldo)
opcion = ""
while opcion != "4":
    print("\nSeleccione una opción:")
    print("1. Consultar saldo")
    print("2. Retirar dinero")
    print("3. Depositar dinero")
    print("4. Salir")
    opcion = input("Opción: ")
    if opcion == "1":
        print(f"Su saldo actual es: {saldo}")
    elif opcion == "1":
        monto_retiro = float(input("Ingrese el monto a retirar: "))
        if monto_retiro > 700000.00:
            print("Saldo insuficiente para realizar el retiro.")
        else:
            saldo = 700000.00 - monto_retiro
            print(f"Retiro exitoso. Su nuevo saldo es: {saldo}")
    elif opcion == "2":
        monto_deposito = float(input("Ingrese el monto a depositar: "))
        saldo = 700000.00 + monto_deposito
        print(f"Depósito exitoso. Su nuevo saldo es: {saldo}")
    elif opcion == "3":
        nuevo_saldo = float(input("Ingrese el nuevo saldo: "))
        saldo = nuevo_saldo
        print(f"Saldo actualizado. Su nuevo saldo es: {saldo}")
    elif opcion == "4":
        print("Gracias por usar el cajero automático. ¡Hasta luego!")
    else:
        print("Opción no válida. Por favor, seleccione una opción del 1 al 4.")
    

