def f(x):
    return x ** 2 - 6 * x

a = 0
b = 10
eps = 10 ** -8

def golden_section(f, a, b, eps, ver=True):
    alpha1 = 0.382
    alpha2 = 0.618
    step = 1

    λ1 = a + alpha1 * (b - a)
    λ2 = a + alpha2 * (b - a)
    f1 = f(λ1)
    f2 = f(λ2)
    x_prev = (a + b) / 2

    if ver:
        segment = f"[{a:.10f}, {b:.10f}]"
        print("   i           a                b                Отрезок")
        print("---------------------------------------------------------------------")
        print(f"   {0:<6}  {a:<14.8f}  {b:<14.8f}  {segment}")

    while True:
        if f1 > f2:
            a = λ1
            λ1 = λ2
            f1 = f2
            λ2 = a + alpha2 * (b - a)
            f2 = f(λ2)
        else:
            b = λ2
            λ2 = λ1
            f2 = f1
            λ1 = a + alpha1 * (b - a)
            f1 = f(λ1)

        new_segment = f"[{a:.8f}, {b:.8f}]"
        x_current = (a + b) / 2

        if ver:
            print(f"   {step:<6}  {a:<14.8f}  {b:<14.8f}  {new_segment}")
        if abs(x_current - x_prev) < eps:
            break

        x_prev = x_current
        step += 1
    x_min = (a + b) / 2
    f_min = f(x_min)

    if ver:
        print(f"x_min = {x_min:.10f}\nf(x_min) = {f_min:.10f}")
    return x_min, f_min

golden_section(f, a, b, eps)