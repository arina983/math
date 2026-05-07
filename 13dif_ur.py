import gaus

EPS = 1e-6
X_END = 1

def f(x, y, yp):
    return (math.exp(x) + y + yp)/3

def rk2_time_step(x, y, yp, h):
    F_xi = [yp, f(x, y, yp)]
    y_star_half = y + (h / 2) * F_xi[0]
    yp_star_half = yp + (h / 2) * F_xi[1]
    y_new = y + h * yp_star_half
    yp_new = yp + h * f(x + h / 2, y_star_half, yp_star_half)
    return y_new, yp_new

def rk2_derivative_step(x, y, yp, h):
    F_xi = [yp, f(x, y, yp)]
    y_star = y + h * F_xi[0]
    yp_star = yp + h * F_xi[1]
    y_new = y + (h / 2) * (F_xi[0] + yp_star)
    yp_new = yp + (h / 2) * (F_xi[1] + f(x + h, y_star, yp_star))
    return y_new, yp_new

def rk4_step(x, y, yp, h):
    k1_y = yp
    k1_yp = f(x, y, yp)
    k2_y = yp + (h / 2) * k1_yp
    k2_yp = f(x + h / 2, y + (h / 2) * k1_y, yp + (h / 2) * k1_yp)
    k3_y = yp + (h / 2) * k2_yp
    k3_yp = f(x + h / 2, y + (h / 2) * k2_y, yp + (h / 2) * k2_yp)
    k4_y = yp + h * k3_yp
    k4_yp = f(x + h, y + h * k3_y, yp + h * k3_yp)

    y_new = y + (h / 6) * (k1_y + 2 * k2_y + 2 * k3_y + k4_y)
    yp_new = yp + (h / 6) * (k1_yp + 2 * k2_yp + 2 * k3_yp + k4_yp)
    return y_new, yp_new

def zapusk(method, x_start, y_start, yp_start, h_cur, n_cur):
    x, y, yp = x_start, y_start, yp_start
    for _ in range(n_cur):
        y, yp = method(x, y, yp, h_cur)
        x += h_cur
    return y

def double_counting(method, method_name, order):
    h_cur = 0.1
    n_cur = 10
    factor = 3 if order == 2 else 15
    x0, y0, yp0 = 1.0, 2.0, 3.0

    while True:
        y_h = zapusk(method, x0, y0, yp0, h_cur, n_cur)
        y_h2 = zapusk(method, x0, y0, yp0, h_cur / 2, n_cur * 2)

        diff = abs(y_h - y_h2)

        if diff < factor * EPS:
            error = diff / factor
            y_corr = y_h2 + (y_h2 - y_h) / factor
            final_h = h_cur
            break

        h_cur /= 2
        n_cur *= 2

    print(f"\n{method_name} (EPS = {EPS:.1e})")
    print("y'' = -y")
    print(f"{'№':>5} {'x':>14} {'y':>18} {'y\'':>18} {'h':>14}")
    print("-" * 92)

    x = 0.0
    y = 1.0
    yp = 1.0
    step_num = 0
    h = final_h

    print(f"{0:>5} {x:>14.8f} {y:>18.8f} {yp:>18.8f} {h:>14.8f}")

    while x < X_END - 1e-10:
        y_new, yp_new = method(x, y, yp, h)

        if x + h > X_END:
            h = X_END - x

        x += h
        y = y_new
        yp = yp_new
        step_num += 1
        print(f"{step_num:>5} {x:>14.8f} {y:>18.8f} {yp:>18.8f} {h:>14.8f}")

    print(f"\nПоследний шаг h ≈ {final_h:.8f}")
    print("-" * 92 + "\n")

if __name__ == "__main__":
    double_counting(rk2_time_step, "РК2 (усреднение по времени)", 2)
    double_counting(rk2_derivative_step, "РК2 (усреднение по производной)", 2)
    double_counting(rk4_step, "РК4", 4)