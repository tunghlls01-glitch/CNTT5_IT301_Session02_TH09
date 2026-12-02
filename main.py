"""Chương trình menu dòng lệnh sổ đơn The Coffee House. Chạy: python main.py"""
from bao_cao_ca import DRINKS, make_orders, report_fast, add_order, find_order, benchmark

SIZES = (5000, 10000, 20000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== THE COFFEE HOUSE HỒ CON RÙA - SỔ ĐƠN =====")
    print("1. Ghi đơn mới")
    print("2. Báo cáo cuối ca")
    print("3. Tra cứu đơn")
    print("4. Đo so sánh bản cũ và bản mới")
    print("5. Thoát")


def add_menu(orders):
    """Chức năng 1: in thực đơn đánh số, hỏi số thứ tự món và số ly; in đơn mới hoặc "Lỗi: <thông báo>"."""
    for index, drink in enumerate(DRINKS, start=1):
        print(f"{index}. {drink}")
    drink_text = input("Chọn món: ")
    cups_text = input("Số ly: ")
    try:
        code, drink, cups = add_order(orders, drink_text, cups_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    print(f"Đã ghi {code}: {cups} ly {drink}.")


def report_menu(orders):
    """Chức năng 2: báo cáo bằng report_fast với top = 3."""
    if not orders:
        print("Ca này chưa có đơn nào.")
        return

    total, drink_count, best, best_cups, recent = report_fast(orders, 3)
    print(f"Tổng: {total} ly, {drink_count} món.")
    print(f"Bán chạy nhất: {best} ({best_cups} ly).")
    print("3 đơn gần nhất:", ", ".join(recent))


def benchmark_menu():
    """Chức năng 4: in bảng thời gian bản cũ và bản mới với n = 5.000, 10.000, 20.000."""
    print("n | bản cũ (ms) | bản mới (ms)")
    previous = None
    for n, slow_ms, fast_ms in benchmark(SIZES):
        slow_text = f"{slow_ms:.1f}"
        fast_text = f"{fast_ms:.1f}"
        if previous is not None:
            previous_slow, previous_fast = previous
            slow_text += f" (x{slow_ms / previous_slow:.1f})"
            fast_text += f" (x{fast_ms / previous_fast:.1f})"
        print(f"{n} | {slow_text} | {fast_text}")
        previous = (slow_ms, fast_ms)


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    orders = make_orders()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            add_menu(orders)
        elif choice == "2":
            report_menu(orders)
        elif choice == "3":
            order = find_order(orders, input("Mã đơn: "))
            if order is None:
                print("Không tìm thấy đơn.")
            else:
                code, drink, cups = order
                print(f"{code}: {cups} ly {drink}.")
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print("Đã chốt ca. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
