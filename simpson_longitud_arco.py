"""
Script para calcular longitud de arco usando Simpson
Cálculo II - Ingeniería IA / Robótica
"""

import numpy as np

def rapidez(t):
    return np.sqrt(1 + 9*t**2 + np.sin(t)**2)

a = 0
b = 3
n = 1000

h = (b - a) / n

suma = rapidez(a) + rapidez(b)

for i in range(1, n):
    t = a + i*h
    if i % 2 == 0:
        suma += 2 * rapidez(t)
    else:
        suma += 4 * rapidez(t)

L = (h/3) * suma

print("Longitud aproximada de la curva:", L)
