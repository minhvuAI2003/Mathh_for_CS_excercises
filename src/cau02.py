# Câu 2: Xác định và liệt kê các ước số của n (n > 100)
# Ý tưởng: ước luôn đi theo cặp (i, n/i) với i <= sqrt(n), nên chỉ cần duyệt i = 1..sqrt(n).

def nhap_so_nguyen(loi_nhac, dieu_kien):
    while True:
        try:
            v = int(input(loi_nhac))
            if dieu_kien(v):
                return v
        except ValueError:
            pass
        print("  -> Giá trị không hợp lệ, mời nhập lại.")


def liet_ke_uoc(n):
    nho, lon = [], []
    i = 1
    while i * i <= n:
        if n % i == 0:
            nho.append(i)
            if i != n // i:
                lon.append(n // i)
        i += 1
    return nho + lon[::-1]            # ghép lại thành dãy tăng dần


def in_danh_sach(ds, moi_dong=10):
    for k in range(0, len(ds), moi_dong):
        print("  " + " ".join(f"{d:6d}" for d in ds[k:k + moi_dong]))


if __name__ == "__main__":
    print("=== CÂU 2: LIỆT KÊ CÁC ƯỚC SỐ CỦA n ===")
    n = nhap_so_nguyen("Nhập n (n > 100): ", lambda v: v > 100)
    uoc = liet_ke_uoc(n)
    print(f"Kết quả: {n} có {len(uoc)} ước:")
    in_danh_sach(uoc)
