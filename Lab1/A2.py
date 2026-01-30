import numpy as np
import matplotlib.pyplot as plt
from scipy import signal
x = np.arange(-10, 70)



step=lambda x:np.heaviside(x,1)-np.heaviside(x-10,1)


#plt.stem(x, 5*np.exp(x/8)*step(x), 'b', markerfmt='bo' , label='step') # I
#plt.stem(x, 5*np.exp((3*x)/8)*step(3*x), 'b', markerfmt='bo' , label='step') # II
plt.stem(x, 5*np.exp((x/3)/8)*step(x/3), 'b', markerfmt='bo' , label='step') # III

plt.margins(0.1, 0.1)
plt.xlabel('n')
plt.ylabel('x(n)')
plt.grid(True)
plt.legend()
plt.show()




