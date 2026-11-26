# Câu 5: Kiểm tra số hoàn hảo bằng 2 cách
#  Cách 1: tính tổng các ước thực sự (duyệt i đến sqrt(n)) rồi so sánh với n.
#  Cách 2: định lý Euclid–Euler: n chẵn hoàn hảo <=> n = 2^(p-1) * (2^p - 1) với 2^p - 1 nguyên tố;
#          tính nguyên tố của số Mersenne 2^p - 1 kiểm tra bằng phép thử Lucas–Lehmer.


def nhap_so_nguyen(loi_nhac, dieu_kien):
    while True:
        try:
            v = int(input(loi_nhac))
            if dieu_kien(v):
                return v
        except ValueError:
            pass
        print("  -> Giá trị không hợp lệ, mời nhập lại.")


def hoan_hao_cach1(n):
    if n < 2:
        return False
    tong, i = 1, 2
    while i * i <= n:
        if n % i == 0:
            tong += i
            if i != n // i:
                tong += n // i
        i += 1
    return tong == n


def lucas_lehmer(p):
    """True nếu M_p = 2^p - 1 là số nguyên tố (p nguyên tố)."""
    if p == 2:
        return True
    M, s = (1 << p) - 1, 4
    for _ in range(p - 2):
        s = (s * s - 2) % M
    return s == 0


def la_nguyen_to(k):
    if k < 2:
        return False
    i = 2
    while i * i <= k:
        if k % i == 0:
            return False
        i += 1
    return True


def hoan_hao_cach2(n):
    if n < 2 or n % 2 == 1:
        # Chưa tồn tại số hoàn hảo lẻ nào được biết (đã kiểm chứng tới 10^1500)
        return False
    k, m = 0, n
    while m % 2 == 0:                       # tách n = 2^k * m, m lẻ
        m //= 2
        k += 1
    p = k + 1
    if m != (1 << p) - 1:
        return False
    if not la_nguyen_to(p):                 # M_p nguyên tố thì p phải nguyên tố
        return False
    return lucas_lehmer(p)


if __name__ == "__main__":
    print("=== CÂU 5: KIỂM TRA SỐ HOÀN HẢO ===")
    n = nhap_so_nguyen("Nhập n (n >= 1): ", lambda v: v >= 1)
    print(f"Cách 1 (tổng ước thực sự): {n} {'LÀ' if hoan_hao_cach1(n) else 'KHÔNG là'} số hoàn hảo")
    print(f"Cách 2 (Euclid–Euler + Lucas–Lehmer): {n} {'LÀ' if hoan_hao_cach2(n) else 'KHÔNG là'} số hoàn hảo")
