
#...funcion para convertir pulgadas a centimetros .....

def leer_datos():
    pulgadas = float(input("Ingrese la longitud en pulgadas: "))
    return pulgadas

def convertir_a_centimetros(pulgadas):
    return pulgadas * 2.54

def mostrar_resultado(cm):
    print(f"La longitud equivale a {cm:.2f} centímetros.\n")

def main():
    while True:
        print("=== CONVERSIÓN DE PULGADAS A CENTÍMETROS ===")
        pulgadas = leer_datos()
        cm = convertir_a_centimetros(pulgadas)
        mostrar_resultado(cm)
        if input("¿Desea convertir otra longitud? (s/n): ").lower() != 's':
            break
    print("Programa finalizado.")

main()
