# Phân tích: CGV Showtimes CLI

> Lưu ý: đề không kèm bản gốc `suat_chieu.py`/`kiem_tra.py`, nên tên hàm, thông báo ngoài đề (vd. "Chức năng phải từ 1 đến 4") và test là do mình tự đặt; có thể khác bản của thầy.

## 1. Input / Output

| Chức năng | Input | Output thường | Bẫy |
|---|---|---|---|
| 1. Xem lịch | tiêu chí 1/2/3 | danh sách đã xếp, đánh số từ 1 | tiêu chí 5, `abc`: `Lỗi: Tiêu chí phải là 1, 2 hoặc 3`; lịch gốc không đổi (bẫy 3) |
| 2. Đặt vé | mã suất (không phân biệt hoa/thường), số vé | `Đã đặt vé suất S05, còn 0 ghế` | mã lạ: `Không có suất S99`; 0 ghế: `Suất S04 đã hết vé`; số vé sai/không phải số: `Số vé phải từ 1 đến 42` |
| 3. Suất còn vé | không | các suất ghế > 0, theo tiêu chí 1 | suất về 0 ghế biến mất; không còn suất nào thì in thông báo riêng |
| 4. Thoát | không | thoát vòng lặp | hết dữ liệu nhập (EOF) cũng thoát |

Luồng: `lặp: in menu → đọc lựa chọn → match: "1" xem lịch | "2" đặt vé | "3" suất còn vé | "4" thoát | khác: báo lỗi`. Mọi lỗi nghiệp vụ là `ValueError` được `main.py` bắt và in sau `Lỗi:`, nên chương trình không dừng. Khi đặt vé, kiểm tra mã và hết vé trước rồi mới hỏi số vé (đây là cách mình chọn).

## 2. Khóa tuple và cách Python so sánh

| Tiêu chí | Khóa |
|---|---|
| 1 | `(giờ, phòng, mã)` |
| 2 | `(-ghế, giờ, phòng, mã)` |
| 3 | `(tên phim, giờ, phòng, mã)` |

Python so hai tuple **từng phần tử từ trái sang phải**: gặp cặp đầu tiên khác nhau thì kết quả quyết định ở đó; nếu bằng nhau thì xét phần tử kế; hết mà vẫn bằng thì hai tuple bằng. Giờ dạng `"HH:MM"` so chuỗi vẫn đúng thứ tự thời gian. Muốn giảm dần chỉ ở ghế thì **đổi dấu** `-ghế` (số) và giữ các phần còn lại tăng dần; không cần `reverse`. Phòng so theo `(độ dài, chuỗi)` để P2 đứng trước P10. Phần tử cuối `mã` chỉ để thứ tự luôn xác định.

## 3. Chạy tay tiêu chí 2

| Suất | Khóa `(-ghế, giờ, phòng)` |
|---|---|
| S01 | (-42, "19:30", P3) |
| S02 | (-120, "09:15", P1) |
| S03 | (-42, "09:15", P2) |
| S04 | (0, "21:50", P1) |
| S05 | (-80, "14:00", P2) |
| S06 | (-42, "19:30", P1) |

Xếp tăng: -120 (S02), -80 (S05), nhóm -42: giờ "09:15" S03, rồi "19:30" có S06 (P1) trước S01 (P3), cuối 0 (S04).
Kết quả: **S02, S05, S03, S06, S01, S04** (khớp màn hình mẫu).

## 4. Vì sao `(ghế, giờ, phòng)` + `reverse=True` sai

`reverse=True` đảo **toàn bộ** khóa, nên giờ và phòng cũng giảm dần. Ở nhóm 42 ghế: S01 (19:30, P3) → S06 (19:30, P1) → S03 (09:15, P2). Kết quả sai cả danh sách: **S02, S05, S01, S06, S03, S04**: giờ muộn trước giờ sớm, cùng giờ thì phòng lớn trước. Đúng phải là S03, S06, S01.

## 5. Big-O và `sorted` so với `list.sort()`

- `sort_shows`: tạo khóa O(n), Timsort O(n log n) so sánh, mỗi so sánh tuple O(1) (số trường cố định). Tổng **O(n log n)** thời gian, **O(n)** bộ nhớ phụ (list mới). Đo trên 20.000 suất: khoảng 0,06 giây cho cả 3 tiêu chí (máy sandbox, bạn chạy lại trên máy mình).
- `sorted` trả **list mới**, không đụng list gốc (đúng bẫy 3). Phương thức `list.sort()` xếp **tại chỗ** và trả `None`, làm mất thứ tự lên lịch; dùng `x = a.sort()` sẽ được `None`.

## 6. Kiểm tra

`python kiem_tra.py` đạt cả 4 mục: thứ tự 3 tiêu chí + bẫy 1-3; đặt vé + bẫy 4; 20.000 suất + quét mã nguồn (không `reverse`, không `.sort()`, một lần `sorted`); chạy `main.py` với đầu vào sai.
