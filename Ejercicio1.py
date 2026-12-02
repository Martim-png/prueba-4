from functools import reduce
from operator import sub
from operator import mul
import numpy as np

def suma(lista_numeros):
    return sum(lista_numeros)

def resta(lista_numeros): 
    return reduce(sub, lista_numeros)

def multiplicacion(lista_numeros):
    return reduce(mul, lista_numeros)

def division(lista_numeros):
    res = np.divide(lista_numeros[0], lista_numeros[1:])

try:
    lista_numeros = []
    cont = 0
    print("Bienvenido a la calculadora de 4 operaciones")
    print("1) Suma")
    print("2) Resta")
    print("3) multiplicacion")
    print("4) Division")

    opcion = int(input("Ingrese una opcion:\n"))
    while (opcion < 1 or opcion > 4):
        print("Opcion invalida")
        opcion = int(input("Ingrese la opcion:\n"))

    cantidad_numeros = int(input("Ingrese la cantidad de numeros a operar: \n"))
    while (cantidad_numeros < 2):
        print("cantidad invalida")
        cantidad_numeros = int(input("Ingrese la cantidad de numeros a operar: \n"))

    for cont in range(cantidad_numeros):
        print("Iteracion ", cont+1)
        numero = int(input("Ingrese el numero\n"))
        lista_numeros.append(numero)


    match opcion:
        case 1:
            print("el resultado de la suma es: ", suma(lista_numeros))

        case 2:
            print("el resultado de la resta es: ", resta(lista_numeros))

        case 3:
            print("el resultado de la multiplicacion es: ", multiplicacion(lista_numeros))

        case 4:
            print("el resultado de la division es: ", division(lista_numeros))
except:
    print("Ha ocurrido un error")