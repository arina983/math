n = 3
matr = [
    [-4, 1, 2, 4],
    [2, -1, 3, 1],
    [1, 3, 2, 8]
]
print("\nвведенная матрица: ")
for m in matr:
    print(m)

def matrix():
    del_count = 0
    ymn_count = 0
    for c in range(n - 1):
        if matr[c][c] == 0:
            print("Ошибка: деление на ноль")
            return
        for l in range(n - 1, c, -1):
            multiplier = matr[l][c] / matr[c][c]
            del_count += 1
            for k in range(c, n + 1):
                matr[l][k] = matr[l][k] - multiplier * matr[c][k]
                ymn_count += 2
    print("\nтреугольная матрица:")
    for r in matr:
        print([f"{x:6.2f}" for x in r])
    x = [0] * n
    for i in range(n - 1, -1, -1):
        if matr[i][i] == 0:
            print("Ошибка: деление на ноль")
            return
        sum = 0
        for j in range(i + 1, n):
            sum += matr[i][j]* x[j]
            ymn_count += 2
        x[i] = (matr[i][n] - sum) / matr[i][i]
        del_count += 1

    print("\nрешение: ")
    for i in range(n):
        print(f"x{i+1} = {x[i]:.2f}")
    print(f"количество операций: делений: {del_count}, умножений/сложений {ymn_count}")

def mod_matrix():
    del_count = 0
    ymn_count = 0
    m = [row[:] for row in matr]
    for i in range(n):
        k = i
        for j in range(i + 1, n):
            if abs(m[j][i]) > abs(m[k][i]):
                k = j
        if k != i:
            for col in range(i, n + 1):
                m[i][col], m[k][col] = m[k][col], m[i][col]
    for c in range(n - 1):
        if m[c][c] == 0:
            print("Ошибка: деление на ноль")
            return
        for l in range(c + 1, n):
            multiplier = m[l][c] / m[c][c]
            del_count += 1
            for k in range(c, n + 1):
                m[l][k] = m[l][k] - multiplier * m[c][k]
                ymn_count += 2
    x = [0] * n
    for i in range(n - 1, -1, -1):
        if m[i][i] == 0:
            print("Ошибка: деление на ноль")
            return
        sum_m = 0
        for j in range(i + 1, n):
            sum_m += m[i][j]* x[j]
            ymn_count += 2
        x[i] = (m[i][n] - sum_m) / m[i][i]
        del_count += 1

    print("\nрешение: ")
    for i in range(n):
        print(f"x{i+1} = {x[i]:.2f}")
    print(f"количество операций: делений: {del_count}, умножений/сложений {ymn_count}")

v = int(input("введите способ решения матрицы: 1 - обычный / 2 - модифицированный\n"))
if v == 1:
    matrix()
elif v == 2:
    mod_matrix()
else:
    print("неверный выбор")

print("\n\nТеоретические значения количества операций:")
teor_del =  n*(n-1)//2 + n
print(f"Количество делений: {teor_del}")
teor_ymn = 0
for c in range(n-1):
    teor_ymn += (n - c - 1) * (n - c + 1) * 2
for i in range(n-1, -1, -1):
    teor_ymn += (n - i - 1) * 2
print(f"Количество сложений и умножений: {teor_ymn}")