#...funcion para convertir dolares a euros...#....

def leer_datos():
    euros = float(input("Ingrese la cantidad en euros: "))
    tasa = float(input("Ingrese la tasa de cambio (1 euro = ? dólares): "))
    return euros, tasa

def convertir_a_dolares(euros, tasa):
    return euros * tasa

def mostrar_resultado(dolares):
    print(f"La cantidad equivalente en dólares es: {dolares:.2f} USD\n")

def main():
    while True:
        print("=== CONVERSIÓN DE EUROS A DÓLARES ===")
        euros, tasa = leer_datos()
        dolares = convertir_a_dolares(euros, tasa)
        mostrar_resultado(dolares)
        if input("¿Desea convertir otra cantidad? (s/n): ").lower() != 's':
            break
    print("Programa finalizado.")

main()
