import numpy as np
import random
import scipy.integrate as spi

def f(x):
    return x**2

a,b = 0,2

#Monte Carlo Integral

def monte_carlo_integral(func, a, b, n=1000000):
    samples = [random.uniform(a, b) for _ in range(n)]
    values = [func(x) for x in samples]
    return (b-a)* sum(values)/n

monte_result = monte_carlo_integral(f, a, b, 1000000)

#Scipy Integral quad
quad_result, error = spi.quad(f, a, b)

#Analytical desition
analytical_result = (b**3)/3 - (a**3)/3

print(f"Monte Carlo result: {monte_result}")
print(f"SciPy quad result: {quad_result} (error {error})")
print(f"Analytical result: {analytical_result}")