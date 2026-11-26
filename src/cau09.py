# Câu 9: Hàm phi Euler – cho n > 100, đếm và liệt kê các số k (1 <= k <= n) nguyên tố cùng nhau với n
#  Cách 1: duyệt k = 1..n, giữ lại k có UCLN(k, n) = 1
#  Cách 2: công thức tích Euler phi(n) = n · Π (1 - 1/p), p chạy qua các ước nguyên tố của n


def nhap_so_nguyen(loi_nhac, dieu_kien):
    while True:
        try:
            v = int(input(loi_nhac))
            if dieu_kien(v):
                return v
        except ValueError:
            pass
        print("  -> Giá trị không hợp lệ, mời nhập lại.")


def ucln(a, b):
    while b:
        a, b = b, a % b
    return a


def uoc_nguyen_to(n):
    ds, p = [], 2
    while p * p <= n:
        if n % p == 0:
            ds.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        ds.append(n)
    return ds


def phi_cong_thuc(n):
    phi = n
    for p in uoc_nguyen_to(n):
        phi -= phi // p                     # phi * (1 - 1/p), tính hoàn toàn bằng số nguyên
    return phi


if __name__ == "__main__":
    print("=== CÂU 9: HÀM PHI EULER ===")
    n = nhap_so_nguyen("Nhập n (n > 100): ", lambda v: v > 100)
    ds = [k for k in range(1, n + 1) if ucln(k, n) == 1]
    print(f"Cách 1 (duyệt UCLN): có {len(ds)} số k nguyên tố cùng nhau với {n}:")
    for i in range(0, len(ds), 16):
        print("  " + " ".join(f"{x:4d}" for x in ds[i:i + 16]))
    print(f"Cách 2 (công thức Euler): phi({n}) = {phi_cong_thuc(n)}")
