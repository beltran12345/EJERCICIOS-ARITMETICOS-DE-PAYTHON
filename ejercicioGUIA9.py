  #...funcion para convertir el area de un trapecio con longuitus y altura......
  
def leer_datos():
    base_mayor = float(input("Ingrese la base mayor del trapecio: "))
    base_menor = float(input("Ingrese la base menor del trapecio: "))
    altura = float(input("Ingrese la altura del trapecio: "))
    return base_mayor, base_menor, altura

def calcular_area(base_mayor, base_menor, altura):
    area = ((base_mayor + base_menor) * altura) / 2
    return area

def mostrar_resultado(area):
    print(f"El área del trapecio es: {area:.2f} unidades cuadradas.\n")

def main():
    while True:
        print("=== CÁLCULO DEL ÁREA DE UN TRAPECIO ===")
        base_mayor, base_menor, altura = leer_datos()
        area = calcular_area(base_mayor, base_menor, altura)
        mostrar_resultado(area)
        opcion = input("¿Desea calcular otro trapecio? (s/n): ").lower()
        if opcion != 's':
            break
    print("Programa finalizado.")

main()