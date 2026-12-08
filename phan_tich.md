# PHÂN TÍCH - CGV SEAT MAP CLI

## 1. Mô tả bài toán

Xây dựng chương trình quản lý ghế ngồi tại CGV Vincom Bà Triệu.

Sơ đồ phòng chiếu được lưu bằng list hai chiều.

- "." biểu thị ghế trống.
- "X" biểu thị ghế đã được đặt.
- Hàng được đánh dấu A, B, C, D, E.
- Ghế được đánh số từ 1 đến 10.

Dữ liệu mẫu gồm 5 hàng và 10 ghế mỗi hàng.

Các ghế đã đặt ban đầu:

- A3, A4
- C5, C6, C7
- E1

Tổng số ghế: 50.

Số ghế trống ban đầu: 44.

---

## 2. Phân tích Input / Output

### Chức năng 1: Xem sơ đồ ghế

Input:
- Không cần nhập dữ liệu.

Output:
- Hiển thị sơ đồ ghế.
- Hiển thị số ghế trống và tổng số ghế.

Ví dụ:

Còn trống 44/50 ghế

### Chức năng 2: Đặt ghế

Input:
- Tên ghế, ví dụ A5 hoặc C5.

Output:
- Thành công: Đã đặt ghế A5.
- Đặt trùng: Lỗi: Ghế A5 đã có người đặt.
- Sai định dạng: Lỗi: Ghế không hợp lệ.
- Ngoài phòng: Lỗi: Ghế ngoài phòng chiếu.

### Chức năng 3: Hủy ghế

Input:
- Tên ghế cần hủy.

Output:
- Thành công: Đã hủy ghế A5.
- Ghế đang trống: Lỗi: Ghế A5 chưa được đặt.
- Sai định dạng: Lỗi: Ghế không hợp lệ.
- Ngoài phòng: Lỗi: Ghế ngoài phòng chiếu.

### Chức năng 4: Tìm ghế ngồi cùng nhau

Input:
- Số người k, từ 1 đến 10.

Output:
- Nếu tìm được: Gợi ý: A5 đến A7.
- Nếu không tìm được: Không còn đủ ghế liền nhau.
- Nếu k không hợp lệ: Lỗi: Số người phải là số nguyên từ 1 đến 10.

Thuật toán:
1. Duyệt từng hàng từ A đến E.
2. Duyệt từng ghế từ trái sang phải.
3. Nếu ghế trống, tăng biến đếm.
4. Nếu ghế đã đặt, đưa biến đếm về 0.
5. Khi biến đếm bằng k, trả về khối ghế đầu tiên.

### Chức năng 5: Thoát

Input:
- Người dùng nhập 5.

Output:
- Kết thúc chương trình.

---

## 3. Phân tích các trường hợp biên

| Trường hợp | Input | Kết quả |
|---|---|---|
| Ghế hợp lệ | C5 | Xử lý bình thường |
| Chữ thường | a5 | Chuyển thành A5 |
| Sai định dạng | 5B | Ghế không hợp lệ |
| Sai định dạng | CC5 | Ghế không hợp lệ |
| Chuỗi rỗng | "" | Ghế không hợp lệ |
| Ngoài hàng | F1 | Ghế ngoài phòng chiếu |
| Ngoài cột | A11 | Ghế ngoài phòng chiếu |
| Cột bằng 0 | A0 | Ghế ngoài phòng chiếu |
| Đặt trùng | A3 | Ghế đã có người đặt |
| Hủy ghế trống | B1 | Ghế chưa được đặt |
| Đủ khối ghế | B1 đến B10 | Trả về B1 đến B10 |
| Không đủ ghế | k lớn hơn số ghế trống liền nhau | Không tìm thấy |
| Số người sai | 0, 11, abc | Báo lỗi |
| Menu sai | 9 | Báo lỗi lựa chọn |

---

## 4. Luồng chương trình

1. Khởi tạo phòng chiếu 5 × 10.
2. Đánh dấu các ghế đã đặt.
3. Hiển thị menu.
4. Nhận lựa chọn của người dùng.
5. Thực hiện chức năng tương ứng.
6. Nếu có lỗi, hiển thị thông báo và quay lại menu.
7. Nếu chọn 5, kết thúc chương trình.

Mã giả:

```text
BẮT ĐẦU

    hall = make_sample_hall()

    LẶP VÔ HẠN:

        HIỂN THỊ MENU
        NHẬP choice

        NẾU choice = 1:
            render(hall)
            free_count(hall)

        NẾU choice = 2:
            NHẬP seat
            book(hall, seat)

        NẾU choice = 3:
            NHẬP seat
            cancel(hall, seat)

        NẾU choice = 4:
            NHẬP k
            find_block(hall, k)

        NẾU choice = 5:
            THOÁT

        NẾU KHÔNG:
            HIỂN THỊ LỖI MENU

KẾT THÚC
```

---

## 5. Phân tích lỗi tham chiếu list hai chiều

### 5.1. Cách tạo phòng sai

```python
hall = [["."] * 3] * 2
```

Sơ đồ tham chiếu:

```text
hall
  |
  +------> [ row_1, row_1 ]
               |
               v
          [ ".", ".", "." ]
```

Hai phần tử của hall cùng tham chiếu đến một list.

Kiểm chứng:

```python
hall = [["."] * 3] * 2

print(hall[0] is hall[1])
```

Kết quả:

```text
True
```

Khi thực hiện:

```python
hall[0][0] = "X"
```

Kết quả:

```text
X . .
X . .
```

Cả hai hàng đều thay đổi.

### 5.2. Cách tạo phòng đúng

```python
hall = []

for _ in range(2):
    hall.append(["."] * 3)
```

Sơ đồ tham chiếu:

```text
hall
  |
  +------> row_1 ------> [ ".", ".", "." ]
  |
  +------> row_2 ------> [ ".", ".", "." ]
```

Mỗi hàng là một list độc lập.

Kiểm chứng:

```python
hall = []

for _ in range(2):
    hall.append(["."] * 3)

print(hall[0] is hall[1])
```

Kết quả:

```text
False
```

Khi thực hiện:

```python
hall[0][0] = "X"
```

Kết quả:

```text
X . .
. . .
```

Chỉ hàng đầu tiên thay đổi.

---

## 6. Công thức chuyển tên ghế thành chỉ số

Tên ghế gồm chữ cái hàng và số thứ tự cột.

Ví dụ: C5.

Công thức:

```python
row_index = ord("C") - ord("A")
col_index = 5 - 1
```

Kết quả:

```text
row_index = 2
col_index = 4
```

Truy cập:

```python
hall[2][4]
```

Quy tắc tổng quát:

- Chỉ số hàng = ord(chữ hàng) - ord("A").
- Chỉ số cột = số ghế - 1.

Python sử dụng chỉ số bắt đầu từ 0 nên phải trừ 1 đối với số ghế.

---

## 7. Phân tích độ phức tạp Big-O

Gọi:

- R: Số hàng ghế.
- C: Số ghế trong mỗi hàng.

| Chức năng | Độ phức tạp | Giải thích |
|---|---|---|
| make_hall | O(R × C) | Tạo R hàng, mỗi hàng C ghế |
| parse_seat | O(1) | Chuyển tên ghế thành chỉ số |
| book | O(1) | Truy cập và thay đổi một ghế |
| cancel | O(1) | Truy cập và thay đổi một ghế |
| free_count | O(R × C) | Duyệt toàn bộ phòng |
| find_block | O(R × C) | Duyệt từng hàng, từng ghế |

### Giải thích

**Đặt ghế và hủy ghế:**

Chỉ truy cập một phần tử của list hai chiều bằng hai chỉ số.

Do đó:

O(1)

**Đếm ghế trống:**

Phải duyệt qua tất cả R hàng và C ghế.

Do đó:

O(R × C)

**Tìm khối ghế:**

Mỗi hàng được duyệt từ trái sang phải đúng một lượt.

Không quay lại những hàng đã duyệt.

Do đó:

O(R × C)

### Độ phức tạp bộ nhớ

- make_hall: O(R × C).
- Các thao tác đặt, hủy và tìm ghế: O(1) bộ nhớ phụ, không tính dữ liệu phòng.
- free_count: O(1) bộ nhớ phụ.

---

## 8. Kết luận

Chương trình sử dụng list hai chiều để quản lý sơ đồ phòng chiếu.

Các chức năng được chia thành những hàm riêng biệt:

- make_hall(): Tạo phòng chiếu.
- parse_seat(): Kiểm tra và chuyển tên ghế thành chỉ số.
- book(): Đặt ghế.
- cancel(): Hủy ghế.
- free_count(): Đếm ghế trống.
- find_block(): Tìm khối ghế liền nhau.

Việc tạo mỗi hàng bằng một list riêng giúp tránh lỗi tham chiếu chung.

Thuật toán tìm ghế liền nhau duyệt mỗi hàng một lần, đảm bảo tìm được khối ghế đầu tiên theo thứ tự hàng và cột.