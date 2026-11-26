# Câu 17: Tìm cực trị bằng Gradient Descent with Momentum
# Hàm mục tiêu tự xây dựng có "thung lũng" cong, hẹp (đa thức + logarit + mũ + phân thức):
#     f(x, y) = (x - 1)^2 / 2 + 10·(y - ln(1 + x^2))^2 + e^(-x)/2 + 1/(1 + y^2)
# Momentum (quả cầu nặng – Polyak):  v_(k+1) = β·v_k - α·∇f(w_k),  w_(k+1) = w_k + v_(k+1)
# So sánh với Gradient Descent thường (β = 0) cùng tốc độ học α.
import math
import os


def f(x, y):
    return (x - 1) ** 2 / 2 + 10 * (y - math.log(1 + x * x)) ** 2 + math.exp(-x) / 2 + 1 / (1 + y * y)


def grad(x, y):
    r = y - math.log(1 + x * x)
    gx = (x - 1) + 20 * r * (-2 * x / (1 + x * x)) - math.exp(-x) / 2
    gy = 20 * r - 2 * y / (1 + y * y) ** 2
    return gx, gy


def toi_uu(x, y, alpha, beta, eps=1e-6, max_lap=20000):
    vx = vy = 0.0
    duong, lich_su = [(x, y)], []
    for k in range(max_lap):
        gx, gy = grad(x, y)
        chuan = math.hypot(gx, gy)
        lich_su.append(chuan)
        if chuan < eps:
            return x, y, k, duong, lich_su
        if not math.isfinite(chuan) or chuan > 1e8:
            return x, y, -1, duong, lich_su
        vx, vy = beta * vx - alpha * gx, beta * vy - alpha * gy
        x, y = x + vx, y + vy
        duong.append((x, y))
    return x, y, max_lap, duong, lich_su


if __name__ == "__main__":
    print("=== CÂU 17: GRADIENT DESCENT WITH MOMENTUM ===")
    s = input("Điểm xuất phát x0 y0 (Enter = -1.5 2.5): ").strip()
    x0, y0 = (float(t) for t in s.split()) if s else (-1.5, 2.5)
    s = input("Tốc độ học α và hệ số quán tính β (Enter = 0.04 0.7): ").strip()
    alpha, beta = (float(t) for t in s.split()) if s else (0.04, 0.7)

    xm, ym, km, duong_m, ls_m = toi_uu(x0, y0, alpha, beta)
    if km < 0 or km == 20000:
        raise SystemExit(f"Kết quả: Momentum không hội tụ với α = {alpha}, β = {beta}")
    print(f"Kết quả: cực tiểu tại (x*, y*) = ({xm:.6f}, {ym:.6f}), f* = {f(xm, ym):.6f}")
    xg, yg, kg, duong_g, ls_g = toi_uu(x0, y0, alpha, 0.0)     # GD thường, chỉ dùng để vẽ hình so sánh

    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        import numpy as np
        fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 4.8))
        X, Y = np.meshgrid(np.linspace(-2, 2.5, 300), np.linspace(-0.5, 3, 300))
        a1.contour(X, Y, np.vectorize(f)(X, Y), levels=np.geomspace(0.6, 60, 22), cmap="Greys", linewidths=0.8)
        a1.plot(*zip(*duong_g), ".-", color="#999999", ms=2, lw=0.8, label=f"GD thường ({kg} bước)")
        a1.plot(*zip(*duong_m), ".-", color="#1f5fbf", ms=2, lw=1.2, label=f"Momentum ({km} bước)")
        a1.scatter([xm], [ym], color="#c0392b", s=60, zorder=4, label="cực tiểu")
        a1.set_title("Đường đi trên các đường mức")
        a1.legend()
        a2.semilogy(ls_g, color="#999999", label="GD thường")
        a2.semilogy(ls_m, color="#1f5fbf", label=f"Momentum β = {beta}")
        a2.axhline(1e-6, color="#c0392b", ls="--", lw=0.8)
        a2.set_xlabel("vòng lặp k")
        a2.set_ylabel("||∇f||")
        a2.set_title("Tốc độ hội tụ")
        a2.legend()
        thu_muc = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "hinh")
        os.makedirs(thu_muc, exist_ok=True)
        fig.savefig(os.path.join(thu_muc, "cau17_momentum.png"), dpi=130, bbox_inches="tight")
    except ImportError:
        pass
