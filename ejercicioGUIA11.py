#...funcion para convertir kilometros a millas......def leer_datos():

def leer_datos():
    km = float(input("Ingrese la distancia en kilómetros: "))
    return km

def convertir_a_millas(km):
    return km / 1.60934

def mostrar_resultado(millas):
    print(f"La distancia equivale a {millas:.2f} millas.\n")

def main():
    while True:
        print("=== CONVERSIÓN DE KILÓMETROS A MILLAS ===")
        km = leer_datos()
        millas = convertir_a_millas(km)
        mostrar_resultado(millas)
        if input("¿Desea convertir otra distancia? (s/n): ").lower() != 's':
            break
    print("Programa finalizado.")

main()
