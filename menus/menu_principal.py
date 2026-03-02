from ejercicios.ejercicio1 import ejercicio_1
from ejercicios.ejercicio2 import ejercicio_2
from resueltos.ejercicio3 import ejercicio_3
#ref clase
from poo.clases.ejer1poo import Ejercicio1
from poo.clases.ejer2poo import Ejercicio2
from poo.clases.ejer3poo import Ejercicio3
#ref carpeta carpeta clase

def menuPrincipal():
    while True:
        print("\n ::Menu::")
        print("1. Ejercicio 1")
        print("2. Ejercicio 2")
        print("3. Ejercicio 3")
        print("5. Salir")
        op = int(input("Ingrese la opción deseada: "))
        match(op):
            case 1:
                #ejercicio_1
                #crear objeto de la clase
                e1 = Ejercicio1()
                e1.leerDatos()
                e1.calcularResultado()
                e1.mostrarResultado()
                
                
            case 2: 
                #ejercicio_2
                e2 = Ejercicio2()
                e2.leerDatos()
                e2.calcularResultado()
                
            case 3:
                #ejercicio_3
                e3 = Ejercicio3
                e3.leerDatos()
                e3.calcular_conversion()
                
            case 4:
                print("Hasta pronto")
                break
            case 5:
                print("Ingrese un dato válido")