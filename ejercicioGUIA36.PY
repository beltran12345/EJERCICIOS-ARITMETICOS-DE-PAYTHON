# Función para mostrar el menú principal
def menu_principal():
    print("\n--- Menú Principal ---")
    print("1. Calcular 5% de interés sobre el saldo de una cuenta")
    print("2. Salir")
    opcion = input("Elige una opción (1-2): ")
    return opcion

# Función para calcular el 5% de interés
def calcular_interes(cantidad):
    interes = cantidad * 0.05
    total_con_interes = cantidad + interes
    return interes, total_con_interes

# Función principal que controla el flujo del programa
def main():
    while True:
        # Mostrar el menú principal
        opcion_principal = menu_principal()
        
        if opcion_principal == "1":
            # Solicitar la cantidad de dinero en la cuenta
            cantidad = float(input("Ingresa la cantidad de dinero en la cuenta: "))
            
            # Calcular el interés y el total con interés
            interes, total_con_interes = calcular_interes(cantidad)
            
            # Mostrar el interés y el total con interés
            print(f"El 5% de interés sobre la cantidad es: {interes:.2f}")
            print(f"El total con el 5% de interés es: {total_con_interes:.2f}")
        
        elif opcion_principal == "2":
            # Salir del programa
            print("¡Hasta luego!")
            break
        else:
            print("Opción inválida. Intenta nuevamente.")

# Ejecutar el programa
if __name__ == "__main__":
    main()
