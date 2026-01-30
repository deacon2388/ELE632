import numpy as np
import matplotlib.pyplot as plt
from scipy import signal
x = np.arange(-10, 10)

imp = signal.unit_impulse(20, 13)

step=np.heaviside(x+1,1)

step1=np.heaviside(x,1)

step2=np.heaviside(x-3,1)

step3=np.heaviside(-x,1)

#plt.stem(x, imp,'r', markerfmt='ro' ,label='impulse') # I
#plt.stem(x, step ,'g', markerfmt='go' , label='step') # II
#plt.stem(x, np.cos(x)*step1, 'b', markerfmt='bo' , label='step') # III
#plt.stem(x, np.cos(x-3)*step2, 'b', markerfmt='bo' , label='step') # IV
plt.stem(x, np.cos(-x)*step3, 'b', markerfmt='bo' , label='step') # V

plt.margins(0.1, 0.1)
plt.xlabel('n')
plt.ylabel('x(n)')
plt.grid(True)
plt.legend()
plt.show()




