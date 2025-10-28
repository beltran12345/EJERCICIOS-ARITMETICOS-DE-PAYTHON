# Función para mostrar el menú principal
def menu_principal():
    print("\n--- Menú Principal ---")
    print("1. Convertir kilómetros a millas")
    print("2. Salir")
    opcion = input("Elige una opción (1-2): ")
    return opcion

# Función para convertir kilómetros a millas
def convertir_km_a_millas(kilometros):
    return kilometros * 0.621371

# Función principal que controla el flujo del programa
def main():
    while True:
        # Mostrar el menú principal
        opcion_principal = menu_principal()
        
        if opcion_principal == "1":
            # Solicitar la distancia en kilómetros
            kilometros = float(input("Ingresa la distancia en kilómetros: "))
            
            # Convertir a millas
            millas = convertir_km_a_millas(kilometros)
            print(f"{kilometros} kilómetros son equivalentes a {millas} millas.")
        
        elif opcion_principal == "2":
            # Salir del programa
            print("¡Hasta luego!")
            break
        else:
            print("Opción inválida. Intenta nuevamente.")

# Ejecutar el programa
if __name__ == "__main__":
    main()
