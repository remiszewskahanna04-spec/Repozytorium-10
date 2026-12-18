import numpy as np
import matplotlib.pyplot as plt

Cd = 0.47
p = 1.225
kaliber = 0.00556
Sd = np.pi * (kaliber / 2) ** 2
m = 4.0
opor = Cd * p * Sd / 2 * m
g = 9.81

x = np.array([0, 1.5])
