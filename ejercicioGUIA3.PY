#......funcion para calcular el area de un rectangulo....
def rectangulo(self,rectangulo,longuitud):
   self.rectangulo = rectangulo
   self.longuitud = longuitud
   
def determinaraderectangulo(self):
   return (self.rectangulo* self.longuitud) / 2

def main():
   while True:
      print(" menu de rectangulo ")
      print("1) determinar el area de un rectangulo")
      print("2) salir ")
      opcion = input("escoje una opcion: ")

      if opcion == "1":
         base = float(input("determinar area de rectangulo: "))
         altura = float(input("ingresar la lomguitud dada:"))
         figura = rectangulo(rectangulo, new_func())
         print(f"el area del rectangulo es:{figura.calcular_rectangulo()}")
      elif opcion == "2":
         print("fin de ejecucion")
      else:
         print("no existe esa opcion ")

def new_func():
    return any()
         

if __name__ == "__main__":
   main()