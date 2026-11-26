# Câu 3: Sử dụng kết quả Câu 2 để tính tổng các ước số của n
from cau02 import nhap_so_nguyen, liet_ke_uoc

if __name__ == "__main__":
    print("=== CÂU 3: TỔNG CÁC ƯỚC SỐ (dùng kết quả Câu 2) ===")
    n = nhap_so_nguyen("Nhập n (n > 100): ", lambda v: v > 100)
    tong = sum(liet_ke_uoc(n))                # gọi lại hàm của Câu 2
    print(f"Kết quả: tổng các ước của {n} là {tong}")
