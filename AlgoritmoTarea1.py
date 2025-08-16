import numpy as np
import matplotlib.pyplot as plt

def iteracion(L=1, alpha=0.8, n_pasos=20):
    theta = np.pi/6 
    posiciones = [(0,0)]
    x, y = 0, 0
    
    for k in range(n_pasos):

        modulo = L * (alpha**k)
        angulo = k * theta
        
        dx = modulo * np.cos(angulo)
        dy = modulo * np.sin(angulo)
        
        x += dx
        y += dy
        posiciones.append((x,y))
    
    return np.array(posiciones)

pos = iteracion(L=1, alpha=0.8, n_pasos=30)

plt.plot(pos[:,0], pos[:,1], marker="o")
plt.title("Iteración vectorial con rotación de 30° y reducción por α")
plt.axis("equal")
plt.show()
