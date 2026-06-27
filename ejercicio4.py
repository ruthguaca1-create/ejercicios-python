def contar_palabras(texto):
    palabras = texto.split()
    return len(palabras)
def palabras_frecuentes(texto):
    palabras = texto.split()
    frecuencia = {}
    for palabra in palabras:
        if palabra in frecuencia:
            frecuencia[palabra] += 1
        else:
            frecuencia[palabra] = 1
    return frecuencia
def longitud_promedio_palabras(texto):
    palabras = texto.split()
    if len(palabras) == 0:
        return 0
    longitud_total = sum(len(palabra) for palabra in palabras)
    return longitud_total / len(palabras)
def main():
    texto = input("Ingrese un texto para analizar: ")
    while True:
        print("\nOpciones de análisis:")
        print("1. Contar palabras")
        print("2. Identificar palabras más frecuentes")
        print("3. Encontrar longitud promedio de las palabras")
        print("4. Salir")
        opcion = input("Seleccione una opción: ")
        if opcion == "1":
            total_palabras = contar_palabras(texto)
            print(f"Total de palabras: {total_palabras}")
        elif opcion == "2":
            frecuencia = palabras_frecuentes(texto)
            print("Palabras más frecuentes:")
            for palabra, count in frecuencia.items():
                print(f"{palabra}: {count} veces")
        elif opcion == "3":
            longitud_promedio = longitud_promedio_palabras(texto)
            print(f"Longitud promedio de las palabras: {longitud_promedio:.2f}")
        elif opcion == "4":
            print("Saliendo del programa.")
            break
        else:
            print("Opción no válida. Por favor, seleccione una opción válida.")
if __name__ == "__main__":
    main()
