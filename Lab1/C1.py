import numpy as np
import matplotlib.pyplot as plt
D, G, H = 0, 3, 0 
"""
Performs causal N-point maximum filtering.
x: input signal vector
N: window size (scalar)
"""
def max_filter(x, N):
    M = len(x)
    y = np.zeros(M)
    # Loop starts from index N-1 because we need N points to look back
    for n in range(N - 1, M):
        # Extract window: current point n and the N-1 previous points
        window = x[n - (N - 1) : n + 1]
        # Use np.amax to find the highest value in the current window
        y[n] = np.amax(window)
    return y
# Generate signal
n = np.arange(45)  # Create time index from 0 to 44 (Length 45)
x = np.cos((np.pi * n) / (D + 1)) # Calculate the basic cosine wave component
# Add the discrete unit impulses (Kronecker deltas)
# -delta[n - (G+1)] creates a downward spike at index G+1
if G + 1 < 45: x[G + 1] -= 1
# +delta[n - (H+1)] creates an upward spike at index H+1
if H + 1 < 45: x[H + 1] += 1
# Plotting
N_vals = [4, 8, 12]
fig, axes = plt.subplots(3, 1, figsize=(10, 12))
for i, N in enumerate(N_vals):
    y = max_filter(x, N)
    axes[i].stem(n, x, linefmt='C0--', markerfmt='C0o', label='Input x[n]')
    axes[i].plot(n, y, 'r', linewidth=2, label=f'Filtered (N={N})')
    axes[i].set_title(f'N-Point Max Filter with N={N}')
    axes[i].legend()
    axes[i].grid(True)
plt.tight_layout()
plt.show()