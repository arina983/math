def F1(x,y):
    return x + y**2 - 4

def F2(x,y):
    return x**2/y - 3

def f1x(x,y):
     return 1

def f1y(x,y):
    return 2 *y

def f2x(x,y):
    return 2*x/y

def f2y(x,y):
    return -x**2 / y**2

def W(x, y):
    return [
        [f1x(x,y ), f1y(x, y)],
        [f2x(x,y ), f2y(x, y)]
    ]

def F(x, y):
    return [F1(x, y), F2(x, y)]

x0 = 2.0
y0 = 1.0

def newton_system_2d(x0, y0, eps=0.00000001, max_iter=10):
    print("\nМодифицированный метод Ньютона с вычислением обратной матрицы")
    x, y = x0, y0

    for k in range(max_iter):
        f = F(x, y)
        J = W(x, y)
        det = J[0][0] * J[1][1] - J[0][1] * J[1][0]
        minors = [[J[1][1], -J[1][0]], [-J[0][1], J[0][0]]]
        trans = [[minors[0][0], minors[1][0]], [minors[0][1], minors[1][1]]]
        J_del = [[trans[0][0] / det, trans[0][1] / det], [trans[1][0] / det, trans[1][1] / det]]

        delta_x = J_del[0][0] * f[0] + J_del[0][1] * f[1]
        delta_y = J_del[1][0] * f[0] + J_del[1][1] * f[1]

        x_new = x - delta_x
        y_new = y - delta_y

        print(f"Шаг {k + 1}: x = {x_new:.6f}, y = {y_new:.6f}")
        if abs(x_new - x) < eps and abs(y_new - y) < eps:
            x, y = x_new, y_new
            break

        x, y = x_new, y_new

    print(f"Результат: x = {x:.8f}, y = {y:.8f}\n")
    return x, y

def gauss(A, b):
    n = 2
    for i in range(n):
        for j in range(i + 1, n):
            c = - (A[j][i] / A[i][i])
            for k in range(i, n):
                A[j][k] = A[j][k] + c * A[i][k]

            b[j] = b[j] + c * b[i]
    x = [0.0] * 2
    for i in range(n - 1, -1, -1):
        s = b[i]
        for j in range(i + 1, n):
            s -= A[i][j] * x[j]
        x[i] = s / A[i][i]
    return x

def newton_gauss(x0, y0, eps=0.000001, max_iter=10):
    print("\nМетод Ньютона с решением СЛАУ методом Гаусса")
    x, y = x0, y0

    for k in range(max_iter):
        f = F(x, y)
        J = W(x, y)
        neg_f = [-f[0], -f[1]]
        delta = gauss(J, neg_f)
        dx, dy = delta

        x = x + dx
        y = y + dy

        print(f"Шаг {k+1:2d}:  x = {x:.8f}   y = {y:.8f}")
        if abs(dx) < eps and abs(dy) < eps:
            break
    print(f"Результат: x = {x:.8f}, y = {y:.8f}\n")
    return x, y

solution = newton_system_2d(x0, y0)
x, y = newton_gauss(x0, y0)
