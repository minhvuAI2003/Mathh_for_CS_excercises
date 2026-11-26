# Câu 19: Bài toán dự đoán thời tiết – xác định ma trận chuyển trạng thái của xích Markov
# Tình huống tự xây dựng: chuỗi quan sát 90 ngày liên tiếp trong mùa mưa (dữ liệu giả lập),
# mỗi ngày thuộc một trong 3 trạng thái: N = Nắng, M = Nhiều mây, R = Mưa.
# Ước lượng hợp lý cực đại: p_ij = (số lần chuyển i -> j) / (số lần rời trạng thái i).
import os

TRANG_THAI = ["N", "M", "R"]
TEN = {"N": "Nắng", "M": "Mây", "R": "Mưa"}
DU_LIEU = ("MMMNNNNNRRRMRMMNNNMMMRRNNNRNNR"
           "MNNRNNMNNNNMNMMNNRRRMRRMMNNNNM"
           "MRRRRRRMRRRRMMMMRRMMMRRRRRRMMM")


def nhan_vec_mat(v, P):
    return [sum(v[i] * P[i][j] for i in range(len(v))) for j in range(len(P[0]))]


def phan_phoi_dung(P):
    """Giải π(P - I) = 0, Σπ = 1 bằng khử Gauss (thay phương trình cuối bằng Σπ = 1)."""
    n = len(P)
    A = [[P[j][i] - (1 if i == j else 0) for j in range(n)] + [0.0] for i in range(n)]
    A[-1] = [1.0] * n + [1.0]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(A[r][c]))
        A[c], A[p] = A[p], A[c]
        for r in range(n):
            if r != c:
                k = A[r][c] / A[c][c]
                A[r] = [a - k * b for a, b in zip(A[r], A[c])]
    return [A[i][n] / A[i][i] for i in range(n)]


def in_ma_tran(P, ten):
    print(f"{ten} =      " + "".join(f"{t:>9}" for t in TRANG_THAI))
    for t, h in zip(TRANG_THAI, P):
        print(f"            {t}  " + "".join(f"{x:>9.4f}" for x in h))


if __name__ == "__main__":
    print("=== CÂU 19: DỰ ĐOÁN THỜI TIẾT – MA TRẬN CHUYỂN TRẠNG THÁI ===")
    s = input("Nhập chuỗi quan sát gồm N/M/R (Enter = dùng dữ liệu 90 ngày có sẵn): ").strip().upper()
    chuoi = s if s else DU_LIEU

    dem = [[0] * 3 for _ in range(3)]               # đếm số lần chuyển i -> j
    for a, b in zip(chuoi, chuoi[1:]):
        dem[TRANG_THAI.index(a)][TRANG_THAI.index(b)] += 1
    P = [[x / sum(h) for x in h] for h in dem]      # p_ij = n_ij / n_i
    print("Kết quả: ma trận chuyển trạng thái (N = Nắng, M = Mây, R = Mưa)")
    in_ma_tran(P, "P")

    hom_nay = input("Thời tiết hôm nay (N/M/R, Enter = R): ").strip().upper() or "R"
    k = int(input("Số ngày cần dự báo (Enter = 7): ").strip() or 7)
    pi = [1.0 if t == hom_nay else 0.0 for t in TRANG_THAI]
    du_bao = [pi]
    for t in range(1, k + 1):                       # π_(t+1) = π_t·P
        pi = nhan_vec_mat(pi, P)
        du_bao.append(pi)
    pd = phan_phoi_dung(P)
    print(f"Kết quả dự báo sau {k} ngày: " + ", ".join(f"{TEN[t]} {x:.4f}" for t, x in zip(TRANG_THAI, pi))
          + f" -> khả năng cao nhất là {TEN[TRANG_THAI[pi.index(max(pi))]]}")

    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(figsize=(7.5, 4))
        mau = {"N": "#e6a817", "M": "#8c8c8c", "R": "#1f5fbf"}
        for j, t in enumerate(TRANG_THAI):
            ax.plot(range(k + 1), [p[j] for p in du_bao], "o-", color=mau[t], label=TEN[t])
            ax.axhline(pd[j], color=mau[t], ls="--", lw=0.8)
        ax.set_xlabel("số ngày sau hôm nay")
        ax.set_ylabel("xác suất")
        ax.set_title(f"Dự báo thời tiết từ hôm nay = {TEN[hom_nay]} (nét đứt: phân phối dừng)")
        ax.legend()
        ax.grid(alpha=0.3)
        thu_muc = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "hinh")
        os.makedirs(thu_muc, exist_ok=True)
        fig.savefig(os.path.join(thu_muc, "cau19_thoi_tiet.png"), dpi=130, bbox_inches="tight")
    except ImportError:
        pass
