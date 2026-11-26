# Câu 8: Tìm UCLN(a, b) và BCNN(a, b) bằng 2 cách
#  Cách 1: thuật toán Euclid (chia lấy dư), BCNN = a*b / UCLN
#  Cách 2: phân tích thừa số nguyên tố: UCLN lấy số mũ nhỏ nhất, BCNN lấy số mũ lớn nhất
import math


def nhap_so_nguyen(loi_nhac, dieu_kien):
    while True:
        try:
            v = int(input(loi_nhac))
            if dieu_kien(v):
                return v
        except ValueError:
            pass
        print("  -> Giá trị không hợp lệ, mời nhập lại.")


def ucln_euclid(a, b):
    while b:
        a, b = b, a % b
    return a


def phan_tich(n):
    mu, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            mu[p] = mu.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        mu[n] = mu.get(n, 0) + 1
    return mu


def chuoi(mu):
    return " × ".join(f"{p}^{e}" if e > 1 else str(p) for p, e in sorted(mu.items())) or "1"


if __name__ == "__main__":
    print("=== CÂU 8: UCLN VÀ BCNN BẰNG 2 CÁCH ===")
    a = nhap_so_nguyen("Nhập a (a > 0): ", lambda v: v > 0)
    b = nhap_so_nguyen("Nhập b (b > 0): ", lambda v: v > 0)

    g1 = ucln_euclid(a, b)
    l1 = a // g1 * b

    pa, pb = phan_tich(a), phan_tich(b)
    g_mu = {p: min(pa[p], pb[p]) for p in pa if p in pb}
    l_mu = {p: max(pa.get(p, 0), pb.get(p, 0)) for p in set(pa) | set(pb)}
    g2 = math.prod(p ** e for p, e in g_mu.items())
    l2 = math.prod(p ** e for p, e in l_mu.items())

    print(f"Cách 1 (Euclid): UCLN = {g1}, BCNN = {l1}")
    print("Cách 2 (phân tích thừa số):")
    print(f"  UCLN = {chuoi(g_mu)} = {g2}")
    print(f"  BCNN = {chuoi(l_mu)} = {l2}")
