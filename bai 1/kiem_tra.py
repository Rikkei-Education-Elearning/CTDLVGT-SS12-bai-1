"""Tự kiểm tra nghiệp vụ và chạy thử CLI với chuỗi input mẫu."""

import subprocess
import sys
import os

from quet_ve import make_show, not_arrived, refund, scan


def check(condition, message):
    """Dừng với thông tin rõ ràng nếu một điều kiện kiểm tra sai."""
    if not condition:
        raise AssertionError(message)


def check_scan_and_normalization():
    show = make_show()
    scanned = set()
    check(scan(show, scanned, " lt1001 ") == "Mời vào, ghế F07.", "Quét vé và chuẩn hóa")
    check(scan(show, scanned, "LT1001") == "Lỗi: Vé LT1001 đã quét, ghế F07", "Chặn quét trùng")
    check(len(scanned) == 1, "Quét trùng không làm tăng số khách")
    check(scan(show, scanned, "lt2001") == "Lỗi: Vé không thuộc suất chiếu này: LT2001", "Chặn vé lạ")


def check_refund_and_statistics():
    show = make_show()
    scanned = set()
    scan(show, scanned, "LT1001")
    check(refund(show, scanned, "LT1001") == "Lỗi: Vé đã quét, không hoàn được", "Không hoàn vé đã quét")
    check(refund(show, scanned, "LT1002") == "Đã hoàn vé LT1002.", "Hoàn vé chưa quét")
    check(scan(show, scanned, "LT1002") == "Lỗi: Vé không thuộc suất chiếu này: LT1002", "Vé hoàn không còn thuộc suất")
    check(list(show) == ["LT1001", "LT1003", "LT1004", "LT1005", "LT1006", "LT1007", "LT1008"], "Dict giữ thứ tự sau hoàn")
    check(not_arrived(show, scanned) == [(f"LT{number}", seat) for number, seat in zip(range(1003, 1009), ("G01", "G02", "G03", "H01", "H02", "H03"))], "Danh sách chưa vào giữ thứ tự bán")
    scanned.update(show)
    check(not_arrived(show, scanned) == [], "Không còn vé chưa vào")


def check_large_show_complexity_shape():
    """Kiểm tra scan thao tác qua API set/dict, không tạo bản sao hoặc duyệt show."""
    show = {f"LT{number:06d}": f"S{number}" for number in range(100000)}
    scanned = set()
    for number in range(0, 100000, 2):
        result = scan(show, scanned, f"LT{number:06d}")
        check(result.startswith("Mời vào, ghế "), "Quét lô vé lớn")
    check(len(scanned) == 50000, "Quét được 50.000 vé")


def check_cli():
    # Bao gồm vé hợp lệ, trùng, vé lạ, hoàn vé, thống kê và lựa chọn menu sai.
    user_input = "\n".join((
        "1", "LT1001", "1", "lt1001", "1", "LT2001",
        "2", "LT1002", "1", "lt1002", "2", "LT1001",
        "3", "1", "2", "3", "9", "4",
    )) + "\n"
    result = subprocess.run(
        [sys.executable, "main.py"],
        input=user_input,
        text=True,
        encoding="utf-8",
        capture_output=True,
        check=True,
        timeout=10,
        env={**os.environ, "PYTHONIOENCODING": "utf-8"},
    )
    output = result.stdout
    for expected in (
        "Mời vào, ghế F07.",
        "Lỗi: Vé LT1001 đã quét, ghế F07",
        "Lỗi: Vé không thuộc suất chiếu này: LT2001",
        "Đã hoàn vé LT1002.",
        "Lỗi: Vé không thuộc suất chiếu này: LT1002",
        "Lỗi: Vé đã quét, không hoàn được",
        "Đã vào 1/7 khách",
        "LT1003 - ghế G01",
        "Lựa chọn không hợp lệ",
        "Số khách đã vào: 1",
    ):
        check(expected in output, f"CLI thiếu thông báo: {expected}")


def main():
    checks = (
        ("scan and normalization", check_scan_and_normalization),
        ("refund and statistics", check_refund_and_statistics),
        ("100000 ticket scan", check_large_show_complexity_shape),
        ("CLI flow", check_cli),
    )
    for name, run_check in checks:
        run_check()
        print(f"PASS: {name}")
    print("PASS: all checks")


if __name__ == "__main__":
    main()
