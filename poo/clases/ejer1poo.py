import math
class Ejercicio1():
    def __init__(self):
        self.dividendo = 0
        self.divisor = 0

    def leerDatos(self):
        print("\n Divisor de numeros")
        self.dividendo = float(input("Escriba el dividendo: "))
        self.divisor = float(input("Escriba el divisor: "))
       

    def calcularResultado(self):
        if self.divisor == 0:
            print('No se puede dividir por cero')
            return None
        else:
            if self.dividendo % self.divisor == 0.0: 
                print(f'La división es exacta. Cociente: {self.dividendo // self.divisor}')
            else:
                print(f'La división no es exacta. Cociente: {self.dividendo // self.divisor} Resto: {self.dividendo % self.divisor}')
                
    