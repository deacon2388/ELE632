import numpy as np
import matplotlib.pyplot as plt
from scipy import signal
x = np.arange(-10, 35, 0.01)
xd = np.arange(-10, 35)


step=lambda x:np.heaviside(x,1)-np.heaviside(x-10,1)
stepd=lambda xd:np.heaviside(xd,1)-np.heaviside(xd-10,1)

plt.stem(x, 5*np.exp((x/3)/8)*step(x/3)) # III
plt.stem(xd, 5*np.exp((xd/3)/8)*stepd(xd/3), 'r', markerfmt='ro' , label='step') # III

plt.margins(0.1, 0.1)
plt.xlabel('n')
plt.ylabel('x(n)')
plt.grid(True)
plt.legend()
plt.show()




