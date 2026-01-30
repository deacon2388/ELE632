#I = 0 - 1% interest
#D = 0 - P = $1000

import numpy as np
import matplotlib.pyplot as plt
from scipy import signal
r = 0.01 # interest rate
P = [0]*12 # principle amount
P[0] = 1000
n = np.arange(0, 12)
y = (1+r)*P[0]


# no deposit made

for i in range(12):
    plt.stem(n, y(i), 'r', markerfmt='ro' , label='step')

plt.margins(0.1, 0.1)
plt.xlabel('n')
plt.ylabel('x(n)')
plt.grid(True)
plt.legend()
plt.show()
