# Phân tích và thiết kế — Lotte Cinema Ticket Gate CLI

## Cấu trúc dữ liệu

- `show` là dict `{mã_vé: ghế}`. Tra cứu mã vé và xóa vé khi hoàn có thời gian trung bình O(1); dict cũng giữ thứ tự chèn để thống kê theo thứ tự bán. Vé hoàn bị xóa nên không còn thuộc suất chiếu.
- `scanned` là set mã vé đã quét. Kiểm tra trùng và thêm vé trung bình O(1), không cần duyệt danh sách vé. Mã được chuẩn hóa bằng bỏ khoảng trắng đầu/cuối và viết hoa.

## Input/Output chức năng

| Chức năng | Input | Output thường | Trường hợp lỗi / bẫy |
|---|---|---|---|
| Quét vé | Mã vé | `Mời vào, ghế <ghế>.`; thêm mã vào set | Vé lạ hoặc đã hoàn: `Lỗi: Vé không thuộc suất chiếu này: <MÃ>`; đã quét: `Lỗi: Vé <MÃ> đã quét, ghế <ghế>` và không tăng số khách |
| Hoàn vé | Mã vé | `Đã hoàn vé <MÃ>.`; xóa khỏi dict | Vé lạ/đã hoàn: lỗi không thuộc suất chiếu; vé đã quét: `Lỗi: Vé đã quét, không hoàn được`, giữ nguyên dữ liệu |
| Thống kê | Chọn 1 hoặc 2 | 1: `Đã vào k/n khách`; 2: liệt kê vé chưa vào theo thứ tự bán | Danh sách rỗng: `không có`; mẫu số giảm sau hoàn vé |
| Thoát | Chọn 4 | In số khách đã vào rồi kết thúc | Lựa chọn menu sai báo `Lựa chọn không hợp lệ`, tiếp tục chạy |

Mã vé trong thông báo được chuẩn hóa thành chữ hoa. Các hàm nghiệp vụ trong `quet_ve.py` chỉ nhận dữ liệu và trả chuỗi/kết quả, không gọi `input()` hoặc `print()`.

## Luồng chương trình

1. Tạo suất chiếu bằng `make_show()` và set `scanned` rỗng.
2. Hiện menu chính. Với quét/hoàn, đọc mã và gọi hàm tương ứng; lỗi không làm kết thúc chương trình.
3. Với thống kê, hiển thị submenu: đếm khách đã vào hoặc duyệt dict theo thứ tự chèn để lấy vé chưa vào.
4. Với thoát, in `len(scanned)` và kết thúc.

## Độ phức tạp

- `scan`: trung bình O(1) thời gian, O(1) bộ nhớ bổ sung; không duyệt vé.
- `refund`: trung bình O(1) thời gian, O(1) bộ nhớ bổ sung.
- `not_arrived`: O(n) thời gian để xét n vé trong suất chiếu, O(r) bộ nhớ kết quả với r vé chưa vào.

## Bảng trạng thái cho đoạn màn hình mẫu

Giả sử các lượt sau phần trích dẫn là: hoàn `LT1002`, quét lại `LT1002`, quét `LT1003` lần hai, nhập menu sai `9`, rồi thoát. Thứ tự cột trong `scanned` là thứ tự quét thành công.

| Sau thao tác | `scanned` | Số vé còn trong suất |
|---|---|---:|
| Khởi tạo | `{}` | 8 |
| Quét LT1001 | `{LT1001}` | 8 |
| Quét lại lt1001 (bị chặn) | `{LT1001}` | 8 |
| Quét LT2001 (không thuộc suất) | `{LT1001}` | 8 |
| Quét lt1003 | `{LT1001, LT1003}` | 8 |
| Hoàn LT1002 (theo giả định chuỗi thao tác) | `{LT1001, LT1003}` | 7 |
| Quét LT1002 sau hoàn | `{LT1001, LT1003}` | 7 |
| Quét lại LT1003 | `{LT1001, LT1003}` | 7 |
| Menu sai rồi thoát | `{LT1001, LT1003}` | 7 |
