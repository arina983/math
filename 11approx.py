import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return x ** 2

x0 = 0.0
n = 3
h = 1

def g0(x):
    return 1

def g1(x):
    return 1 / (1 + x)

def g2(x):
    return np.sqrt(x)

def g3(x):
    return x

def g4(x):
    return np.sin(x)
def g5(x):
    return np.pow(x, 3)

x_nodes = np.array([x0 + i * h for i in range(n + 1)])
y_nodes = f(x_nodes)

print("Узлы аппроксимации:")
print(f"{'x':>7} {'y':>10}")
for xi, yi in zip(x_nodes, y_nodes):
    print(f"{xi:8.4f} {yi:10.4f}")

basis = [g0, g1, g2, g3, g4, g5]
k = len(basis) - 1

C = np.zeros((k + 1, k + 1))
D = np.zeros(k + 1)

for p in range(k + 1):
    for j in range(k + 1):
        s = 0.0
        for xi in x_nodes:
            s += basis[j](xi) * basis[p](xi)
        C[p][j] = s

for p in range(k + 1):
    s = 0.0
    for xi, yi in zip(x_nodes, y_nodes):
        s += yi * basis[p](xi)
    D[p] = s

print("\nСистема уравнений МНК:")
for i in range(k + 1):
    row = " + ".join([f"{C[i][j]:.4f} * a{j}" for j in range(k + 1)])
    print(f"{row} = {D[i]:.4f}")

def gauss(A, B):
    n = len(B)
    A = [list(row) for row in A]
    B = list(B)

    for i in range(n):
        for j in range(i + 1, n):
            c = - (A[j][i] / A[i][i])
            for k in range(i, n):
                A[j][k] = A[j][k] + c * A[i][k]
            B[j] = B[j] + c * B[i]

    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        s = B[i]
        for j in range(i + 1, n):
            s -= A[i][j] * x[j]
        x[i] = s / A[i][i]
    return x

A = gauss(C, D)

print("\nРешение:")
for i, a in enumerate(A):
    print(f"a{i} = {a:.6f}")

def g_approx(x):
    return sum(A[j] * basis[j](x) for j in range(k + 1))

margin = 0.15
x_smooth = np.linspace(x_nodes.min(), x_nodes.max(), 200)
y_original_smooth = f(x_smooth)
y_approx_smooth = g_approx(x_smooth)
x_min, x_max = x_nodes.min(), x_nodes.max()
y_min = min(y_original_smooth.min(), y_approx_smooth.min())
y_max = max(y_original_smooth.max(), y_approx_smooth.max())
x_range = x_max - x_min
y_range = y_max - y_min

x_lim_min = x_min - margin * x_range
x_lim_max = x_max + margin * x_range
y_lim_min = y_min - margin * y_range
y_lim_max = y_max + margin * y_range

plt.figure(figsize=(10, 6))
plt.plot(x_smooth, y_original_smooth, 'y-', linewidth=2, label='Исходная функция f(x)')
plt.plot(x_smooth, y_approx_smooth, 'orange', linewidth=2, label='Аппроксимирующая функция g(x)')
plt.plot(x_nodes, y_nodes, 'ro', markersize=8, label='Узлы аппроксимации')

plt.xlim(x_lim_min, x_lim_max)
plt.ylim(y_lim_min, y_lim_max)
plt.title('Аппроксимация', fontsize=12)
plt.legend(loc='best')
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()