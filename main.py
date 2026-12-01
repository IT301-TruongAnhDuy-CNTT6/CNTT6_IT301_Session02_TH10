"""Chương trình menu dòng lệnh bảng xếp hạng Liên Quân. Chạy: python main.py"""
from xep_hang import make_players, top_fast, rank_fast, find_player, apply_match, benchmark

SIZES = (500, 1000, 2000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GARENA LIÊN QUÂN - BẢNG XẾP HẠNG MÙA 30 =====")
    print("1. Xem top k")
    print("2. Cập nhật điểm sau trận")
    print("3. Tra cứu hạng")
    print("4. Đo so sánh bản cũ và bản mới")
    print("5. Thoát")


def _format_ms(value_ms):
    return f"{value_ms:.2f}" if value_ms < 1 else f"{value_ms:.1f}"


def top_menu(players):
    """Chức năng 1: hỏi k (số nguyên dương), in top k "<hạng>. <tên> - <điểm> điểm"."""
    count_text = input("Số người: ").strip()
    if not (count_text.isascii() and count_text.isdigit()) or int(count_text) <= 0:
        print("Lỗi: Số người phải là số nguyên dương")
        return

    if not players:
        print("Danh sách người chơi đang trống.")
        return

    k = int(count_text)
    for index, player in enumerate(top_fast(players, k), start=1):
        print(f"{index}. {player[0]} - {player[1]} điểm")


def match_menu(players):
    """Chức năng 2: hỏi tên và điểm trận; in điểm mới và hạng mới, hoặc "Lỗi: <thông báo>"."""
    name = input("Tên người chơi: ")
    delta_text = input("Điểm trận (+/-): ")
    try:
        updated_player = apply_match(players, name, delta_text)
        new_rank = rank_fast(players, updated_player[0])
        print(f"{updated_player[0]} có {updated_player[1]} điểm, hạng {new_rank}/{len(players)}.")
    except ValueError as error:
        print(f"Lỗi: {error}")


def lookup_menu(players):
    name = input("Tên người chơi: ")
    player = find_player(players, name)
    if player is None:
        print(f"Không có người chơi {name.strip()}")
        return

    rank = rank_fast(players, player[0])
    print(f"Hạng của {player[0]}: {rank}/{len(players)} ({player[1]} điểm).")


def benchmark_menu():
    """Chức năng 4: in bảng thời gian tra hạng của bản cũ và bản mới với n = 500, 1.000, 2.000."""
    rows = benchmark(SIZES)
    print("n | bản cũ (ms) | bản mới (ms)")

    prev_slow = None
    prev_fast = None
    for size, slow_ms, fast_ms in rows:
        slow_text = _format_ms(slow_ms)
        fast_text = _format_ms(fast_ms)
        if prev_slow is not None and prev_slow > 0:
            slow_text = f"{slow_text} (x{slow_ms / prev_slow:.1f})"
        if prev_fast is not None and prev_fast > 0:
            fast_text = f"{fast_text} (x{fast_ms / prev_fast:.1f})"
        print(f"{size} | {slow_text} | {fast_text}")
        prev_slow = slow_ms
        prev_fast = fast_ms


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    players = make_players()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            top_menu(players)
        elif choice == "2":
            match_menu(players)
        elif choice == "3":
            lookup_menu(players)
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print("Đã khóa bảng xếp hạng. GG!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
