import numpy as np
#Se pide al usuario el número de filas de la matriz A
filasA = int(input("Número de filas de la matriz A: "))
matriz_A = []
for i in range(1, filasA + 1):
    fila = list(map(float, input(f"Ingresa la fila {i} separando sus elementos con espacios: ").split()))
    matriz_A.append(fila)
A = np.array(matriz_A) #La lista se convierte en un arreglo de numpy
#Se pide al usuario el número de filas de la matriz B
filasB = int(input("Número de filas de la matriz B: "))
matriz_B = []
for i in range(1, filasB + 1):
    fila = list(map(float, input(f"Ingresa la fila {i} separando sus elementos con espacios: ").split()))
    matriz_B.append(fila)
B = np.array(matriz_B) #La lista se convierte en un arreglo de numpy
#se verifica si las matrices tienen las mismas dimensiones
if A.shape == B.shape:
    resultado = A * B #Multiplicación entrada a entrada usando numpy
    print("Multiplicación entrada a entrada de matrices:")
    #para no repetir símbolos al imprimir
    if A.shape[0] != 1:
        for i in range(A.shape[0]):
            if i == 0:
                print(f"{A[i]}   *   {B[i]}   =   {resultado[i]}")
            else:
                print(f"{A[i]}       {B[i]}       {resultado[i]}")
    else:
        print(f"{A[0]} * {B[0]} = {resultado[0]}")
else:
    print("Las matrices no se pueden multiplicar.")