import math
import numpy as np
#Se pide al usuario el número de filas de la matriz A
filasA = int(input("Número de filas de la matriz A: "))
matriz_A = []
for i in range(1, filasA + 1):
    fila = list(map(float, input(f"Ingresa la fila {i} separando sus elementos con espacios: ").split()))
    matriz_A.append(fila)
A = np.array(matriz_A) #La lista se convierte en un arreglo de numpy
#Cálculo del mínimo y máximo de la matriz A usando numpy
minimo=np.min(A)
maximo=np.max(A)    
print(f"El mínimo de la matriz A es: {minimo}")
print(f"El máximo de la matriz A es: {maximo}")