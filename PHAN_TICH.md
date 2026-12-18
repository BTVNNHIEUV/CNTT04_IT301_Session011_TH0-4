# Phân tích và thiết kế: Quay lại, Tiến tới VnExpress

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem bài đang đọc | bấm `1` | `Đang đọc: A100` | không có |
| 2. Mở bài | bấm `2`, mã bài (chuỗi) | `Đang đọc: A201` — mã viết hoa, bỏ khoảng trắng hai đầu | sai dạng (không phải A + 3 chữ số): `Lỗi: Mã bài phải có dạng A và 3 chữ số`; mở lại đúng bài đang đọc: `Lỗi: Bạn đang đọc bài A202`; mở bài mới thì xóa sạch `forward` (bẫy 1) |
| 3. Quay lại | bấm `3` | `Đang đọc: A201` — lấy bài gần nhất trong `back` | `back` rỗng: `Lỗi: Không có bài để quay lại` |
| 4. Tiến tới | bấm `4` | `Đang đọc: A201` — lấy bài trên đỉnh `forward` | `forward` rỗng: `Lỗi: Không có bài để tiến tới` |
| 5. Xem lịch sử | bấm `5`, menu phụ chọn `1` hoặc `2` | `1` in `back` dạng `A201, A202` (bài sẽ tới trước đứng trước), `2` in `forward` tương tự; không có thì `(trống)`; xem không làm đổi `back`, `forward` (bẫy 4) | menu phụ phím khác: `Lựa chọn không hợp lệ.` |
| 6. Thoát | bấm `6` | `Cảm ơn bạn đã đọc VnExpress!` rồi kết thúc | không có |
| Menu | phím khác | không có | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` rồi in lại menu, không dừng |

Bẫy đủ 5 bài: `back` là `deque(maxlen=5)`, append khi đã đủ thì bài cũ nhất tự rơi ra, bài vừa đọc luôn được giữ. Bẫy thứ tự: `back` nhận bài đang đọc trước khi dời nên quay lại lấy từ cuối `deque` (bài gần nhất trước); `forward` là ngăn xếp nên tiến tới `pop` ở cuối (bài vừa rời đi trước)

## 2. Luồng chương trình

1. `Reader()` khởi tạo `current = "A100"`, `back = deque(maxlen=5)` rỗng, `forward = []`
2. In menu chính rồi đọc lựa chọn, cắt khoảng trắng hai đầu
3. Chọn 1: in `Đang đọc: ` + `current`
4. Chọn 2: đọc mã bài, gọi `visit`; gặp `ValueError` thì in `Lỗi: <thông báo>`, không thì in `Đang đọc: <mã>`
5. Chọn 3: gọi `go_back`; gặp `ValueError` thì in `Lỗi: <thông báo>`, không thì in `Đang đọc: <mã>`
6. Chọn 4: gọi `go_forward`, xử lý như chọn 3
7. Chọn 5: in menu phụ rồi đọc một lựa chọn: `1` in `history(reader, "back")`, `2` in `history(reader, "forward")` dạng `mã, mã` hoặc `(trống)`, `0` về menu chính, khác in `Lựa chọn không hợp lệ.`; xong quay lại menu chính
8. Chọn 6: in `Cảm ơn bạn đã đọc VnExpress!` rồi thoát
9. Phím khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` rồi lặp lại từ menu

## 3. Trạng thái sau từng thao tác

| Thao tác | current | back (cũ -> mới) | forward (đáy -> đỉnh) |
|---|---|---|---|
| Bắt đầu | A100 | rỗng | rỗng |
| 3 Quay lại | A100 | rỗng | rỗng — lỗi `Không có bài để quay lại`, không đổi |
| 2 mở `a201` | A201 | A100 | rỗng |
| 2 mở `A202` | A202 | A100, A201 | rỗng |
| 2 mở lại `A202` | A202 | A100, A201 | rỗng — lỗi `Bạn đang đọc bài A202` |
| 3 Quay lại | A201 | A100 | A202 |
| 3 Quay lại | A100 | rỗng | A202, A201 |
| 5 lịch sử, chọn 2 | A100 | rỗng | A202, A201 — in `A201, A202` |
| 4 Tiến tới | A201 | A100 | A202 |
| 2 mở `A305` | A305 | A100, A201 | rỗng — xóa sạch `forward` |
| 4 Tiến tới | A305 | A100, A201 | rỗng — lỗi `Không có bài để tiến tới` |

## 4. deque(maxlen) và Big-O

`deque(maxlen=5)` tự bỏ phần tử đầu (cũ nhất) đúng lúc `append` khi đã đủ 5, O(1), nên không bao giờ có 6 phần tử và bài vừa đọc vẫn được giữ. Bản cũ tự xóa phần tử đầu list rồi mới thêm: phải tự tính chỉ số, dễ xóa nhầm bài vừa đọc, và mỗi lần đầy phải dời cả list O(n). `deque` cũng không cần tự kiểm tra `len` hay cắt bớt

| Thao tác | Big-O | Vì sao |
|---|---|---|
| `visit` | O(1) | `check_code` + `append` deque (tự bỏ bài cũ nếu đủ) + `forward.clear()` (list tối đa 5 phần tử) |
| `go_back` | O(1) | `append` vào `forward`, `pop()` cuối `deque` |
| `go_forward` | O(1) | `append` vào `back`, `pop()` cuối list |
| `history` | O(5) = O(1) | đảo list tối đa 5 phần tử, chỉ đọc không sửa |
| Nút Quay lại / Tiến tới | O(1) | chỉ theo `back`/`forward`, không phụ thuộc số bài đã đọc |

`forward` cũng không quá 5 phần tử vì mỗi lần tiến tới lại lấy một bài từ `back` (tối đa 5) và mở bài mới thì `forward` bị xóa sạch
