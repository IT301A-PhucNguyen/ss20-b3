"""Tự kiểm tra: python kiem_tra.py (4 mục). Do mình tự viết vì đề không kèm bản gốc."""
import random, re, subprocess, sys, time
from suat_chieu import make_shows, sort_shows, book_tickets, available_shows, find_show

def codes(lst): return [s[0] for s in lst]
ok_all = True
def check(name, cond):
    global ok_all
    print(("  OK  " if cond else "  LỖI ") + name)
    ok_all &= bool(cond)

print("Mục 1: thứ tự 3 tiêu chí và các bẫy 1-3")
shows = make_shows(); before = [s[:] for s in shows]
check("tiêu chí 1", codes(sort_shows(shows, 1)) == ["S02","S03","S05","S06","S01","S04"])
check("tiêu chí 2 (bẫy 1: 42 ghế giờ tăng, không đảo)", codes(sort_shows(shows, 2)) == ["S02","S05","S03","S06","S01","S04"])
check("tiêu chí 3", codes(sort_shows(shows, 3)) == ["S02","S05","S03","S01","S06","S04"])
check("bẫy 3: lịch gốc không đổi, trả list mới", shows == before and sort_shows(shows, 1) is not shows)
try: sort_shows(shows, 5); check("tiêu chí sai báo lỗi", False)
except ValueError as e: check("tiêu chí sai báo lỗi", str(e) == "Tiêu chí phải là 1, 2 hoặc 3")

print("Mục 2: đặt vé và bẫy 4")
def err(code, q):
    try: book_tickets(shows, code, q)
    except ValueError as e: return str(e)
check("đặt 80 vé S05 còn 0", book_tickets(shows, "s05", 80) == 0)
check("suất hết vé", err("S05", 1) == "Suất S05 đã hết vé" and err("S04", 1) == "Suất S04 đã hết vé")
check("mã không có", err("S99", 1) == "Không có suất S99")
check("số vé sai", err("S01", 43) == "Số vé phải từ 1 đến 42" and err("S01", 0) == "Số vé phải từ 1 đến 42")
check("suất về 0 ghế biến khỏi chức năng 3", codes(available_shows(shows)) == ["S02","S03","S06","S01"])

print("Mục 3: bẫy 5, 20.000 suất")
random.seed(1)
big = [[f"X{i}", random.choice("ABCDE"), f"{random.randint(8,23):02d}:{random.choice(['00','15','30'])}", f"P{random.randint(1,12)}", random.randint(0,200)] for i in range(20000)]
t = time.perf_counter()
for c in (1, 2, 3): sort_shows(big, c)
dt = time.perf_counter() - t
check(f"3 tiêu chí trong {dt:.2f}s (< 2s mỗi tiêu chí)", dt < 2)
src = open("suat_chieu.py", encoding="utf-8").read()
check("không dùng reverse / .sort()", "reverse" not in src and ".sort(" not in src)
check("chỉ một lần sorted(", len(re.findall(r"(?<![A-Za-z_])sorted\(", src)) == 1)

print("Mục 4: chạy main.py với dữ liệu sai")
inp = "\n".join(["1","1","1","2","1","5","2","S05","80","2","s05","2","S99","2","S01","99","2","S01","abc","7","3","1","x","4"]) + "\n"
out = subprocess.run([sys.executable, "main.py"], input=inp, capture_output=True, text=True, timeout=10).stdout
for line in ["1. S02 | 09:15 | P1 | Doraemon | 120 ghế", "Lỗi: Tiêu chí phải là 1, 2 hoặc 3", "Đã đặt vé suất S05, còn 0 ghế",
             "Lỗi: Suất S05 đã hết vé", "Lỗi: Không có suất S99", "Lỗi: Số vé phải từ 1 đến 42", "Lỗi: Chức năng phải từ 1 đến 4"]:
    check(line, line in out)
check("thoát bình thường", out.rstrip().endswith("Tạm biệt!"))
print("\nĐẠT CẢ 4 MỤC" if ok_all else "\nCÒN LỖI")
sys.exit(0 if ok_all else 1)
