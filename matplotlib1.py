import numpy as np
import matplotlib.pyplot as plt
#eje x
x = np.linspace(-5, 5, 5000)
#se eligen 3 valores =0, <0 y >0
C1 = -3
C2 = 3
C = 0  
#funciones para los 3 valores
y1 = (x - 1) + C * np.e ** (-x)
y2 = (x - 1) + C1 * np.e ** (-x)
y3 = (x - 1) + C2 * np.e ** (-x)
#se crea la grafica
plt.plot(x, y1, label='C = 0', color='midnightblue')
plt.plot(x, y2, label='C < 0', color='lightsteelblue')
plt.plot(x, y3, label='C > 0', color='cornflowerblue')
plt.legend() #para identificar cada curva
#titulo y nombre de los ejes
plt.title('Gráfica de la función diferencial y=(x-1)+Ce^-x', fontsize=18)
plt.xlabel('Eje X', fontsize=14)
plt.ylabel('Eje Y', fontsize=14)
plt.grid()
plt.show() #se muestra la grafica

