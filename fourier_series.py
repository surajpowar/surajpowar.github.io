"""Approximate x² + cos(exp(x)) on [-π, π] with a Fourier series."""
import numpy as np
from scipy.integrate import quad
import matplotlib.pyplot as plt


def f(x):
    return x**2 + np.cos(np.exp(x))


x = np.linspace(-np.pi, np.pi, 2000)
series = np.full_like(x, quad(f, -np.pi, np.pi)[0] / (2 * np.pi))
for k in range(1, 15):
    a = quad(lambda t: f(t) * np.cos(k * t), -np.pi, np.pi)[0] / np.pi
    b = quad(lambda t: f(t) * np.sin(k * t), -np.pi, np.pi)[0] / np.pi
    series += a * np.cos(k * x) + b * np.sin(k * x)

plt.plot(x, series, label="Fourier approximation")
plt.plot(x, f(x), "r--", label="Original function")
plt.legend()
plt.show()
