# Câu 12: Phân rã ma trận bằng phương pháp chéo hóa A = P·D·P⁻¹
# Các bước: đa thức đặc trưng (Faddeev–LeVerrier) -> trị riêng (nghiệm hữu tỉ) -> vectơ riêng
# (không gian nghiệm của A - λI, khử Gauss–Jordan) -> P, D, P⁻¹. Mọi phép tính dùng phân số nên chính xác.
from fractions import Fraction
from math import lcm, gcd

A_MAC_DINH = [[13, -10, 5],
              [22, -19, 12],
              [14, -14, 12]]


def nhap_ma_tran():
    if input("Dùng ma trận mặc định? (Enter = có, n = nhập mới): ").strip().lower() != "n":
        return A_MAC_DINH
    n = int(input("Cấp ma trận n = "))
    return [[int(x) for x in input(f"  Hàng {i + 1}: ").split()] for i in range(n)]


def nhan(X, Y):
    return [[sum(X[i][k] * Y[k][j] for k in range(len(Y))) for j in range(len(Y[0]))] for i in range(len(X))]


def in_ma_tran(M, ten, w=7):
    print(f"{ten} =")
    for h in M:
        print("   [" + " ".join(f"{str(x):>{w}}" for x in h) + " ]")


def da_thuc_dac_trung(A):
    """Faddeev–LeVerrier: trả về hệ số [1, c_{n-1}, ..., c_0] của det(λI - A)."""
    n = len(A)
    I = [[Fraction(int(i == j)) for j in range(n)] for i in range(n)]
    M = [[Fraction(0)] * n for _ in range(n)]
    he_so = [Fraction(1)]
    for k in range(1, n + 1):
        AM = nhan(A, M)
        M = [[AM[i][j] + he_so[-1] * I[i][j] for j in range(n)] for i in range(n)]
        AM = nhan(A, M)
        he_so.append(-sum(AM[i][i] for i in range(n)) / k)
    return he_so


def chia_horner(he_so, r):
    """Chia đa thức cho (λ - r); trả về (thương, số dư)."""
    thuong = [he_so[0]]
    for c in he_so[1:]:
        thuong.append(c + thuong[-1] * r)
    return thuong[:-1], thuong[-1]


def ve_nguyen(he_so):
    """Nhân đa thức hệ số hữu tỉ với mẫu chung để được hệ số nguyên."""
    mau = 1
    for c in he_so:
        mau = lcm(mau, Fraction(c).denominator)
    return [int(c * mau) for c in he_so]


def nghiem_huu_ti(he_so):
    """Tìm các nghiệm hữu tỉ (có lặp theo bội) bằng định lý nghiệm hữu tỉ + chia Horner."""
    p = ve_nguyen(he_so)
    nghiem = []
    while len(p) > 1:
        if p[-1] == 0:
            ung_vien = [0]
        else:
            uoc = lambda v: [d for d in range(1, abs(v) + 1) if v % d == 0]
            ung_vien = sorted({s * Fraction(a, b) for a in uoc(p[-1]) for b in uoc(p[0]) for s in (1, -1)})
        for r in ung_vien:
            q, du = chia_horner([Fraction(c) for c in p], Fraction(r))
            if du == 0:
                nghiem.append(Fraction(r))
                p = ve_nguyen(q)
                break
        else:
            break                           # phần còn lại không có nghiệm hữu tỉ
    return nghiem, p


def khong_gian_nghiem(B):
    """Cơ sở của Ker(B) qua dạng bậc thang rút gọn (Gauss–Jordan)."""
    B = [h[:] for h in B]
    m, n = len(B), len(B[0])
    cot_truc, r = [], 0
    for c in range(n):
        p = next((i for i in range(r, m) if B[i][c] != 0), None)
        if p is None:
            continue
        B[r], B[p] = B[p], B[r]
        B[r] = [x / B[r][c] for x in B[r]]
        for i in range(m):
            if i != r and B[i][c] != 0:
                B[i] = [B[i][k] - B[i][c] * B[r][k] for k in range(n)]
        cot_truc.append(c)
        r += 1
    co_so = []
    for tu_do in (c for c in range(n) if c not in cot_truc):
        v = [Fraction(0)] * n
        v[tu_do] = Fraction(1)
        for i, c in enumerate(cot_truc):
            v[c] = -B[i][tu_do]
        m_chung = 1
        for x in v:
            m_chung = lcm(m_chung, x.denominator)
        v = [x * m_chung for x in v]        # đưa về vectơ nguyên cho dễ đọc
        u = 0
        for x in v:
            u = gcd(u, int(x))
        co_so.append([x / u for x in v])
    return co_so


def nghich_dao(M):
    n = len(M)
    G = [[Fraction(x) for x in M[i]] + [Fraction(int(i == j)) for j in range(n)] for i in range(n)]
    for c in range(n):
        p = next(r for r in range(c, n) if G[r][c] != 0)
        G[c], G[p] = G[p], G[c]
        G[c] = [x / G[c][c] for x in G[c]]
        for r in range(n):
            if r != c:
                G[r] = [G[r][k] - G[r][c] * G[c][k] for k in range(2 * n)]
    return [h[n:] for h in G]


if __name__ == "__main__":
    print("=== CÂU 12: CHÉO HÓA MA TRẬN A = P·D·P⁻¹ ===")
    A = [[Fraction(x) for x in h] for h in nhap_ma_tran()]
    n = len(A)

    tri_rieng, _ = nghiem_huu_ti(da_thuc_dac_trung(A))       # trị riêng = nghiệm của p(λ)
    if len(tri_rieng) < n:
        raise SystemExit("Có trị riêng không hữu tỉ – chương trình chỉ xử lý trường hợp trị riêng hữu tỉ.")
    cot_P, cheo = [], []
    for lam in sorted(set(tri_rieng), reverse=True):
        B = [[A[i][j] - (lam if i == j else 0) for j in range(n)] for i in range(n)]
        co_so = khong_gian_nghiem(B)                                 # vectơ riêng ứng với λ
        cot_P += co_so
        cheo += [lam] * len(co_so)
    if len(cot_P) < n:
        raise SystemExit("Kết quả: tổng bội hình học < n nên A KHÔNG chéo hóa được.")

    P = [[cot_P[j][i] for j in range(n)] for i in range(n)]
    D = [[cheo[i] if i == j else Fraction(0) for j in range(n)] for i in range(n)]
    print("Kết quả A = P·D·P⁻¹:")
    in_ma_tran(P, "P")
    in_ma_tran(D, "D")
    in_ma_tran(nghich_dao(P), "P⁻¹")
