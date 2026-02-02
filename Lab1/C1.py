import numpy as np
import matplotlib.pyplot as plt
from scipy import signal
D = 0 
G = 3 
H = 0 


def max_filter(x, N):
    M = len(x)
    y = np.zeros(M)
    
    for n in range(N - 1, M):
        
        window = x[n - (N - 1) : n + 1]
        
        y[n] = np.amax(window)
    return y

n = np.arange(45) 
x = np.cos((np.pi * n) / (D + 1)) 

if G + 1 < 45: x[G + 1] -= 1

if H + 1 < 45: x[H + 1] += 1

N_vals = [4, 8, 12]
fig, axes = plt.subplots(3, 1, figsize=(10, 12))
for i, N in enumerate(N_vals):
    y = max_filter(x, N)
    axes[i].stem(n, x, linefmt='C0--', markerfmt='C0o', label='Input x[n]')
    axes[i].plot(n, y, 'r', linewidth=2, label=f'Filtered (N={N})')
    axes[i].set_title(f'N={N}')
    axes[i].legend()
    axes[i].grid(True)
plt.tight_layout()
plt.show()