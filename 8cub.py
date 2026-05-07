import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return np.sqrt(x)

def gauss(A, b):
    n = len(b)
    for i in range(n):
        for j in range(i + 1, n):
            c = - (A[j][i] / A[i][i])
            for k in range(i, n):
                A[j][k] = A[j][k] + c * A[i][k]

            b[j] = b[j] + c * b[i]
    x = [0.0] * 10
    for i in range(n - 1, -1, -1):
        s = b[i]
        for j in range(i + 1, n):
            s -= A[i][j] * x[j]
        x[i] = s / A[i][i]
    return x

def cubic_spline(xs, ys):
    n = len(xs) - 1
    h = [xs[i] - xs[i - 1] for i in range(1, n + 1)]

    C = np.zeros((n - 1, n - 1))
    d = np.zeros(n - 1)

    for i in range(1, n):
        if i - 2 >= 0:
            C[i - 1][i - 2] = h[i - 1] / 6
        C[i - 1][i - 1] = (h[i - 1] + h[i]) / 3
        if i <= n - 2:
            C[i - 1][i] = h[i] / 6
        d[i - 1] = (ys[i + 1] - ys[i]) / h[i] - (ys[i] - ys[i - 1]) / h[i - 1]

    M_i = gauss(C.tolist(), d.tolist())
    M = [0.0] + list(M_i) + [0.0]
    return M

def S(x, xs, ys, M):
    n = len(xs) - 1
    if x < xs[0] or x > xs[-1]:
        return None

    for i in range(1, n + 1):
        if xs[i - 1] <= x <= xs[i]:
            h = xs[i] - xs[i - 1]
            a = (xs[i] - x) / h
            b = (x - xs[i - 1]) / h

            return (M[i - 1] * a ** 3 * h ** 2 / 6 +
                    M[i] * b ** 3 * h ** 2 / 6 +
                    (ys[i - 1] - M[i - 1] * h ** 2 / 6) * a +
                    (ys[i] - M[i] * h ** 2 / 6) * b)
    return None

x0 = 0.5
h_step = 1.0
n = 3

xs = [x0 + i * h_step for i in range(n + 1)]
ys = [f(x) for x in xs]

M = cubic_spline(xs, ys)

points = 3000
xmin = min(xs)
xmax = max(xs)
dx = xmax - xmin

plot_xmin = max(0.2, xmin - 0.15 * dx)
plot_xmax = xmax + 0.15 * dx

x_plot = np.linspace(plot_xmin, plot_xmax, points)

y_func = [f(x) for x in x_plot]
y_spline = [S(x, xs, ys, M) if S(x, xs, ys, M) is not None else np.nan
            for x in x_plot]

valid_spline = [y for y in y_spline if not np.isnan(y)]
all_y = y_func + valid_spline + ys

ymin = min(all_y)
ymax = max(all_y)
dy = ymax - ymin
ymin -= 0.15 * dy
ymax += 0.15 * dy

plt.figure(figsize=(10, 6))

plt.plot(x_plot, y_func, label="f(x) = 1/x", color="red", linewidth=2)
plt.plot(x_plot, y_spline, label="Кубический сплайн", color="yellow", linewidth=2.5)

plt.scatter(xs, ys, color="black", s=80, zorder=5, label="Узлы интерполяции")

plt.xlim(plot_xmin, plot_xmax)
plt.ylim(ymin, ymax)

plt.legend()
plt.grid(True, alpha=0.4)

plt.tight_layout()
plt.show()

x_test = 1.0
print(f"\nЗначение кубического сплайна в x = {x_test}")
print(f"f(x)      = {f(x_test):.5f}")
print(f"S(x)      = {S(x_test, xs, ys, M):.5f}")
print(f"Погрешность = {abs(f(x_test) - S(x_test, xs, ys, M)):.10f}")