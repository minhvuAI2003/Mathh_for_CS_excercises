# Câu 11: Phân rã Cholesky A = L·Lᵀ và biến thể A = L·D·Lᵀ (không khai căn, tính chính xác bằng phân số)
# Điều kiện áp dụng: A đối xứng và xác định dương.
from fractions import Fraction
from math import sqrt

A_MAC_DINH = [[4, -2, 8, 2],
              [-2, 10, -1, -7],
              [8, -1, 42, 17],
              [2, -7, 17, 30]]


def nhap_du_lieu():
    if input("Dùng ma trận mặc định? (Enter = có, n = nhập mới): ").strip().lower() != "n":
        return A_MAC_DINH
    n = int(input("Cấp ma trận n = "))
    return [[float(x) for x in input(f"  Hàng {i + 1}: ").split()] for i in range(n)]


def in_ma_tran(M, ten, w=9, so_le=4):
    print(f"{ten} =")
    for hang in M:
        o = []
        for x in hang:
            o.append(f"{str(x):>{w}}" if isinstance(x, Fraction) else f"{x:>{w}.{so_le}f}")
        print("   [" + " ".join(o) + " ]")


def cholesky(A):
    n = len(A)
    L = [[0.0] * n for _ in range(n)]
    for j in range(n):
        s = sum(L[j][k] ** 2 for k in range(j))
        t = A[j][j] - s
        if t <= 0:
            raise ValueError("Ma trận không xác định dương")
        L[j][j] = sqrt(t)
        for i in range(j + 1, n):
            s = sum(L[i][k] * L[j][k] for k in range(j))
            L[i][j] = (A[i][j] - s) / L[j][j]
    return L


def ldlt(A):
    n = len(A)
    L = [[Fraction(int(i == j)) for j in range(n)] for i in range(n)]
    d = [Fraction(0)] * n
    for j in range(n):
        d[j] = Fraction(A[j][j]) - sum(L[j][k] ** 2 * d[k] for k in range(j))
        for i in range(j + 1, n):
            L[i][j] = (Fraction(A[i][j]) - sum(L[i][k] * L[j][k] * d[k] for k in range(j))) / d[j]
    return L, d


if __name__ == "__main__":
    print("=== CÂU 11: PHÂN RÃ CHOLESKY VÀ BIẾN THỂ LDLᵀ ===")
    A = nhap_du_lieu()
    n = len(A)
    if not all(A[i][j] == A[j][i] for i in range(n) for j in range(n)):
        raise SystemExit("Kết quả: A không đối xứng nên không phân rã Cholesky được")
    try:
        L = cholesky(A)
    except ValueError:
        raise SystemExit("Kết quả: A không xác định dương nên không phân rã Cholesky được")
    L1, d = ldlt(A)
    print("Kết quả phân rã Cholesky A = L·Lᵀ:")
    in_ma_tran(L, "L")
    print("Kết quả phân rã A = L·D·Lᵀ:")
    in_ma_tran(L1, "L")
    print(f"D = diag({', '.join(str(x) for x in d)})")
