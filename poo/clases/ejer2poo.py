import math
class Ejercicio2():
    def __init__(self):
        self.a = 0
        self.b = 0
    
    def leerDatos(self):
        print('ECUACIÓN A X + B = 0')
        self.a = float(input('Escriba el valor del coeficiente a: '))
        self.b = float(input('Escriba el valor del coeficiente b: '))
        return self.a,self.b

    def calcularResultado(self):
        if self.a == 0 and self.b == 0:
            print('Todos los números son solución')
            return None
        else:
            if self.a == 0:
                print('La ecuación no tiene solución')
                return None
            else:
                x = -self.b / self.a
                print(f'La ecuación tiene una solución: {x}')
                
   