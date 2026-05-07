import gaus

matrix = [[10, -2, 3, 4], [2, -10, 1, -8], [2, 1, 10, 21]]
n = 3
for m in matrix:
    print(m)

b = [0] * n
C = [[0] * n for _ in range(n)]

def privedenie_matr():
    for i in range(n):
        diag = matrix[i][i]
        b[i] = matrix[i][n] / diag
        for j in range(n):
            if j != i:
                C[i][j] = matrix[i][j] / diag

def mpi():
    x = [0.0] * n
    print("Метод простых итераций")
    print("Шаг  0:   0.000   0.000   0.000")

    for it in range(1, N+1):
        x_n = [0.0] * n
        for i in range(n):
            s = 0.0
            for j in range(n):
                s += C[i][j] * x[j]
            x_n[i] = b[i] - s
        x = x_n
        print(f"Шаг {it:2d}:  {x[0]:.3f}  {x[1]:.3f}  {x[2]:.3f}")
    return x


def zeidel():
    x = [0.0] * n
    print("Метод Зейделя")
    print("Шаг  0:   0.000   0.000   0.000")

    for it in range(1, N+1):
        x_n = [0.0] * n
        for i in range(n):
            s = 0.0
            for j in range(n):
                if j < i:
                    s += C[i][j] * x_n[j]
                elif j > i:
                    s += C[i][j] * x[j]
            x_n[i] = b[i] - s
        x = x_n
        print(f"Шаг {it:2d}:  {x[0]:.3f}  {x[1]:.3f}  {x[2]:.3f}")
    return x
privedenie_matr()
print("\nМатрица C: ")
for r in C:
    print(r)
print("Вектор b:", b)

eps = 10**(-4)

norm_C_inf = 0.0
for i in range(n):
    row_sum = 0.0
    for j in range(n):
        row_sum += abs(C[i][j])
    norm_C_inf = max(norm_C_inf, row_sum)

norm_B_inf = max(abs(val) for val in b)

arg = eps * (1 - norm_C_inf) / norm_B_inf
N = math.log(arg) / math.log(norm_C_inf)
N = math.ceil(N)

print(f"Оценочное число итераций: {N}\n")

v = int(input("выберите способ решения (1-МПИ / 2-Зейдель) "))
if v == 1:
    mpi()
elif v == 2:
    zeidel()
else:
    print("неверный выбор")