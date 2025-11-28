import numpy as np
A = np.array([
    [11, 7, -1],
    [-3, 5, 2],  
    [4, 2, -2]
])
B = np.array ([
    [1, 1, 1],  
    [10, 3, -5],
    [-6, -10, -3]   
])
#Al ser A y B arreglos de numpy, se pueden realizar operaciones entre ellos directamente
res1 = 2*B + 3*A
res2 = (B + 2*A)**2
res3 = (A ** 2) + 3*B
#Se imprimen los resultados
print("Resultado de 2B + 3A:")
print(res1)
print("Resultado de (B + 2A)^2:")
print(res2)
print("Resultado de A^2 + 3B:")
print(res3)