import gaus
import matplotlib.pyplot as plt
import numpy as np

class Complex:
    def __init__(self, re=0.0, im=0.0):
        self.re = float(re)
        self.im = float(im)

    def __add__(self, other):
        if isinstance(other, (int, float)):
            return Complex(self.re + other, self.im)
        return Complex(self.re + other.re, self.im + other.im)

    def __radd__(self, other):
        return self + other

    def __sub__(self, other):
        if isinstance(other, (int, float)):
            return Complex(self.re - other, self.im)
        return Complex(self.re - other.re, self.im - other.im)

    def __mul__(self, other):
        if isinstance(other, (int, float)):
            return Complex(self.re * other, self.im * other)
        return Complex(self.re*other.re - self.im*other.im,
                       self.re*other.im + self.im*other.re)

    def __rmul__(self, other):
        return self * other

    def __truediv__(self, other):
        if isinstance(other, (int, float)):
            return Complex(self.re / other, self.im / other)
        den = other.re**2 + other.im**2
        return Complex((self.re*other.re + self.im*other.im) / den,
                       (self.im*other.re - self.re*other.im) / den)

    def __rtruediv__(self, other):
        return Complex(other) / self

    def __repr__(self):
        sign = '+' if self.im >= 0 else ''
        return f"{self.re:.6f}{sign}{self.im:.6f}i"

def c_exp(z):
    if isinstance(z, (int, float)):
        return Complex(math.exp(z), 0.0)
    re_part = math.exp(z.re)
    return Complex(re_part * math.cos(z.im), re_part * math.sin(z.im))

def f(x):
    return 1.0/x

def trig_interpolation(x_nodes, y_nodes, x):
    n = len(x_nodes)
    x0 = x_nodes[0]
    h = (x_nodes[-1] - x0) / (n - 1)
    T = n * h

    j_min = -n//2 + 1
    j_max = n//2

    A = {}
    for j in range(j_min, j_max + 1):
        s = Complex(0, 0)
        for k in range(n):
            arg = -2 * math.pi * k * j / n
            s = s + Complex(y_nodes[k]) * c_exp(Complex(0, arg))
        A[j] = s / n

    s = Complex(0, 0)
    for j, aj in A.items():
        arg = 2 * math.pi * j * (x - x0) / T
        s = s + aj * c_exp(Complex(0, arg))

    return s

x0 = 1.0
h_step = 1.0
n = 2

x_nodes = [x0 + i * h_step for i in range(n)]
y_nodes = [f(x) for x in x_nodes]

print("Значения тригонометрической интерполяции")
x_eval = [1.0, 2.0, 3.0, 4.0, 5.0, 6.0]
for x in x_eval:
    y = trig_interpolation(x_nodes, y_nodes, x)
    print(f"y({x:.1f}) = {y.re:.6f} + {y.im:.1f}i")

num_points = 3000
x_min = 0.5
x_max = 7.5

x_plot = np.linspace(x_min, x_max, num_points)

re_ys = []
im_ys = []
orig_ys = []

for x in x_plot:
    y = trig_interpolation(x_nodes, y_nodes, x)
    re_ys.append(y.re)
    im_ys.append(y.im)
    orig_ys.append(f(x))

all_y = orig_ys + re_ys + im_ys
valid_y = [y for y in all_y if not math.isnan(y) and not math.isinf(y)]

ymin = min(valid_y)
ymax = max(valid_y)
dy = ymax - ymin
ymin -= 0.15 * dy
ymax += 0.15 * dy

plt.figure(figsize=(12, 7))

plt.plot(x_plot, orig_ys, label="Исходная функция y = 10/x", color="yellow", linewidth=2.2)
plt.plot(x_plot, re_ys,   label="Вещественная часть (Re)",   color="green", linewidth=2)
plt.plot(x_plot, im_ys,   label="Мнимая часть (Im)",         color="red",   linewidth=2)

plt.scatter(x_nodes, y_nodes, color="black", s=80, zorder=5, label="Узлы интерполяции")

plt.xlim(x_min, x_max)
plt.ylim(ymin, ymax)

plt.title('Тригонометрическая интерполяция функции ', fontsize=14)
plt.legend()
plt.grid(True, alpha=0.4)

plt.tight_layout()
plt.show()