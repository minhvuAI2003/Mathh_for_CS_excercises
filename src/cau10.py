# Câu 10: Bài toán số dư Trung Hoa
#  Giải hệ x ≡ a_i (mod m_i), i = 1..k.
#  Cách 1 (công thức CRT): M = Π m_i, M_i = M / m_i, y_i = M_i^(-1) mod m_i, x = Σ a_i·M_i·y_i mod M
#  Cách 2: ghép lần lượt từng cặp phương trình (dùng được cả khi m_i không nguyên tố cùng nhau)


def nhap_so_nguyen(loi_nhac, dieu_kien):
    while True:
        try:
            v = int(input(loi_nhac))
            if dieu_kien(v):
                return v
        except ValueError:
            pass
        print("  -> Giá trị không hợp lệ, mời nhập lại.")


def euclid_mo_rong(a, b):
    """Trả về (g, x, y) với a·x + b·y = g = UCLN(a, b)."""
    if b == 0:
        return a, 1, 0
    g, x, y = euclid_mo_rong(b, a % b)
    return g, y, x - (a // b) * y


def crt_cong_thuc(a, m):
    M = 1
    for mi in m:
        M *= mi
    x = 0
    for ai, mi in zip(a, m):
        Mi = M // mi
        yi = euclid_mo_rong(Mi % mi, mi)[1] % mi     # y_i = M_i^(-1) mod m_i
        x += ai * Mi * yi
    return x % M, M


def crt_ghep(a, m):
    x, M = a[0] % m[0], m[0]
    for ai, mi in zip(a[1:], m[1:]):
        g, p, _ = euclid_mo_rong(M, mi)
        if (ai - x) % g:
            return None, None                # hệ vô nghiệm
        t = (ai - x) // g * p % (mi // g)
        x, M = x + M * t, M // g * mi
        x %= M
    return x, M


if __name__ == "__main__":
    print("=== CÂU 10: BÀI TOÁN SỐ DƯ TRUNG HOA ===")
    k = nhap_so_nguyen("Số phương trình đồng dư k (k >= 2): ", lambda v: v >= 2)
    a, m = [], []
    for i in range(1, k + 1):
        m.append(nhap_so_nguyen(f"  m_{i} (môđun > 1): ", lambda v: v > 1))
        a.append(nhap_so_nguyen(f"  a_{i} (số dư, 0 <= a < {m[-1]}): ", lambda v, mm=m[-1]: 0 <= v < mm))
    gioi_han = nhap_so_nguyen("Giới hạn trên để liệt kê nghiệm: ", lambda v: v > 0)

    nguyen_to_cung_nhau = all(euclid_mo_rong(m[i], m[j])[0] == 1
                              for i in range(k) for j in range(i + 1, k))
    if nguyen_to_cung_nhau:                  # Cách 1: công thức định lý số dư Trung Hoa
        x, M = crt_cong_thuc(a, m)
    else:                                    # Cách 2: ghép từng cặp phương trình
        x, M = crt_ghep(a, m)
    if x is None:
        print("Kết quả: hệ vô nghiệm")
    else:
        print(f"Kết quả: x = {x} + {M}·t (t nguyên); "
              f"các nghiệm 0 <= x <= {gioi_han}: {list(range(x, gioi_han + 1, M))}")
