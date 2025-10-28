# Función para mostrar el menú principal
def menu_principal():
    print("\n--- Menú Principal ---")
    print("1. Calcular área de un rectángulo")
    print("2. Salir")
    opcion = input("Elige una opción (1-2): ")
    return opcion

# Función para calcular el área de un rectángulo
def calcular_area_rectangulo(longitud, ancho):
    return longitud * ancho

# Función principal que controla el flujo del programa
def main():
    while True:
        # Mostrar el menú principal
        opcion_principal = menu_principal()
        
        if opcion_principal == "1":
            # Solicitar longitud y ancho del rectángulo
            longitud = float(input("Ingresa la longitud del rectángulo: "))
            ancho = float(input("Ingresa el ancho del rectángulo: "))
            
            # Calcular el área
            area = calcular_area_rectangulo(longitud, ancho)
            print(f"El área del rectángulo es: {area} unidades cuadradas")
        
        elif opcion_principal == "2":
            # Salir del programa
            print("¡Hasta luego!")
            break
        else:
            print("Opción inválida. Intenta nuevamente.")

# Ejecutar el programa
if __name__ == "__main__":
    main()
