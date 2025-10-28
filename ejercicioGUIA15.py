#...funcion para buscar el area de un paralelograma.... .....
def leer_datos():
    base = float(input("Ingrese la base del paralelogramo: "))
    altura = float(input("Ingrese la altura del paralelogramo: "))
    return base, altura

def calcular_area(base, altura):
    return base * altura

def mostrar_resultado(area):
    print(f"El área del paralelogramo es: {area:.2f} unidades cuadradas.\n")

def main():
    while True:
        print("=== CÁLCULO DEL ÁREA DE UN PARALELOGRAMO ===")
        base, altura = leer_datos()
        area = calcular_area(base, altura)
        mostrar_resultado(area)
        if input("¿Desea calcular otro área? (s/n): ").lower() != 's':
            break
    print("Programa finalizado.")

main()

