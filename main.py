"""CGV Showtimes CLI."""
from suat_chieu import (make_shows, sort_shows, find_show, available_shows,
                        book_tickets, format_show)


def read_line(prompt):
    # Hết dữ liệu nhập (EOF) thì coi như thoát
    try:
        return input(prompt).strip()
    except EOFError:
        return None


def print_list(shows):
    for index, show in enumerate(shows, start=1):
        print(format_show(index, show))


def show_menu():
    print("===== CGV - LỊCH SUẤT CHIẾU =====")
    print("1. Xem lịch theo tiêu chí")
    print("2. Đặt vé")
    print("3. Xem suất còn vé")
    print("4. Thoát")


def view_by_criterion(shows):
    print("1. Theo giờ chiếu")
    print("2. Nhiều ghế trống nhất")
    print("3. Theo tên phim")
    text = read_line("Chọn tiêu chí (1-3): ")
    try:
        criterion = int(text)
        print_list(sort_shows(shows, criterion))
    except (ValueError, TypeError):
        print("Lỗi: Tiêu chí phải là 1, 2 hoặc 3")


def book(shows):
    code = read_line("Mã suất: ")
    if code is None:
        return
    # Kiểm tra mã/hết vé trước khi hỏi số vé
    show = find_show(shows, code)
    if show is None:
        print(f"Lỗi: Không có suất {code.upper()}")
        return
    if show[4] == 0:
        print(f"Lỗi: Suất {show[0]} đã hết vé")
        return
    text = read_line("Số vé: ")
    try:
        quantity = int(text)
    except (ValueError, TypeError):
        quantity = 0   # không phải số: để book_tickets báo lỗi khoảng
    try:
        left = book_tickets(shows, code, quantity)
        print(f"Đã đặt vé suất {show[0]}, còn {left} ghế")
    except ValueError as error:
        print(f"Lỗi: {error}")


def main():
    shows = make_shows()
    while True:
        show_menu()
        choice = read_line("Chọn chức năng (1-4): ")
        match choice:
            case "1":
                view_by_criterion(shows)
            case "2":
                book(shows)
            case "3":
                remaining = available_shows(shows)
                if remaining:
                    print_list(remaining)
                else:
                    print("Hiện không còn suất nào còn vé")
            case "4" | None:
                print("Tạm biệt!")
                break
            case _:
                print("Lỗi: Chức năng phải từ 1 đến 4")
        print()


if __name__ == "__main__":
    main()
