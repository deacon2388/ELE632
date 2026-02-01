#I = 0 - 1% interest
#D = 0 - P = $1000

import numpy as np
import matplotlib.pyplot as plt
from scipy import signal
r = 0.01 # interest rate
P = 1000 # principle amount

n = np.arange(0, 12)
j = 0
x = lambda n:P if n==0 else 100*n # C2 and C3

y = lambda n: x(n) if n==0 else (1+r)*y(n-1) #C2

#y = lambda n: x(n) if n==0 else (1+r)*y(n-1)+x(n) #C3

# no deposit made
for i in range(12):
    print(y(i))
    plt.stem(i, y(i), 'r', markerfmt='ro')

plt.margins(0.1, 0.1)
plt.xlabel('n')
plt.ylabel('x(n)')
plt.grid(True)
plt.show()
