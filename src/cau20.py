# Câu 20: Hệ thống có 4 trạng thái 1..4 với ma trận chuyển P. Dự báo trạng thái của hệ thống sau n bước.
# Tình huống tự xây dựng: trạng thái hằng giờ của một máy chủ web
#   1 = Hoạt động tốt, 2 = Quá tải, 3 = Lỗi nhẹ (suy giảm), 4 = Bảo trì / khắc phục
# Phân phối sau n bước: π_n = π_0 · P^n.
import os

TEN = ["Hoạt động tốt", "Quá tải", "Lỗi nhẹ", "Bảo trì"]
P = [[0.80, 0.12, 0.05, 0.03],
     [0.35, 0.45, 0.15, 0.05],
     [0.10, 0.20, 0.40, 0.30],
     [0.60, 0.05, 0.05, 0.30]]


def nhan_vec_mat(v, M):
    return [sum(v[i] * M[i][j] for i in range(len(v))) for j in range(len(M[0]))]


def nhan_mat(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def luy_thua_nhanh(M, n):
    """Tính M^n bằng bình phương liên tiếp: chỉ cần O(log n) phép nhân ma trận."""
    kq = [[float(i == j) for j in range(len(M))] for i in range(len(M))]
    co_so = M
    while n:
        if n & 1:
            kq = nhan_mat(kq, co_so)
        co_so = nhan_mat(co_so, co_so)
        n >>= 1
    return kq


if __name__ == "__main__":
    print("=== CÂU 20: DỰ BÁO TRẠNG THÁI HỆ THỐNG 4 TRẠNG THÁI SAU n BƯỚC ===")
    s = input("Trạng thái ban đầu (1-4) hoặc phân phối 4 số (Enter = 3): ").strip()
    if len(s.split()) == 4:
        pi0 = [float(t) for t in s.split()]
    else:
        tt = int(s or 3)
        pi0 = [1.0 if i == tt - 1 else 0.0 for i in range(4)]
    n = int(input("Số bước n (Enter = 10): ").strip() or 10)

    pi_n = nhan_vec_mat(pi0, luy_thua_nhanh(P, n))          # π_n = π_0 · P^n
    print(f"Kết quả: π_{n} = [" + ", ".join(f"{x:.5f}" for x in pi_n) + "]")
    print(f"Sau {n} bước, hệ thống dễ ở trạng thái {pi_n.index(max(pi_n)) + 1}"
          f" ({TEN[pi_n.index(max(pi_n))]}) nhất, xác suất {max(pi_n):.4f}")
    lich_su = [pi0[:]]                                       # phân phối từng bước, dùng để vẽ hình
    for _ in range(n):
        lich_su.append(nhan_vec_mat(lich_su[-1], P))

    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(figsize=(7.5, 4))
        for i in range(4):
            ax.plot(range(len(lich_su)), [p[i] for p in lich_su], "o-", ms=4, label=f"{i + 1}. {TEN[i]}")
        ax.set_xlabel("bước k")
        ax.set_ylabel("xác suất")
        ax.set_title(f"Phân phối trạng thái theo số bước (π_0 = {pi0})")
        ax.grid(alpha=0.3)
        ax.legend()
        thu_muc = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "hinh")
        os.makedirs(thu_muc, exist_ok=True)
        fig.savefig(os.path.join(thu_muc, "cau20_markov.png"), dpi=130, bbox_inches="tight")
    except ImportError:
        pass
