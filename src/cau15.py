# Câu 15: Tìm cực trị bằng phương pháp Newton
# Hàm mục tiêu tự xây dựng (kết hợp đa thức, phân thức, mũ, logarit):
#     f(x) = x^3/3 - 2x^2 + 3x/(x^2 + 1) + e^(x/3) + ln(x^2 + 1)
# Cực trị là nghiệm của f'(x) = 0. Newton: x_(k+1) = x_k - f'(x_k) / f''(x_k); dấu f'' cho biết loại cực trị.
import math
import os


def f(x):
    return x ** 3 / 3 - 2 * x ** 2 + 3 * x / (x ** 2 + 1) + math.exp(x / 3) + math.log(x ** 2 + 1)


def df(x):
    return (x ** 2 - 4 * x + 3 * (1 - x ** 2) / (x ** 2 + 1) ** 2
            + math.exp(x / 3) / 3 + 2 * x / (x ** 2 + 1))


def d2f(x):
    return (2 * x - 4 + (6 * x ** 3 - 18 * x) / (x ** 2 + 1) ** 3
            + math.exp(x / 3) / 9 + 2 * (1 - x ** 2) / (x ** 2 + 1) ** 2)


def newton(x0, eps=1e-12, max_lap=50):
    x = x0
    for k in range(max_lap):
        g, h = df(x), d2f(x)
        if h == 0:
            raise ZeroDivisionError("f''(x) = 0, Newton không thực hiện được")
        buoc = g / h
        x -= buoc
        if abs(buoc) < eps:
            return x, k + 1
        if abs(x) > 100:                    # bước nhảy quá xa: coi như phân kỳ
            return None, k + 1
    return None, max_lap


if __name__ == "__main__":
    print("=== CÂU 15: TÌM CỰC TRỊ BẰNG PHƯƠNG PHÁP NEWTON ===")
    s = input("Nhập các điểm xuất phát x0, cách nhau bởi dấu cách (Enter = 1 5 0): ").strip()
    diem_dau = [float(t) for t in s.split()] if s else [1.0, 5.0, 0.0]

    cuc_tri = []
    for x0 in diem_dau:
        x, so_lap = newton(x0)
        if x is None:
            print(f"Kết quả từ x0 = {x0}: phân kỳ")
            continue
        loai = "CỰC ĐẠI" if d2f(x) < 0 else "CỰC TIỂU" if d2f(x) > 0 else "chưa kết luận"
        print(f"Kết quả từ x0 = {x0}: {loai} tại x* = {x:.6f}, f(x*) = {f(x):.6f}")
        cuc_tri.append((x, loai))

    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        xs = [-1.5 + i * 0.01 for i in range(701)]
        fig, ax = plt.subplots(figsize=(7.5, 4.2))
        ax.plot(xs, [f(t) for t in xs], color="#555555", lw=1.8, label="f(x)")
        for x, loai in cuc_tri:
            mau = "#c0392b" if "ĐẠI" in loai else "#1f5fbf"
            ax.scatter([x], [f(x)], color=mau, s=60, zorder=3)
            ax.annotate(f"{loai.lower()}\n({x:.4f}; {f(x):.4f})", (x, f(x)), textcoords="offset points",
                        xytext=(10, 8 if "ĐẠI" in loai else -28), fontsize=9, color=mau)
        ax.axhline(0, color="#bbbbbb", lw=0.8)
        ax.set_xlabel("x")
        ax.set_title("Cực trị của f(x) tìm bằng phương pháp Newton")
        ax.grid(alpha=0.3)
        thu_muc = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "hinh")
        os.makedirs(thu_muc, exist_ok=True)
        fig.savefig(os.path.join(thu_muc, "cau15_newton.png"), dpi=130, bbox_inches="tight")
    except ImportError:
        pass
