# Câu 1: Phân tích thừa số nguyên tố của n > 1 nhập từ bàn phím
# Thuật toán: chia thử lần lượt cho 2, 3, 5, 7, ... cho tới khi p*p > m.

def nhap_so_nguyen(loi_nhac, dieu_kien):
    while True:
        try:
            v = int(input(loi_nhac))
            if dieu_kien(v):
                return v
        except ValueError:
            pass
        print("  -> Giá trị không hợp lệ, mời nhập lại.")


def phan_tich_thua_so(n):
    """Trả về dict {p: số mũ}."""
    ket_qua = {}
    m, p = n, 2
    while p * p <= m:
        while m % p == 0:                   # chia đến khi m không còn chia hết cho p
            m //= p
            ket_qua[p] = ket_qua.get(p, 0) + 1
        p = 3 if p == 2 else p + 2          # sau 2 chỉ thử các số lẻ
    if m > 1:                               # phần còn lại > 1 chắc chắn là số nguyên tố
        ket_qua[m] = ket_qua.get(m, 0) + 1
    return ket_qua


def dang_luy_thua(ts):
    return " × ".join(f"{p}^{e}" if e > 1 else f"{p}" for p, e in sorted(ts.items()))


if __name__ == "__main__":
    print("=== CÂU 1: PHÂN TÍCH THỪA SỐ NGUYÊN TỐ ===")
    n = nhap_so_nguyen("Nhập số nguyên n (n > 1): ", lambda v: v > 1)
    print(f"Kết quả: {n} = {dang_luy_thua(phan_tich_thua_so(n))}")
