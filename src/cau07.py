# Câu 7: Sàng Eratosthenes
#  a) Liệt kê các số nguyên tố <= n (n >= 500)
#  b) Liệt kê các số nguyên tố từ a đến b (a < b) nằm trong khoảng n; a, b, n nhập từ bàn phím
from math import isqrt


def nhap_so_nguyen(loi_nhac, dieu_kien):
    while True:
        try:
            v = int(input(loi_nhac))
            if dieu_kien(v):
                return v
        except ValueError:
            pass
        print("  -> Giá trị không hợp lệ, mời nhập lại.")


def sang(n):
    la_nt = [True] * (n + 1)
    la_nt[0] = la_nt[1] = False
    for p in range(2, isqrt(n) + 1):
        if la_nt[p]:
            for k in range(p * p, n + 1, p):   # gạch các bội của p, bắt đầu từ p^2
                la_nt[k] = False
    return la_nt


def in_bang(ds, moi_dong=15):
    for i in range(0, len(ds), moi_dong):
        print("  " + " ".join(f"{x:4d}" for x in ds[i:i + moi_dong]))


if __name__ == "__main__":
    print("=== CÂU 7: SÀNG ERATOSTHENES ===")
    print("[a] Liệt kê các số nguyên tố <= n")
    n = nhap_so_nguyen("Nhập n (n >= 500): ", lambda v: v >= 500)
    la_nt = sang(n)
    ds = [i for i in range(n + 1) if la_nt[i]]
    print(f"Kết quả: có {len(ds)} số nguyên tố <= {n}:")
    in_bang(ds)

    print("[b] Liệt kê các số nguyên tố trong đoạn [a, b], 1 <= a < b <= n")
    n2 = nhap_so_nguyen("Nhập n: ", lambda v: v >= 2)
    a = nhap_so_nguyen("Nhập a: ", lambda v: 1 <= v < n2)
    b = nhap_so_nguyen("Nhập b: ", lambda v: a < v <= n2)
    la_nt2 = sang(n2)
    doan = [i for i in range(a, b + 1) if la_nt2[i]]
    print(f"Kết quả: có {len(doan)} số nguyên tố trong [{a}, {b}]:")
    in_bang(doan)
