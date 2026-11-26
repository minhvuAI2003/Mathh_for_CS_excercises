# Toán ứng dụng CNTT – 20 bài tập

Lời giải bằng Python cho 20 bài tập của học phần Toán ứng dụng Công nghệ Thông tin.
Các thuật toán chính được tự cài đặt bằng Python thuần; mỗi chương trình nhận dữ liệu
từ bàn phím và chỉ in kết quả cuối.

| Câu | Nội dung | Tệp |
|---|---|---|
| 1 | Phân tích thừa số nguyên tố | [cau01.py](src/cau01.py) |
| 2 | Liệt kê các ước số của n | [cau02.py](src/cau02.py) |
| 3 | Tổng các ước số (dùng lại Câu 2) | [cau03.py](src/cau03.py) |
| 4 | Tích các ước số | [cau04.py](src/cau04.py) |
| 5 | Kiểm tra số hoàn hảo bằng 2 cách | [cau05.py](src/cau05.py) |
| 6 | Đếm số nguyên tố từ 1 đến N ≥ 10ⁿ | [cau06.py](src/cau06.py) |
| 7 | Sàng Eratosthenes | [cau07.py](src/cau07.py) |
| 8 | UCLN và BCNN bằng 2 cách | [cau08.py](src/cau08.py) |
| 9 | Hàm phi Euler | [cau09.py](src/cau09.py) |
| 10 | Bài toán số dư Trung Hoa | [cau10.py](src/cau10.py) |
| 11 | Phân rã Cholesky và LDLᵀ | [cau11.py](src/cau11.py) |
| 12 | Chéo hóa ma trận A = P·D·P⁻¹ | [cau12.py](src/cau12.py) |
| 13 | Phân rã SVD ma trận chữ nhật | [cau13.py](src/cau13.py) |
| 14 | Diện tích bao lồi: Andrew, Jarvis, Graham | [cau14.py](src/cau14.py) |
| 15 | Cực trị bằng phương pháp Newton | [cau15.py](src/cau15.py) |
| 16 | Cực trị bằng Gradient Descent | [cau16.py](src/cau16.py) |
| 17 | Cực trị bằng Gradient Descent with Momentum | [cau17.py](src/cau17.py) |
| 18 | Tối ưu có ràng buộc bằng Lagrange tăng cường | [cau18.py](src/cau18.py) |
| 19 | Dự đoán thời tiết bằng xích Markov | [cau19.py](src/cau19.py) |
| 20 | Dự báo hệ thống 4 trạng thái sau n bước | [cau20.py](src/cau20.py) |

## Chạy chương trình

Cần Python 3.9 trở lên.

```bash
git clone https://github.com/minhvuAI2003/Mathh_for_CS_excercises.git
cd Mathh_for_CS_excercises
python3 src/cau01.py
```

Đổi `cau01` thành `cau02` … `cau20` để chạy câu khác. Phần tính toán không cần thư viện ngoài.

Câu 14–20 có vẽ thêm đồ thị (lưu vào thư mục `hinh/`) khi đã cài numpy và matplotlib:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Chưa cài thư viện thì các câu này vẫn in đúng kết quả, chỉ không vẽ đồ thị.

## Dữ liệu nhập

- Câu 1–10 hỏi số từ bàn phím. Dữ liệu dùng trong báo cáo:
  - Câu 1: 97020
  - Câu 2–4: 2376
  - Câu 5: 33550336
  - Câu 6: n = 7, N = 20000000
  - Câu 7: 600; rồi 600, 350, 480
  - Câu 8: 92400, 128700
  - Câu 9: 390
  - Câu 10: k = 4; các cặp (m, a) = (8, 3), (9, 4), (11, 6), (13, 2); giới hạn 10000
- Câu 11–20 có dữ liệu mặc định: bấm Enter ở mỗi câu hỏi, hoặc gõ dữ liệu khác.
- Câu 3 và Câu 4 dùng lại hàm của Câu 2, nên `cau02.py` phải nằm cùng thư mục `src`.
