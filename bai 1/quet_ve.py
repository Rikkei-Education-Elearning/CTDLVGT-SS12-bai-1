"""Các thao tác dữ liệu cho cổng soát vé Lotte Cinema."""


def normalize_code(ticket_code):
    """Chuẩn hóa mã vé: bỏ khoảng trắng hai đầu và chuyển thành chữ hoa."""
    return ticket_code.strip().upper()


def make_show():
    """Tạo suất chiếu mẫu; dict giữ thứ tự bán vé và ánh xạ mã tới ghế."""
    seats = ("F07", "F08", "G01", "G02", "G03", "H01", "H02", "H03")
    return {f"LT{1001 + index}": seat for index, seat in enumerate(seats)}


def scan(show, scanned, ticket_code):
    """Quét vé, trả về thông báo; tra cứu dict và set trung bình O(1)."""
    code = normalize_code(ticket_code)
    if code not in show:
        return f"Lỗi: Vé không thuộc suất chiếu này: {code}"
    if code in scanned:
        return f"Lỗi: Vé {code} đã quét, ghế {show[code]}"
    scanned.add(code)
    return f"Mời vào, ghế {show[code]}."


def refund(show, scanned, ticket_code):
    """Hoàn vé chưa quét; vé đã hoàn bị xóa khỏi dict suất chiếu."""
    code = normalize_code(ticket_code)
    if code not in show:
        return f"Lỗi: Vé không thuộc suất chiếu này: {code}"
    if code in scanned:
        return "Lỗi: Vé đã quét, không hoàn được"
    del show[code]
    return f"Đã hoàn vé {code}."


def not_arrived(show, scanned):
    """Liệt kê vé chưa vào theo thứ tự bán, với ghế tương ứng."""
    return [(code, seat) for code, seat in show.items() if code not in scanned]
