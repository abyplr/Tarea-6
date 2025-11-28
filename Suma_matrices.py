#se pide al usuario el número de filas de la matriz A
filasA = int(input("Número de filas de la matriz A: "))
matriz_A = [] #lista vacía para almacenar las filas de la matriz A
#ciclo para ingresar cada fila de la matriz A
for i in range(1, filasA + 1):
    fila = list(map(float, input(f"Ingresa la fila {i} separando sus elementos con espacios: ").split()))
    matriz_A.append(fila)
#se pide al usuario el número de filas de la matriz B
filasB = int(input("Número de filas de la matriz B: "))
matriz_B = [] #lista vacía para almacenar las filas de la matriz B
#ciclo para ingresar cada fila de la matriz B
for i in range(1, filasB + 1):
    fila = list(map(float, input(f"Ingresa la fila {i} separando sus elementos con espacios: ").split()))
    matriz_B.append(fila)
#Se verifica si las matrices tienen las mismas dimensiones
if len(matriz_A) == len(matriz_B) and len(matriz_A[0]) == len(matriz_B[0]):
   #se define la función para sumar las matrices
    def sumar_matrices(A, B):
        resultado = []
        for f in range(len(A)):
            nueva_fila = []
            for c in range(len(A[0])):
                nueva_fila.append(A[f][c] + B[f][c])
            resultado.append(nueva_fila)
        return resultado
    resultado = sumar_matrices(matriz_A, matriz_B)
    print("Suma de matrices:")
    #se imprime el resultado de la suma de las matrices (para no repetir simbolos)
    for i in range(len(matriz_A)):
        if i != 1:
            print(f"{matriz_A[i]}    {matriz_B[i]}    {resultado[i]}")
        else:
            print(f"{matriz_A[i]} +  {matriz_B[i]} =  {resultado[i]}")
else: #si las matrices no tienen las mismas dimensiones se muestra un mensaje de error
    print("Las matrices no se pueden sumar.")
