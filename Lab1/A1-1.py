import numpy as np
import matplotlib.pyplot as plt
from scipy import signal
x = np.arange(-10, 10)

imp = signal.unit_impulse(20, 13)

step=np.heaviside(x,1)

plt.stem(x, imp,'b', markerfmt='bo' ,label='impulse')
plt.stem(x, step ,'g', markerfmt='go' , label='step')
plt.margins(0.1, 0.1)
plt.xlabel('n')
plt.ylabel('x(n)')
plt.grid(True)
plt.legend()
plt.show()




