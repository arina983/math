import numpy as np
import matplotlib.pyplot as plt
import gaus

def f(x):
    return 1/x

def lagrange(x, xs, ys):
    n = len(xs)
    P = 0
    for i in range(n):
        L = 1
        for j in range(n):
            if i != j:
                L *= (x - xs[j]) / (xs[i] - xs[j])
        P += ys[i] * L
    return P

def aitken(x, xs, ys):
    p = ys.copy()
    n = len(xs)
    for k in range(1, n):
        for i in range(n-k):
            p[i] = (p[i]*(x - xs[i+k]) - p[i+1]*(x - xs[i])) / (xs[i] - xs[i+k])
    return p[0]

def finite_differences(ys):
    n = len(ys)
    table = [ys]
    for k in range(1, n):
        prev = table[-1]
        curr = []
        for i in range(len(prev)-1):
            curr.append(prev[i+1] - prev[i])
        table.append(curr)
    return table

def newton_one(x, xs, diff_table, h):
    q = (x - xs[0]) / h
    result = diff_table[0][0]
    q_t = 1
    for i in range(1, len(xs)):
        q_t *= (q - (i-1))
        result += q_t * diff_table[i][0] / math.factorial(i)
    return result

def newton_two(x, xs, diff_table, h):
    q = (x - xs[-1]) / h
    result = diff_table[0][-1]
    q_t = 1
    for i in range(1, len(xs)):
        q_t *= (q + (i-1))
        result += q_t * diff_table[i][-1] / math.factorial(i)
    return result

x0 = 1
h = 1
n = 3

xs = [x0 + i*h for i in range(n+1)]
ys = [f(x) for x in xs]

diff_table = finite_differences(ys)

print("ТАБЛИЦА КОНЕЧНЫХ РАЗНОСТЕЙ")
print("x:", xs)
print("y:", ys)
print("\nКонечные разности:")
for i in range(len(diff_table)):
    print(f"Δ^{i}y: {diff_table[i]}")
print()

points = 3000

xmin = min(xs)
xmax = max(xs)

dx = xmax - xmin

xmin = max(0.2, xmin - 0.15*dx)
xmax += 0.15 * dx

x_plot = np.linspace(xmin, xmax, points)

y_func = [f(x) for x in x_plot]
y_lagr = [lagrange(x, xs, ys) for x in x_plot]
y_aitk = [aitken(x, xs, ys) for x in x_plot]
y_newton1 = [newton_one(x, xs, diff_table, h) for x in x_plot]
y_newton2 = [newton_two(x, xs, diff_table, h) for x in x_plot]

print("ВЫЧИСЛЕНИЯ В ТОЧКЕ x = 1.25")
x_test = 1.25

f_real = f(x_test)
p_lagrange = lagrange(x_test, xs, ys)
p_aitken = aitken(x_test, xs, ys)
p_newton1 = newton_one(x_test, xs, diff_table, h)
p_newton2 = newton_two(x_test, xs, diff_table, h)

print(f"Точка x = {x_test}")
print(f"Точное значение f(x) = {f_real:.10f}")
print()
print("Метод Лагранжа:")
print(f"  P(x) = {p_lagrange:.10f}")
print(f"  Погрешность = {abs(f_real - p_lagrange):.10f}")
print()
print("Метод Эйткена:")
print(f"  P(x) = {p_aitken:.10f}")
print(f"  Погрешность = {abs(f_real - p_aitken):.10f}")
print()
print("Ньютон (первая формула):")
print(f"  P(x) = {p_newton1:.10f}")
print(f"  Погрешность = {abs(f_real - p_newton1):.10f}")
print()
print("Ньютон (вторая формула):")
print(f"  P(x) = {p_newton2:.10f}")
print(f"  Погрешность = {abs(f_real - p_newton2):.10f}")
print()

all_y = y_func + y_lagr + y_newton1 + y_newton2 + ys + y_aitk

ymin = min(all_y)
ymax = max(all_y)

dy = ymax - ymin

ymin -= 0.15 * dy
ymax += 0.15 * dy

plt.figure()

plt.plot(x_plot, y_func, label="f(x)", color="blue")
plt.plot(x_plot, y_lagr, label="Lagrange", color="red")
plt.plot(x_plot, y_aitk, label="Aitken", color="yellow")
plt.plot(x_plot, y_newton1, label="Newton one", color="green")
plt.plot(x_plot, y_newton2, label="Newton two", color="orange")

plt.scatter(xs, ys, color="black", zorder=5)

plt.xlim(xmin, xmax)
plt.ylim(ymin, ymax)

plt.legend()
plt.grid()

plt.show()