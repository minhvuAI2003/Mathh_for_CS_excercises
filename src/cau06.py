# Câu 6: Cho N >= 10^n (n >= 6, nhập từ bàn phím). Đếm số lượng số nguyên tố từ 1 đến N.
#  Sàng Eratosthenes trên mảng bytearray, gạch bội bằng phép gán lát cắt.
#  Khi N quá lớn để sàng trong bộ nhớ: thuật toán Lucy_Hedgehog, đếm pi(N) mà không liệt kê số nguyên tố.
from math import isqrt


def nhap_so_nguyen(loi_nhac, dieu_kien, mac_dinh=None):
    while True:
        s = input(loi_nhac).strip().replace(" ", "").replace("_", "")
        if s == "" and mac_dinh is not None:
            return mac_dinh
        try:
            v = int(s)
            if dieu_kien(v):
                return v
        except ValueError:
            pass
        print("  -> Giá trị không hợp lệ, mời nhập lại.")


def sang_eratosthenes(N):
    sang = bytearray([1]) * (N + 1)
    sang[0] = sang[1] = 0
    for p in range(2, isqrt(N) + 1):
        if sang[p]:
            # gạch các bội p*p, p*p + p, ... (các bội nhỏ hơn đã bị số nguyên tố nhỏ hơn gạch)
            sang[p * p::p] = bytes(len(range(p * p, N + 1, p)))
    return sang


def dem_lucy(N):
    r = isqrt(N)
    V = [N // i for i in range(1, r + 1)]
    V += list(range(V[-1] - 1, 0, -1))
    S = {v: v - 1 for v in V}               # S[v] = số số >= 2 chưa bị loại, <= v
    for p in range(2, r + 1):
        if S[p] > S[p - 1]:                 # p là số nguyên tố
            sp, p2 = S[p - 1], p * p
            for v in V:
                if v < p2:
                    break
                S[v] -= S[v // p] - sp
    return S[N]


if __name__ == "__main__":
    print("=== CÂU 6: ĐẾM SỐ NGUYÊN TỐ TỪ 1 ĐẾN N (N >= 10^n) ===")
    n = nhap_so_nguyen("Nhập n (n >= 6): ", lambda v: v >= 6)
    N = nhap_so_nguyen(f"Nhập N (N >= 10^{n}, Enter để lấy N = 10^{n}): ",
                       lambda v: v >= 10 ** n, mac_dinh=10 ** n)
    pi = sang_eratosthenes(N).count(1) if N <= 3 * 10 ** 8 else dem_lucy(N)   # sàng cần khoảng N byte
    print(f"Kết quả: từ 1 đến {N:,} có {pi:,} số nguyên tố".replace(",", "."))
