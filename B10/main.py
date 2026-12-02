"""Chương trình menu dòng lệnh bảng xếp hạng Liên Quân. Chạy: python main.py"""
from xep_hang import make_players, top_fast, rank_fast, find_player, apply_match, benchmark

SIZES = (500, 1000, 2000)


def ask(prompt):
    # hết dữ liệu nhập thì thoát luôn cho đỡ báo lỗi
    try:
        return input(prompt)
    except EOFError:
        raise SystemExit


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GARENA LIÊN QUÂN - BẢNG XẾP HẠNG MÙA 30 =====")
    print("1. Xem top k")
    print("2. Cập nhật điểm sau trận")
    print("3. Tra cứu hạng")
    print("4. Đo so sánh bản cũ và bản mới")
    print("5. Thoát")


def top_menu(players):
    s = ask("Số người: ").strip()
    if not s.isascii() or not s.isdigit() or int(s) == 0:
        print("Lỗi: Số người phải là số nguyên dương")
        return
    top = top_fast(players, int(s))
    for i, p in enumerate(top, start=1):
        print(str(i) + ". " + p[0] + " - " + str(p[1]) + " điểm")


def match_menu(players):
    name = ask("Tên người chơi: ")
    delta_text = ask("Điểm trận (+/-): ")
    try:
        p = apply_match(players, name, delta_text)
    except ValueError as e:
        print("Lỗi: " + str(e))
        return
    hang = rank_fast(players, p[0])
    print(p[0] + " có " + str(p[1]) + " điểm, hạng " + str(hang) + "/" + str(len(players)) + ".")


def rank_menu(players):
    name = ask("Tên người chơi: ")
    p = find_player(players, name)
    if p is None:
        print("Không có người chơi " + name.strip())
        return
    hang = rank_fast(players, name)
    print("Hạng của " + p[0] + ": " + str(hang) + "/" + str(len(players)) + " (" + str(p[1]) + " điểm).")


def benchmark_menu():
    print("n | bản cũ (ms) | bản mới (ms)")
    truoc = None
    for n, ms_cu, ms_moi in benchmark(SIZES):
        if truoc is None:
            print(f"{n} | {ms_cu:.1f} | {ms_moi:.2f}")
        else:
            print(f"{n} | {ms_cu:.1f} (x{ms_cu / truoc[0]:.1f}) | {ms_moi:.2f} (x{ms_moi / truoc[1]:.1f})")
        truoc = (ms_cu, ms_moi)


def main():
    players = make_players()
    while True:
        show_menu()
        choice = ask("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            top_menu(players)
        elif choice == "2":
            match_menu(players)
        elif choice == "3":
            rank_menu(players)
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print("Đã khóa bảng xếp hạng. GG!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
