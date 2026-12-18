"""Chương trình menu dòng lệnh đọc báo VnExpress. Chạy: python main.py"""
from doc_bao import Reader, visit, go_back, go_forward, history


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VNEXPRESS - ĐỌC BÁO =====")
    print("1. Xem bài đang đọc")
    print("2. Mở bài")
    print("3. Quay lại")
    print("4. Tiến tới")
    print("5. Xem lịch sử")
    print("6. Thoát")


def show_history_menu():
    """In menu phụ của chức năng Xem lịch sử."""
    print()
    print("----- LỊCH SỬ -----")
    print("1. Danh sách quay lại được")
    print("2. Danh sách tiến tới được")
    print("0. Về menu chính")


def show_history(reader):
    """Menu phụ: đọc một lựa chọn rồi in danh sách tương ứng; xem không làm đổi back, forward."""
    show_history_menu()
    choice = input("Chọn (0-2): ").strip()
    if choice == "1":
        codes = history(reader, "back")
        print(", ".join(codes) if codes else "(trống)")
    elif choice == "2":
        codes = history(reader, "forward")
        print(", ".join(codes) if codes else "(trống)")
    elif choice == "0":
        return
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    reader = Reader()
    show_menu()
    while True:
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":                      # xem bài đang đọc
            print(f"Đang đọc: {reader.current}")

        elif choice == "2":                    # mở bài
            code_text = input("Mã bài: ")
            try:
                print(f"Đang đọc: {visit(reader, code_text)}")
            except ValueError as error:
                print("Lỗi:", error)

        elif choice == "3":                    # quay lại
            try:
                print(f"Đang đọc: {go_back(reader)}")
            except ValueError as error:
                print("Lỗi:", error)

        elif choice == "4":                    # tiến tới
            try:
                print(f"Đang đọc: {go_forward(reader)}")
            except ValueError as error:
                print("Lỗi:", error)

        elif choice == "5":                    # xem lịch sử, menu phụ
            show_history(reader)

        elif choice == "6":                    # thoát
            print("Cảm ơn bạn đã đọc VnExpress!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")

        show_menu()


if __name__ == "__main__":
    main()
