# Câu 13: Phân rã SVD A = U·Σ·Vᵀ cho ma trận chữ nhật m×n
# Các bước: AᵀA (đối xứng) -> trị riêng/vectơ riêng bằng phương pháp quay Jacobi -> σ_i = sqrt(λ_i), V
#           -> u_i = A·v_i / σ_i -> bổ sung U thành cơ sở trực chuẩn bằng Gram–Schmidt.
from math import sqrt

A_MAC_DINH = [[3, 2, 2],
              [2, 3, -2],
              [1, 0, 4],
              [-1, 2, 1]]


def nhap_ma_tran():
    if input("Dùng ma trận mặc định? (Enter = có, n = nhập mới): ").strip().lower() != "n":
        return A_MAC_DINH
    m = int(input("Số hàng m = "))
    return [[float(x) for x in input(f"  Hàng {i + 1}: ").split()] for i in range(m)]


def T(X):
    return [list(c) for c in zip(*X)]


def nhan(X, Y):
    return [[sum(X[i][k] * Y[k][j] for k in range(len(Y))) for j in range(len(Y[0]))] for i in range(len(X))]


def in_ma_tran(M, ten, so_le=4):
    print(f"{ten} =")
    for h in M:
        print("   [" + " ".join(f"{x:>{so_le + 5}.{so_le}f}" for x in h) + " ]")


def jacobi(S, tol=1e-13):
    """Chéo hóa ma trận đối xứng S bằng các phép quay Jacobi: S = V·diag(λ)·Vᵀ."""
    n = len(S)
    S = [h[:] for h in S]
    V = [[float(i == j) for j in range(n)] for i in range(n)]
    for vong in range(1, 51):
        off = sqrt(sum(S[i][j] ** 2 for i in range(n) for j in range(n) if i != j))
        if off < tol:
            break
        for p in range(n - 1):
            for q in range(p + 1, n):
                if abs(S[p][q]) < 1e-300:
                    continue
                tau = (S[q][q] - S[p][p]) / (2 * S[p][q])
                t = (1 if tau >= 0 else -1) / (abs(tau) + sqrt(1 + tau * tau))
                c = 1 / sqrt(1 + t * t)
                s = t * c
                for k in range(n):          # S <- S·J
                    skp, skq = S[k][p], S[k][q]
                    S[k][p], S[k][q] = c * skp - s * skq, s * skp + c * skq
                for k in range(n):          # S <- Jᵀ·S
                    spk, sqk = S[p][k], S[q][k]
                    S[p][k], S[q][k] = c * spk - s * sqk, s * spk + c * sqk
                for k in range(n):          # V <- V·J
                    vkp, vkq = V[k][p], V[k][q]
                    V[k][p], V[k][q] = c * vkp - s * vkq, s * vkp + c * vkq
    return [S[i][i] for i in range(n)], V


def gram_schmidt_bo_sung(cot, m):
    """Bổ sung danh sách vectơ trực chuẩn (độ dài m) thành cơ sở trực chuẩn của R^m."""
    cot = [c[:] for c in cot]
    for i in range(m):
        if len(cot) == m:
            break
        v = [float(i == k) for k in range(m)]
        for u in cot:
            h = sum(a * b for a, b in zip(v, u))
            v = [a - h * b for a, b in zip(v, u)]
        chuan = sqrt(sum(a * a for a in v))
        if chuan > 1e-10:
            cot.append([a / chuan for a in v])
    return cot


if __name__ == "__main__":
    print("=== CÂU 13: PHÂN RÃ SVD A = U·Σ·Vᵀ ===")
    A = [[float(x) for x in h] for h in nhap_ma_tran()]
    m, n = len(A), len(A[0])

    lam, Vj = jacobi(nhan(T(A), A))                     # chéo hóa AᵀA bằng phép quay Jacobi
    thu_tu = sorted(range(n), key=lambda i: -lam[i])    # trị riêng giảm dần
    lam = [lam[i] for i in thu_tu]
    V = [[Vj[r][i] for i in thu_tu] for r in range(n)]
    sigma = [sqrt(max(x, 0.0)) for x in lam]            # giá trị kỳ dị σ_i = sqrt(λ_i)
    hang = sum(s > 1e-10 for s in sigma)

    cot_U = []
    for i in range(hang):                               # u_i = A·v_i / σ_i
        v = [V[r][i] for r in range(n)]
        cot_U.append([sum(A[r][k] * v[k] for k in range(n)) / sigma[i] for r in range(m)])
    U = T(gram_schmidt_bo_sung(cot_U, m))               # bổ sung U thành ma trận trực giao m×m
    S = [[sigma[i] if i == j and i < n else 0.0 for j in range(n)] for i in range(m)]
    print("Kết quả A = U·Σ·Vᵀ:")
    in_ma_tran(U, f"U ({m}×{m})")
    in_ma_tran(S, f"Σ ({m}×{n})")
    in_ma_tran(T(V), f"Vᵀ ({n}×{n})")
