def f(x):
    return 1 / x

def trapezoidal_rule(a, b, n):
    h = (b - a) / n
    x = [a + i * h for i in range(n + 1)]
    y = [f(xi) for xi in x]
    print("Численное интегрирование: формула трапеции\n")
    total = 0.0
    for i in range(n):
        step_int = h * (y[i] + y[i + 1]) / 2
        print(f"{step_int:.4f}")
        total += step_int
    print(f"\n{total:.12f}")
    M2 = 2.0
    M4 = 24.0
    E_usech_simp = (b - a) * h ** 4 / 180 * M4
    E_usech_max = -(b - a) * h ** 2 / 12 * M2
    print("Погрешности:")
    print(f"E_усеч = {E_usech_max:.6f}")
    print(f"E_окр = {E_usech_simp:.6f}")

def simpson_rule(a, b, n):
    if n % 2 != 0:
        n += 1
    h = (b - a) / n
    x = [a + i * h for i in range(n + 1)]
    y = [f(xi) for xi in x]
    print("Численное интегрирование: формула Симпсона\n")
    total = 0.0
    for i in range(0, n, 2):
        step_int = (x[i+2] - x[i]) * (y[i] + 4*y[i+1] + y[i+2]) / 6
        print(f" {step_int:.4f}")
        total += step_int
    print(f"\n {total:.12f}")
    print("Погрешности:")
    epsilon = 0.00005
    E_okr = (b - a) * epsilon
    E_usech = (b - a) * epsilon
    print(f"E_окр = {E_okr:.5f}")
    print(f"E_усеч = {E_usech:.5f}")

def calc_trapezoidal(a, b, n):
    h = (b - a) / n
    x = [a + i * h for i in range(n + 1)]
    y = [f(xi) for xi in x]
    total = (y[0] + y[-1]) / 2.0
    for i in range(1, n):
        total += y[i]
    return total * h

def calc_simpson(a, b, n):
    if n % 2 != 0:
        n += 1
    h = (b - a) / n
    x = [a + i * h for i in range(n + 1)]
    y = [f(xi) for xi in x]
    total = y[0] + y[-1]
    for i in range(1, n):
        if i % 2 == 1:
            total += 4 * y[i]
        else:
            total += 2 * y[i]
    return total * h / 3

if __name__ == "__main__":
    a = 1.0
    b = 2.0
    n = 10
    eps = 10 ** -12

    n_trap = n
    while True:
        I_h = calc_trapezoidal(a, b, n_trap)
        I_h2 = calc_trapezoidal(a, b, 2 * n_trap)
        if abs(I_h - I_h2) < 3 * eps:
            h_trap = (b - a) / n_trap
            break
        n_trap *= 2

    print("Метод трапеций")
    print(f"Число шагов (n) : {n_trap}")
    print(f"Длина шага (h)  : {h_trap:.12f}\n")

    n_simp = n
    while True:
        I_h = calc_simpson(a, b, n_simp)
        I_h2 = calc_simpson(a, b, 2 * n_simp)
        if abs(I_h - I_h2) < 15 * eps:
            h_simp = (b - a) / n_simp
            break
        n_simp *= 2

    print("Метод Симпсона")
    print(f"Число шагов (n) : {n_simp}")
    print(f"Длина шага (h)  : {h_simp:.12f}")

    trapezoidal_rule(a, b, n)
    simpson_rule(a, b, n)