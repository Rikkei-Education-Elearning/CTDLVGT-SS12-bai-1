"""CLI soát vé Lotte Cinema."""

from quet_ve import make_show, not_arrived, refund, scan


def main():
    show = make_show()
    scanned = set()
    while True:
        print("===== LOTTE CINEMA - SOÁT VÉ =====")
        print("1. Quét vé")
        print("2. Hoàn vé")
        print("3. Thống kê suất chiếu")
        print("4. Thoát")
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            code = input("Mã vé: ")
            print(scan(show, scanned, code))
        elif choice == "2":
            code = input("Mã vé: ")
            print(refund(show, scanned, code))
        elif choice == "3":
            while True:
                print("1. Số khách đã vào")
                print("2. Vé chưa vào")
                print("3. Quay lại")
                sub_choice = input("Chọn thống kê (1-3): ").strip()
                if sub_choice == "1":
                    print(f"Đã vào {len(scanned)}/{len(show)} khách")
                elif sub_choice == "2":
                    tickets = not_arrived(show, scanned)
                    if not tickets:
                        print("không có")
                    else:
                        for code, seat in tickets:
                            print(f"{code} - ghế {seat}")
                elif sub_choice == "3":
                    break
                else:
                    print("Lựa chọn không hợp lệ")
        elif choice == "4":
            print(f"Số khách đã vào: {len(scanned)}")
            break
        else:
            print("Lựa chọn không hợp lệ")


if __name__ == "__main__":
    main()
