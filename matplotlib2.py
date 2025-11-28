import matplotlib.pyplot as plt
import numpy as np
import math
#Para evitar los puntos donde la funcion no existe
x1 = np.linspace(-10, -2.01, 1000)
x2 = np.linspace(-1.99, 1.99, 1000)
x3 = np.linspace(2.01, 10, 1000)
# funciones con los 3 intervalos de x
y1 = ((3 ** x1 ) + 7)/(x1**2 - 4)
y2 = ((3 ** x2 ) + 7)/(x2**2 - 4)
y3 = ((3 ** x3 ) + 7)/(x3**2 - 4)
#se crean las graficas
plt.plot(x1, y1, color='darkslateblue', label = 'función y=3^x+7 / x^2-4')  
plt.plot(x2, y2, color='darkslateblue')
plt.plot(x3, y3, color='darkslateblue')
#lineas para marcar las asintotas verticales y horizontales
plt.axvline(-2, color='cadetblue', linestyle=':', label='asintota vertical x = -2')
plt.axvline( 2, color='cadetblue', linestyle=':', label='asintota vertical x = 2')
plt.plot([-10, 0], [0, 0], color='brown', linestyle=':', label='asintota horizontal y = 0')
#se ajusta para lo que se quiera ver
plt.xlim(-10,10)
plt.ylim(-50,50) 
#ejes y titulo 
plt.xlabel("x")
plt.ylabel("y")
plt.title("y=3^x+7 / x^2-4")
plt.grid() #cuadricula
plt.legend() #identificar cada función
plt.show() #muestra la gráfica

