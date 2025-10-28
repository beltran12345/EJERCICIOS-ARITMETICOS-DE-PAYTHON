#...funcion para determinar el volumen de un prisma triangular.... .....


def leer_datos():
    base = float(input("Ingrese la base del triángulo: "))
    altura_triangulo = float(input("Ingrese la altura del triángulo: "))
    longitud = float(input("Ingrese la longitud del prisma: "))
    return base, altura_triangulo, longitud

def calcular_volumen(base, altura_triangulo, longitud):
    area_base = (base * altura_triangulo) / 2
    return area_base * longitud

def mostrar_resultado(volumen):
    print(f"El volumen del prisma triangular es: {volumen:.2f} unidades cúbicas.\n")

def main():
    while True:
        print("=== CÁLCULO DEL VOLUMEN DE UN PRISMA TRIANGULAR ===")
        base, altura_triangulo, longitud = leer_datos()
        volumen = calcular_volumen(base, altura_triangulo, longitud)
        mostrar_resultado(volumen)
        if input("¿Desea calcular otro volumen? (s/n): ").lower() != 's':
            break
    print("Programa finalizado.")

main()

