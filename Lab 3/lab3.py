import numpy as np
import matplotlib.pyplot as plt


N0 = 32
Omega0 = (2 * np.pi) / N0
n = np.arange(N0)
r_axis = np.arange(N0)
omega_axis = r_axis * Omega0 


H_r = np.zeros(N0)
H_r[0:5] = 1    
H_r[28:32] = 1   

x1_n = 4 * np.cos(np.pi * n / 8)
x2_n = 4 * np.cos(np.pi * n / 3)


def compute_dtfs(x):
    X = np.zeros(N0)
    for r in range(N0):
        X[r] = (1/N0) * np.sum(x * np.cos(r_axis[r] * Omega0 * n))
    return X

def compute_idtfs(X):
    x_new = np.zeros(N0)
    for i in range(N0):
        x_new[i] = np.sum(X * np.cos(r_axis * Omega0 * n[i]))
    return x_new

X1_r = compute_dtfs(x1_n)
Y1_r = X1_r * H_r
y1_n = compute_idtfs(Y1_r)

X2_r = compute_dtfs(x2_n)
Y2_r = X2_r * H_r
y2_n = compute_idtfs(Y2_r)

fig, axs = plt.subplots(3, 2, figsize=(14, 10))

axs[0, 0].stem(omega_axis, H_r)
axs[0, 0].set_title('Filter Frequency Response H[r]')
axs[0, 0].set_xlabel('Frequency')
axs[0, 0].set_ylabel('H[r]')
axs[0, 0].grid(True)

axs[1, 0].stem(n, x1_n)
axs[1, 0].set_title('Input Signal x1[n] pi/8')
axs[1, 0].grid(True)

axs[1, 1].stem(n, y1_n)
axs[1, 1].set_title('Output Signal y1[n]')
axs[1, 1].grid(True)

axs[2, 0].stem(n, x2_n)
axs[2, 0].set_title('Input Signal x2[n] pi/3')
axs[2, 0].grid(True)

axs[2, 1].stem(n, y2_n)
axs[2, 1].set_title('Output Signal y2[n] ')
axs[2, 1].grid(True)

plt.tight_layout()
plt.show()