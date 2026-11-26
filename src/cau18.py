# Câu 18: Tối ưu phi tuyến có ràng buộc bằng phương pháp nhân tử Lagrange tăng cường (Augmented Lagrangian)
# Bài toán tự xây dựng (3 biến, 1 ràng buộc đẳng thức, 1 ràng buộc bất đẳng thức):
#   min  f(x,y,z) = e^(x/2) + ln(1 + y^2) + (z - 3)^2/2 + 4/(1 + x^2 + y^2) + x·y/2
#   s.t. h(x,y,z) = x^2 + y^2 + z^2 - 9 = 0      (điểm nằm trên mặt cầu bán kính 3)
#        g(x,y,z) = z - x - 1 <= 0
# Hàm Lagrange tăng cường (dạng Powell–Hestenes–Rockafellar):
#   L_A = f + λ·h + (ρ/2)·h^2 + (1/(2ρ))·[max(0, μ + ρ·g)^2 - μ^2]
# Mỗi vòng ngoài: cực tiểu L_A theo (x,y,z) bằng BFGS tự cài đặt, rồi cập nhật
#   λ <- λ + ρ·h,  μ <- max(0, μ + ρ·g),  tăng ρ nếu vi phạm ràng buộc giảm chưa đủ nhanh.
import math
import os


def f(v):
    x, y, z = v
    return math.exp(x / 2) + math.log(1 + y * y) + (z - 3) ** 2 / 2 + 4 / (1 + x * x + y * y) + x * y / 2


def grad_f(v):
    x, y, z = v
    r2 = (1 + x * x + y * y) ** 2
    return [math.exp(x / 2) / 2 - 8 * x / r2 + y / 2,
            2 * y / (1 + y * y) - 8 * y / r2 + x / 2,
            z - 3]


def h(v):
    return v[0] ** 2 + v[1] ** 2 + v[2] ** 2 - 9


def grad_h(v):
    return [2 * v[0], 2 * v[1], 2 * v[2]]


def g(v):
    return v[2] - v[0] - 1


GRAD_G = [-1.0, 0.0, 1.0]


def L_A(v, lam, mu, rho):
    return f(v) + lam * h(v) + rho / 2 * h(v) ** 2 + (max(0.0, mu + rho * g(v)) ** 2 - mu * mu) / (2 * rho)


def grad_L_A(v, lam, mu, rho):
    a, b = lam + rho * h(v), max(0.0, mu + rho * g(v))
    return [gf + a * gh + b * gg for gf, gh, gg in zip(grad_f(v), grad_h(v), GRAD_G)]


def bfgs(F, G, x, tol=1e-8, max_lap=1000):
    """Cực tiểu không ràng buộc bằng BFGS + tìm bước Armijo (backtracking)."""
    n = len(x)
    H = [[float(i == j) for j in range(n)] for i in range(n)]
    gx = G(x)
    for lap in range(max_lap):
        if math.sqrt(sum(t * t for t in gx)) < tol:
            return x, lap
        d = [-sum(H[i][j] * gx[j] for j in range(n)) for i in range(n)]
        gd = sum(a * b for a, b in zip(gx, d))
        if gd >= 0:                         # không phải hướng giảm -> khởi động lại H
            H = [[float(i == j) for j in range(n)] for i in range(n)]
            d, gd = [-t for t in gx], -sum(t * t for t in gx)
        t, fx = 1.0, F(x)
        while F([a + t * b for a, b in zip(x, d)]) > fx + 1e-4 * t * gd and t > 1e-14:
            t /= 2
        if t <= 1e-14:                      # không giảm được nữa (đã chạm giới hạn làm tròn)
            return x, lap
        s = [t * b for b in d]
        if max(abs(b) for b in s) < 1e-13:    # bước quá nhỏ: đã hội tụ trong giới hạn làm tròn
            return x, lap
        x_moi = [a + b for a, b in zip(x, s)]
        g_moi = G(x_moi)
        yv = [a - b for a, b in zip(g_moi, gx)]
        sy = sum(a * b for a, b in zip(s, yv))
        if sy > 1e-14:                      # công thức cập nhật BFGS cho ma trận nghịch đảo Hessian
            r = 1 / sy
            Hy = [sum(H[i][j] * yv[j] for j in range(n)) for i in range(n)]
            yHy = sum(a * b for a, b in zip(yv, Hy))
            H = [[H[i][j] - r * (s[i] * Hy[j] + Hy[i] * s[j]) + (r * r * yHy + r) * s[i] * s[j]
                  for j in range(n)] for i in range(n)]
        x, gx = x_moi, g_moi
    return x, max_lap


def lagrange_tang_cuong(v, lam=0.0, mu=0.0, rho=10.0, eps=1e-9):
    vi_pham_cu, lich_su = float("inf"), []
    for k in range(1, 41):
        v, _ = bfgs(lambda t: L_A(t, lam, mu, rho), lambda t: grad_L_A(t, lam, mu, rho), v)
        hv, gv = h(v), g(v)
        vi_pham = max(abs(hv), abs(max(gv, -mu / rho)))
        lam, mu = lam + rho * hv, max(0.0, mu + rho * gv)
        lich_su.append(vi_pham)
        if vi_pham < eps:
            break
        if vi_pham > 0.25 * vi_pham_cu:
            rho = min(rho * 10, 1e8)
        vi_pham_cu = vi_pham
    return v, lam, mu, lich_su


if __name__ == "__main__":
    print("=== CÂU 18: TỐI ƯU CÓ RÀNG BUỘC – NHÂN TỬ LAGRANGE TĂNG CƯỜNG ===")
    s = input("Điểm xuất phát x y z (Enter = 0 0 0): ").strip()
    v0 = [float(t) for t in s.split()] if s else [0.0, 0.0, 0.0]
    v, lam, mu, lich_su = lagrange_tang_cuong(v0)
    print(f"Kết quả: (x*, y*, z*) = ({v[0]:.6f}, {v[1]:.6f}, {v[2]:.6f}), f* = {f(v):.6f}")

    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(figsize=(7, 4))
        ax.semilogy(range(1, len(lich_su) + 1), lich_su, "o-", color="#1f5fbf")
        ax.axhline(1e-9, color="#c0392b", ls="--", lw=0.8, label="ngưỡng dừng 1e-9")
        ax.set_xlabel("vòng lặp ngoài k")
        ax.set_ylabel("mức vi phạm ràng buộc")
        ax.set_title("Hội tụ của phương pháp Lagrange tăng cường")
        ax.grid(alpha=0.3)
        ax.legend()
        thu_muc = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "hinh")
        os.makedirs(thu_muc, exist_ok=True)
        fig.savefig(os.path.join(thu_muc, "cau18_alm.png"), dpi=130, bbox_inches="tight")
    except ImportError:
        pass
