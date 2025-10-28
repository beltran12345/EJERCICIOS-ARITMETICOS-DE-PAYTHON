
#...funcion para calcular el area de un cudrado .....
def leer_datos():
    lado = float(input("Ingrese el valor del lado del cuadrado: "))
    return lado

def calcular_area(lado):
    return lado ** 2

def mostrar_resultado(area):
    print(f"El área del cuadrado es: {area:.2f} unidades cuadradas.\n")

def main():
    while True:
        print("=== CÁLCULO DEL ÁREA DE UN CUADRADO ===")
        lado = leer_datos()
        area = calcular_area(lado)
        mostrar_resultado(area)
        if input("¿Desea calcular otro? (s/n): ").lower() != 's':
            break
    print("Programa finalizado.")

main()

