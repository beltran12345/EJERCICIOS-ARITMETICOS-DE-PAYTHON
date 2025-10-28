#......funcion para calcular area de triangulo....
def triagulo(self,base,altura):
   self.base = base
   self.altura = altura
   
def calcular_area(self):
   return (self.base * self.altura) / 2

def main():
   while True:
      print(" menu del triagulo ")
      print("1) calcular triangulo")
      print("2) salir ")
      opcion = input("es coje una opcion: ")

      if opcion == "1":
         base = float(input("ingresa la base del triangulo: "))
         altura = float(input("ingresa la altura del triangulo"))
         figura = triagulo(base, altura)
         print(f"el area del triangullo es:{figura.calcular_area()}")
      elif opcion == "2":
         print("fin de ejecucion")
      else:
         print("no existe esa opcion ")
         

if __name__ == "__main__":
   main()