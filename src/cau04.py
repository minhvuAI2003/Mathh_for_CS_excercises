# Câu 4: Tính tích các ước số của n
# Python hỗ trợ số nguyên lớn tùy ý nên tích được tính chính xác, không tràn số.
from cau02 import nhap_so_nguyen, liet_ke_uoc

if __name__ == "__main__":
    print("=== CÂU 4: TÍCH CÁC ƯỚC SỐ ===")
    n = nhap_so_nguyen("Nhập n (n > 100): ", lambda v: v > 100)
    tich = 1
    for d in liet_ke_uoc(n):                  # gọi lại hàm của Câu 2
        tich *= d
    print(f"Kết quả: tích các ước của {n} là {tich}")
