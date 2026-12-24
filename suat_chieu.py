"""CGV Showtimes: hàm nghiệp vụ (không input(), không print())."""

# Chỉ số các trường trong một suất: [mã, phim, giờ, phòng, ghế trống]
MA, PHIM, GIO, PHONG, GHE = 0, 1, 2, 3, 4


def make_shows():
    """Có sẵn: 6 suất mẫu theo thứ tự lên lịch S01..S06."""
    return [
        ["S01", "Lật Mặt 8", "19:30", "P3", 42],
        ["S02", "Doraemon", "09:15", "P1", 120],
        ["S03", "Lật Mặt 8", "09:15", "P2", 42],
        ["S04", "Mai", "21:50", "P1", 0],
        ["S05", "Doraemon", "14:00", "P2", 80],
        ["S06", "Mai", "19:30", "P1", 42],
    ]


def room_key(room):
    # (độ dài, chuỗi) để P2 đứng trước P10
    return (len(room), room)


def sort_shows(shows, criterion):
    """Trả LIST MỚI đã xếp theo tiêu chí 1/2/3; không sửa lịch gốc.
    Một lần sorted với khóa tuple; phần giảm dần chỉ đổi dấu (-ghế)."""
    match criterion:
        case 1:   # giờ tăng, cùng giờ phòng tăng
            def key(s):
                return (s[GIO], room_key(s[PHONG]), s[MA])
        case 2:   # ghế giảm (đổi dấu), cùng ghế giờ tăng, rồi phòng tăng
            def key(s):
                return (-s[GHE], s[GIO], room_key(s[PHONG]), s[MA])
        case 3:   # tên phim A-Z, cùng phim giờ tăng, rồi phòng tăng
            def key(s):
                return (s[PHIM].casefold(), s[GIO], room_key(s[PHONG]), s[MA])
        case _:
            raise ValueError("Tiêu chí phải là 1, 2 hoặc 3")
    return sorted(shows, key=key)


def find_show(shows, code):
    """Tìm suất theo mã, không phân biệt hoa thường; không thấy trả None."""
    wanted = str(code).strip().upper()
    for show in shows:
        if show[MA].upper() == wanted:
            return show
    return None


def available_shows(shows):
    """Các suất còn ghế, xếp theo tiêu chí 1."""
    return sort_shows([s for s in shows if s[GHE] > 0], 1)


def book_tickets(shows, code, quantity):
    """Đặt vé: trừ ghế tại chỗ, trả số ghế còn lại. Sai thì ném ValueError."""
    code_text = str(code).strip().upper()
    show = find_show(shows, code_text)
    if show is None:
        raise ValueError(f"Không có suất {code_text}")
    if show[GHE] == 0:
        raise ValueError(f"Suất {show[MA]} đã hết vé")
    if isinstance(quantity, bool) or not isinstance(quantity, int) \
            or quantity < 1 or quantity > show[GHE]:
        raise ValueError(f"Số vé phải từ 1 đến {show[GHE]}")
    show[GHE] -= quantity
    return show[GHE]


def format_show(index, show):
    """Một dòng hiển thị: '1. S02 | 09:15 | P1 | Doraemon | 120 ghế'."""
    return f"{index}. {show[MA]} | {show[GIO]} | {show[PHONG]} | {show[PHIM]} | {show[GHE]} ghế"
