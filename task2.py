
import numpy as np
import matplotlib.pyplot as plt
import scipy.integrate as spi

# Функція, яку інтегруємо
def f(x):
    return x ** 2

# Межі інтегрування
a = 0
b = 2

# Метод Монте-Карло
N = 100000
x_rand = np.random.uniform(a, b, N)
y_rand = np.random.uniform(0, f(b), N)
under_curve = y_rand < f(x_rand)
area_estimate = (b - a) * f(b) * np.sum(under_curve) / N

# Аналітичне значення (через SciPy)
integral_analytic, error = spi.quad(f, a, b)

# Вивід результатів
print(f"Метод Монте-Карло: {area_estimate}")
print(f"Аналітичне значення: {integral_analytic}")
print(f"Абсолютна похибка: {abs(area_estimate - integral_analytic)}")

# Побудова графіку
x = np.linspace(-0.5, 2.5, 400)
y = f(x)

fig, ax = plt.subplots()
ax.plot(x, y, 'r', linewidth=2)
ix = np.linspace(a, b)
iy = f(ix)
ax.fill_between(ix, iy, color='gray', alpha=0.3)
ax.set_xlim([x[0], x[-1]])
ax.set_ylim([0, max(y) + 0.1])
ax.set_xlabel('x')
ax.set_ylabel('f(x)')
ax.axvline(x=a, color='gray', linestyle='--')
ax.axvline(x=b, color='gray', linestyle='--')
ax.set_title('Інтеграл f(x) = x^2 від 0 до 2')
plt.grid()
plt.show()
