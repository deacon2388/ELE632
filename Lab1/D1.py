
import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

def signal_stats(x):
    x1 = np.array(x)
    
    # energy calc
    energy = np.sum(np.abs(x1)**2)
    
    # power calc
    N = len(x1)
    if N == 0:
        return 0.0, 0.0
        
    power = energy / N
    return energy, power
x1 = [-9,-6,-3, 0, 3, 6, 9]
E1, P1 = signal_stats(x1)
print(f"Energy: {E1}")  
print(f"Power:  {P1}")   
