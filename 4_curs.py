import gaus

EPS = 1e-8
A = 0.0
B = 1.0
YA = 0.0
YB_DERIVATIVE = 3
MAX_ITER = 150
K_MIN = -1000.0
K_MAX = 1000.0

def f(x, y, yp):
    return yp + math.exp(x)

def rk2_time_step(x, y, yp, h):
    F = [yp, f(x, y, yp)]
    y_half = y + (h / 2) * F[0]
    yp_half = yp + (h / 2) * F[1]
    y_new = y + h * yp_half
    yp_new = yp + h * f(x + h / 2, y_half, yp_half)
    return y_new, yp_new

def rk2_derivative_step(x, y, yp, h):
    F = [yp, f(x, y, yp)]
    y_star = y + h * F[0]
    yp_star = yp + h * F[1]
    y_new = y + (h / 2) * (F[0] + yp_star)
    yp_new = yp + (h / 2) * (F[1] + f(x + h, y_star, yp_star))
    return y_new, yp_new

def rk4_step(x, y, yp, h):
    k1y, k1yp = yp, f(x, y, yp)
    k2y = yp + (h / 2) * k1yp
    k2yp = f(x + h / 2, y + (h / 2) * k1y, yp + (h / 2) * k1yp)
    k3y = yp + (h / 2) * k2yp
    k3yp = f(x + h / 2, y + (h / 2) * k2y, yp + (h / 2) * k2yp)
    k4y = yp + h * k3yp
    k4yp = f(x + h, y + h * k3y, yp + h * k3yp)
    y_new = y + (h / 6) * (k1y + 2 * k2y + 2 * k3y + k4y)
    yp_new = yp + (h / 6) * (k1yp + 2 * k2yp + 2 * k3yp + k4yp)
    return y_new, yp_new

def shoot(method, k_guess, h, n_steps):
    x, y, yp = A, YA, k_guess
    for _ in range(n_steps):
        step_h = min(h, B - x)
        y, yp = method(x, y, yp, step_h)
        x += step_h
    return y, yp

def get_optimal_h(method, order):
    h_cur = 0.1
    n_cur = 10
    factor = (2 ** order) - 1
    k_test = 1.0
    while True:
        _, yp_h = shoot(method, k_test, h_cur, n_cur)
        _, yp_h2 = shoot(method, k_test, h_cur / 2, n_cur * 2)
        error = abs(yp_h - yp_h2) / factor
        if error < EPS:
            return h_cur
        h_cur /= 2
        n_cur *= 2
        if h_cur < 1e-7: return h_cur

def find_k(method, h, n_steps):
    left, right = K_MIN, K_MAX
    for it in range(MAX_ITER):
        mid = (left + right) / 2.0
        _, yp_end = shoot(method, mid, h, n_steps)
        error = yp_end - YB_DERIVATIVE

        if abs(error) < EPS:
            return mid

        _, yp_left = shoot(method, left, h, n_steps)
        if (yp_left - YB_DERIVATIVE) * error < 0:
            right = mid
        else:
            left = mid
        if (right - left) < 1e-13: break
    return (left + right) / 2.0

def print_table(method, method_name, order):
    print(f"\n{'='*80}")
    print(f"МЕТОД: {method_name}")

    h = get_optimal_h(method, order)
    n = math.ceil((B - A) / h)
    best_k = find_k(method, h, n)

    print(f"h = {h:.8f}")
    print(f"{'i':>4} {'x':>12} {'y':>20} {'y\'':>20}")
    print("-" * 75)

    x, y, yp = A, YA, best_k
    print(f"{0:>4} {x:>12.8f} {y:>20.10f} {yp:>20.10f}")

    for i in range(1, n + 1):
        step_h = min(h, B - x)
        y, yp = method(x, y, yp, step_h)
        x += step_h
        print(f"{i:>4} {x:>12.8f} {y:>20.10f} {yp:>20.10f}")

    print("-" * 75)
    print(f"y'(1) = {yp:.10f}")
    print(f"y'(0) = {best_k:.10f}")
    print(f"{'='*80}\n")

if __name__ == "__main__":
    print_table(rk4_step, "РК4", 4)
    print_table(rk2_derivative_step, "РК2 по производной", 2)