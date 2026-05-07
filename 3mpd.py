print("Уравнение: x² - x - 1 = 0")

eps = float(input("Введите точность ε = "))
a = float(input("Введите a = "))
b = float(input("Введите b = "))

def f(x):
    return x**2 - x - 7
def f_p(x):
    return 2*x - 1

def mpd(a, b, eps):
    if f(a) * f(b) >= 0:
        print("Функция не меняет знак на интервале [a, b]")
    else:
        n = 0
        current_half = (b - a) / 2.0
        while current_half >= eps:
            n += 1
            c = (a + b) / 2
            fc = f(c)
            fraction = f"1/{2 ** n}"
            print(f"Итерация {n:2d}:  c = {c:.10f}   f(c) = {fc:+.10f}   половина длины = {fraction} = {current_half:.10f}")

            if f(a) * fc < 0:
                b = c
            else:
                a = c
            current_half = (b - a) / 2.0
        root = (a + b) / 2
        final_half_str = f"{current_half:.10f}".rstrip("0").rstrip(".")
        if current_half < eps:
            final_half_str = f"{current_half:.2e}"

    print("Результат метода половинного деления")
    print(f"  Корень:          {root:.10f}")
    print(f"  Итераций:        {n}")
    print(f"  Точность достигнута:   {final_half_str}  <  {eps}")
    print(f"  Последний интервал: [{a:.10f}, {b:.10f}]")

def m_hord(a, b, eps):
    if f(a) * f(b) >= 0:
        print("Функция не меняет знак на интервале [a, b]")
        return
    n = 0
    max_iter = 3
    while abs(b - a) >= eps and n < max_iter:
        n += 1
        c = (a * f(b) - b * f(a)) / (f(b) - f(a))
        fc = f(c)

        print(f"Итерация {n:2d}:  x = {c:.10f}   f(x) = {fc:+.10f}")

        if f(a) * fc < 0:
            b = c
        else:
            a = c

    root = c

    print("\nРезультат метода хорд")
    print(f"  Корень:          {root:.10f}")
    print(f"  Итераций:        {n}")
    print(f"  Достигнутая точность:   {abs(b - a):.2e}  ≤  {eps}")
    print(f"  Последний интервал: [{a:.10f}, {b:.10f}]")

def m_newton(x0, eps):
    n = 0
    max_iter = 6
    x = x0
    while n < max_iter:
        n += 1
        fx = f(x)
        fpx = f_p(x)
        x_n =  x - fx/fpx
        print(f"Итерация {n:2d}:  x = {x_n:.10f}   f(x) = {fx:.10f}")
        if abs(x_n - x) < eps:
            print("\nРезультат метода Ньютона")
            print(f"  Корень:          {x_n:.10f}")
            print(f"  Итераций:        {n}")
            print(f"  |Δx| = {abs(x_n - x):.10f}  <  {eps}")
            return

        x = x_n

    print("Достигнуто максимальное число итераций")

v = int(input("введите метод решения (1 - МПД / 2 - метод хорд / 3 - метод Ньютона): "))
if v == 1:
    mpd(a,b, eps)
elif v == 2:
    m_hord(a,b, eps)
elif v == 3:
    x0 = float(input("Введите начальное приближение x0 = "))
    m_newton(x0, eps)
else:
    print('неверный выбор')