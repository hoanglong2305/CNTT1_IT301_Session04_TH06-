# Phân tích và thiết kế: xếp pallet Vinamilk

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Menu chính | Lựa chọn (str: "1"–"5") | Chạy chức năng tương ứng | Bẫy 5 (nhập sai): Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |
| 1. Số cách xếp | Chiều dài n (int, 1–1000) | Dãy <n> m có <kq> cách xếp (tính bằng <lru_cache/vòng lặp>).<br>Bẫy 1: n=1 -> 1, n=2 -> 2.<br>Bẫy 2: n > 400 dùng vòng lặp; >30 chữ số in số có <k> chữ số (n=1000 -> 209 chữ số). | Bẫy 3 (sai kiểu / ngoài 1–1000): Lỗi: Chiều dài phải là số nguyên từ 1 đến 1000 mét |
| 2. Số lời gọi | Chiều dài n (int, 1–30) | Bản không nhớ gọi hàm <k> lần với n = <n>.<br>Bẫy 1: n=1, 2 -> 1 lần. | Bẫy 3 (sai kiểu / ngoài 1–30): Lỗi: Chiều dài phải là số nguyên từ 1 đến 30 mét |
| 3. Liệt kê cách xếp | Chiều dài n (int, 1–8) | <số cách> cách: <ds cách xếp> (nhánh 1+ trước 2+).<br>Bẫy 4: n=8 đúng 34 cách không trùng. | Bẫy 3 (sai kiểu / ngoài 1–8): Lỗi: Chiều dài phải là số nguyên từ 1 đến 8 mét |
| 4. Đo tốc độ | Không nhập (n = 20, 24, 28) | Bảng n \| không nhớ (ms) \| lru_cache (ms) (xóa cache trước mỗi lần đo). | Không có. |
| 5. Thoát | "5" | Đã lưu phương án xếp kho. Tạm biệt! và thoát. | Không có. |

## 2. Luồng chương trình

1. Lặp vô hạn: gọi show_menu(), đọc lựa chọn choice.
2. Phân nhánh trong try ... except ValueError:
   - "1": parse_length(input, 1000) -> ways(n) (n <= 400 dùng ways_cached, ngược lại ways_loop) -> rút gọn nếu > 30 chữ số -> in kết quả.
   - "2": parse_length(input, 30) -> count_calls(n) -> in số lời gọi.
   - "3": parse_length(input, 8) -> layouts(n) -> in số lượng và danh sách cách xếp.
   - "4": gọi benchmark((20, 24, 28)) -> in bảng thời gian.
   - "5": in lời chào tạm biệt và break.
   - Khác: in thông báo chọn lại từ 1 đến 5.
3. Nếu phát sinh ValueError: in Lỗi: <thông báo> và quay lại bước 1.

## 3. Cây lời gọi và số lời gọi

Cây lời gọi ways_naive(5) (tổng 9 lời gọi):

```plaintext
ways_naive(5)
├── ways_naive(4)
│   ├── ways_naive(3)
│   │   ├── ways_naive(2)
│   │   └── ways_naive(1)
│   └── ways_naive(2)
└── ways_naive(3)
    ├── ways_naive(2)
    └── ways_naive(1)
```

- **Lời gọi lặp lại:** ways_naive(3) (2 lần), ways_naive(2) (3 lần), ways_naive(1) (2 lần).
- **Mức tăng:** Khi n tăng thêm 1, số lời gọi tăng xấp xỉ **1,618 lần** (tỉ lệ vàng $\varphi$, độ phức tạp $O(1{,}618^n)$).

| n | Số lời gọi |
|---|---|
| 10 | 109 |
| 20 | 13529 |
| 25 | 150049 |
| 30 | 1664079 |

## 4. lru_cache, vòng lặp và số đo

- **Vì sao lru_cache nhanh hơn:** Lưu kết quả đã tính vào bộ nhớ đệm nên mỗi giá trị từ 1 đến n chỉ tính **đúng 1 lần**, giảm độ phức tạp từ $O(1{,}618^n)$ xuống $O(n)$.
- **Vì sao vẫn gặp RecursionError khi n lớn:** Lần đầu gọi ways_cached(n) vẫn đệ quy sâu liên tiếp n -> n-1 -> ... -> 2 trên call stack ($O(n)$ frame), vượt giới hạn đệ quy mặc định (~1000) của Python. Dùng ways_loop(n) cho n > 400 để tính lặp trong $O(n)$ thời gian, $O(1)$ bộ nhớ.

Phiên bản Python, máy đo: Python 3.14.5, Windows 11 (AMD64).

| n | Không nhớ (ms) | lru_cache (ms) |
|---|---|---|
| 20 | 0.9 | 0.029 |
| 24 | 6.0 | 0.026 |
| 28 | 39.4 | 0.044 |
