import random as ra
import numpy as np
#Solicita al usuario el tamaño de la matriz T
filas = int(input("Ingrese el número de filas de la matriz T: "))
columnas = int(input("Ingrese el número de columnas de la matriz T: "))
#ciclo para validar las dimensiones de la matriz T
while True:
    if filas < 3 or columnas > 5:
        print("El número de filas debe ser mayor o igual a 3 y el número de columnas menor o igual a 5. Intente de nuevo.")
        filas = int(input("Ingrese el número de filas de la matriz T: "))
        columnas = int(input("Ingrese el número de columnas de la matriz T: "))
    elif filas != columnas:
        print("La matriz no es cuadrada. Intente de nuevo.")
        filas = int(input("Ingrese el número de filas de la matriz T: "))
        columnas = int(input("Ingrese el número de columnas de la matriz T: "))
    else:
        break
#se define la función para crear la matriz T con números aleatorios
def crear_matriz(filas, columnas):
    matriz = []
    for i in range(filas):
        fila = [ra.randint(0, 1000) for j in range(columnas)]
        matriz.append(fila)
    return matriz    
#se crea la matriz T   
matriz_T = crear_matriz(filas, columnas)
#Se muestra la matriz
print("Matriz T generada aleatoriamente:")
for fila in matriz_T:
    print(fila)
#Se muestra la primera fila invertida
print("Primera fila de la matriz T invertida:")
print(matriz_T[0][::-1])
#lista vacia para la columna invertida
colum_invertida = []
#se agrega el primer elemento a la lista
for fila in matriz_T:
    colum_invertida.append(fila[0])
colum_invertida.reverse()
print("Primera columna de la matriz T invertida:")
#se imprime la columna invertida    
for elemento in colum_invertida:
    print(elemento)
#Primer y ultimo elemento de la matriz
prim_elem =matriz_T[0][0]
ult_elem =matriz_T[-1][-1]
print(f"El primer elemento de la matriz T es: {prim_elem}")
print(f"El último elemento de la matriz T es: {ult_elem}")
#Valor máximo y minimo de la matriz
maximo = max(max(fila) for fila in matriz_T)
print(f"El máximo valor de la matriz T es: {maximo}")
minimo = min(min(fila) for fila in matriz_T)
print(f"El mínimo valor de la matriz T es: {minimo}")
#Suma de la primera fila
suma_fila= sum(matriz_T[0])
suma_ultima_col = 0 # para acumular la suma
#ciclo para lla suma de la última columna
for i in range(filas):
    suma_ultima_col += matriz_T[i][-1]
sumat= suma_fila + suma_ultima_col
print(f'La suma de los valores de la primera fila y la última columna es: {sumat}')
#Se obtiene la diagonal principal usando numpy
diag = np.diagonal(matriz_T)
#se imprime el promedio de la diagonal principal con numpy
promd = np.mean(diag) 
print(f"El promedio de los elementos de la diagonal principal es: {round(promd,3)}")
#Se obtiene la traza con numpy
traza = np.trace(matriz_T)
print(f"La traza de la matriz T es: {traza}")
#Suma de los elementos pares recorriendo por filas
suma_pares = 0
for fila in matriz_T:
    for elem in fila:
        if elem % 2 == 0:
            suma_pares += elem
print(f"La suma de los elementos pares de la matriz T es: {suma_pares}")
#Suma de los elementos impares recorrirendo por columnas
suma_impares = 0
for j in range(columnas):
    for i in range(filas):
        if matriz_T[i][j] % 2 != 0:
            suma_impares += matriz_T[i][j]
print(f"La suma de los elementos impares de la matriz T es: {suma_impares}")
#promedio de cada fila
for i in range(filas):
    suma = 0
    for elem in matriz_T[i]:
        suma += elem
    promediof = suma / columnas
    print("Promedio fila", i+1, ":", round(promediof, 3))
#promedio de cada columna
for j in range(columnas):
    suma = 0
    for i in range(filas):
        suma += matriz_T[i][j]
    promedioc = suma / filas
    print("Promedio columna", j+1, ":", round(promedioc, 3))
#se invierte la matriz y se obtiene la diagonal usando numpy
matriz_T.reverse()
ant_diag = np.diagonal(matriz_T)
print("Los elementos de la antidiagonal son:")
#se imprime desde el ultimo elemento al primero
print(ant_diag[::-1])
#se obtiene el ´promedio de la antidiagonal
prom_ant_diag = sum(ant_diag) / len(ant_diag)
print(f"El promedio de los elementos de la antidiagonal es: {round(prom_ant_diag,3)}")

