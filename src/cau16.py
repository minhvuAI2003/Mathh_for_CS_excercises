# Câu 16: Tìm cực trị bằng phương pháp Gradient Descent
# Hàm mục tiêu tự xây dựng (mũ + đa thức + logarit + phân thức):
#     f(x, y) = e^(x/2) - 2x + (y - 1)^2 + ln(1 + (x - y)^2) + 4 / (2 + x^2 + y^2)
# Gradient Descent: (x, y)_(k+1) = (x, y)_k - α·∇f(x_k, y_k), dừng khi ||∇f|| < ε.
import math
import os


def f(x, y):
    return math.exp(x / 2) - 2 * x + (y - 1) ** 2 + math.log(1 + (x - y) ** 2) + 4 / (2 + x ** 2 + y ** 2)


def grad(x, y):
    u, r = x - y, 2 + x ** 2 + y ** 2
    gx = math.exp(x / 2) / 2 - 2 + 2 * u / (1 + u * u) - 8 * x / r ** 2
    gy = 2 * (y - 1) - 2 * u / (1 + u * u) - 8 * y / r ** 2
    return gx, gy


def gradient_descent(x, y, alpha, eps=1e-6, max_lap=20000):
    duong_di = [(x, y)]
    for k in range(max_lap):
        gx, gy = grad(x, y)
        chuan = math.hypot(gx, gy)
        if chuan < eps:
            return x, y, k, duong_di
        if not math.isfinite(chuan) or chuan > 1e8:
            return x, y, -1, duong_di       # phân kỳ
        x, y = x - alpha * gx, y - alpha * gy
        duong_di.append((x, y))
    return x, y, max_lap, duong_di


if __name__ == "__main__":
    print("=== CÂU 16: TÌM CỰC TRỊ BẰNG GRADIENT DESCENT ===")
    s = input("Điểm xuất phát x0 y0 (Enter = -2 3): ").strip()
    x0, y0 = (float(t) for t in s.split()) if s else (-2.0, 3.0)
    s = input("Tốc độ học α (Enter = 0.3): ").strip()
    alpha = float(s) if s else 0.3

    x, y, so_lap, duong = gradient_descent(x0, y0, alpha)
    if so_lap < 0 or so_lap == 20000:
        raise SystemExit(f"Kết quả: Gradient Descent không hội tụ với α = {alpha}")
    print(f"Kết quả: cực tiểu tại (x*, y*) = ({x:.6f}, {y:.6f}), f* = {f(x, y):.6f}")

    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        import numpy as np
        X, Y = np.meshgrid(np.linspace(-3, 4, 300), np.linspace(-1, 4, 300))
        Z = np.vectorize(f)(X, Y)
        fig, ax = plt.subplots(figsize=(7, 5))
        cs = ax.contour(X, Y, Z, levels=25, cmap="Greys", linewidths=0.8)
        ax.clabel(cs, fontsize=7)
        px, py = zip(*duong)
        ax.plot(px, py, "o-", color="#1f5fbf", ms=3, lw=1.2, label=f"đường đi GD (α = {alpha})")
        ax.scatter([x], [y], color="#c0392b", s=70, zorder=4, label=f"cực tiểu ({x:.4f}; {y:.4f})")
        ax.set_xlabel("x")
        ax.set_ylabel("y")
        ax.set_title("Gradient Descent trên đường mức của f(x, y)")
        ax.legend()
        thu_muc = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "hinh")
        os.makedirs(thu_muc, exist_ok=True)
        fig.savefig(os.path.join(thu_muc, "cau16_gd.png"), dpi=130, bbox_inches="tight")
    except ImportError:
        pass
