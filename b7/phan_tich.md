
# PHÂN TÍCH BÀI TẬP 07 - SESSION 05

## 1. Phân tích lỗi pop()

Giả sử giỏ có 3 món:

_data = ["A", "B", "C"]
_size = 3

Gọi pop(0).

Sau vòng dịch:
- j = 0: _data[0] = _data[1], tức là "B".
- j = 1: _data[1] = _data[2], tức là "C".

Kết quả lúc này:

_data = ["B", "C", "C"]
_size = 3

Mảng bị lặp món cuối vì chương trình chưa thực hiện đủ các bước.

Thiếu 2 bước:
1. Giảm _size đi 1.
2. Gán None vào ô cuối vừa bỏ trống.

Sau khi sửa:

_data = ["B", "C", None]
_size = 2

Lần gọi pop() đầu tiên trả đúng "Chè" vì chương trình lấy giá trị ở chỉ số cuối trước khi dịch. Tuy nhiên, giỏ vẫn còn "Chè" vì _size không giảm và ô cuối không được gán None.

## 2. Phân tích lỗi remove()

Giỏ sau hai lần pop của mã cũ:

_data = ["Trà đá", "Bánh mì", "Trà đá", "Chè", "Chè"]
_size = 5

Gọi remove("Trà đá").

| j | So sánh | _data sau vòng lặp | _size |
|---|---|---|---|
| 0 | Trà đá == Trà đá | ["Bánh mì", "Trà đá", "Chè", "Chè", "Chè"] | 5 |
| 1 | Trà đá == Trà đá | ["Bánh mì", "Chè", "Chè", "Chè", "Chè"] | 5 |
| 2 | Chè != Trà đá | Không đổi | 5 |
| 3 | Chè != Trà đá | Không đổi | 5 |
| 4 | Chè != Trà đá | Không đổi | 5 |

Vòng lặp không dừng sau lần khớp đầu vì trong mã cũ không có lệnh return hoặc break.

Ngoài ra, pop() cũ không giảm _size nên các lần xóa chỉ ghi đè dữ liệu, không thực sự làm giỏ ngắn đi.

Nếu pop() đã sửa nhưng remove() vẫn không dừng sau lần khớp đầu, khi xóa hai ly "Trà đá" liền nhau:
- Xóa ly đầu tiên, ly thứ hai dồn lên vị trí vừa xóa.
- Vòng lặp tăng j nên bỏ qua vị trí đó.
- Ly "Trà đá" thứ hai vẫn còn trong giỏ.

Vì vậy, remove() phải return ngay sau khi pop(j).

## 3. Số lượt checks và moves

Giả sử giỏ có n món và gọi remove(value).

| Trường hợp | checks | moves |
|---|---:|---:|
| Món ở đầu | 1 | n - 1 |
| Món ở cuối | n | 0 |
| Không có món | n | 0 |

Giải thích:
- checks tăng 1 sau mỗi lần so sánh.
- moves tăng 1 cho mỗi tham chiếu được dịch sang trái.
- Xóa món ở vị trí j cần dịch n - j - 1 tham chiếu.

Độ phức tạp:
- pop(): O(n) thời gian trong trường hợp xấu nhất.
- remove(): O(n) thời gian trong trường hợp xấu nhất.
- Bộ nhớ phụ: O(1).

## 4. Các bộ dữ liệu kiểm thử

### Trường hợp 1: Giỏ một món

Đầu vào:
["Trà đá"]

Thực hiện pop().

Kết quả mong đợi:
- Giá trị trả về: "Trà đá".
- Giỏ: [].
- Số món: 0.
- Ô dữ liệu cuối được gán None.

### Trường hợp 2: Pop trên giỏ rỗng

Đầu vào:
[]

Thực hiện pop().

Kết quả mong đợi:
- Phát sinh IndexError.
- Giỏ vẫn rỗng.

### Trường hợp 3: Hai món trùng liền nhau

Đầu vào:
["Trà đá", "Trà đá", "Bánh mì"]

Thực hiện remove("Trà đá").

Kết quả mong đợi:
["Trà đá", "Bánh mì"]

Chỉ xóa lần xuất hiện đầu tiên.

### Trường hợp 4: Bỏ món không có trong giỏ

Đầu vào:
["Phở bò", "Bánh mì"]

Thực hiện remove("Cơm tấm").

Kết quả mong đợi:
- Phát sinh ValueError("không tìm thấy món").
- Giỏ không thay đổi.

## 5. Kết luận

Lỗi của pop() là quên giảm _size và quên gán None vào ô cuối.

Lỗi của remove() là không dừng sau khi xóa lần xuất hiện đầu tiên và không báo ValueError khi không tìm thấy món.

Sau khi sửa:
- pop() lấy đúng món, dịch phần tử, giảm kích thước và giải phóng tham chiếu thừa.
- remove() chỉ xóa lần xuất hiện đầu tiên.
- Giỏ giữ đúng thứ tự và số lượng món.
