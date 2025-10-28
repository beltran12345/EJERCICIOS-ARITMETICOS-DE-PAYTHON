# Función para mostrar el menú principal
def menu_principal():
    print("\n--- Menú Principal ---")
    print("1. Calcular descuento de un artículo")
    print("2. Salir")
    opcion = input("Elige una opción (1-2): ")
    return opcion

# Función para calcular el descuento
def calcular_descuento(precio):
    descuento = precio * 0.10
    precio_final = precio - descuento
    return descuento, precio_final

# Función principal que controla el flujo del programa
def main():
    while True:
        # Mostrar el menú principal
        opcion_principal = menu_principal()
        
        if opcion_principal == "1":
            # Solicitar el precio del artículo
            precio = float(input("Ingresa el precio del artículo: "))
            
            # Calcular el descuento y el precio final
            descuento, precio_final = calcular_descuento(precio)
            
            # Mostrar el descuento y el precio final con descuento
            print(f"El descuento es: {descuento:.2f}")
            print(f"El precio final con el 10% de descuento es: {precio_final:.2f}")
        
        elif opcion_principal == "2":
            # Salir del programa
            print("¡Hasta luego!")
            break
        else:
            print("Opción inválida. Intenta nuevamente.")

# Ejecutar el programa
if __name__ == "__main__":
    main()
