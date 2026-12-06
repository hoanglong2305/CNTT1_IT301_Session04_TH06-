"""Chương trình menu dòng lệnh xếp pallet kho Vinamilk. Chạy: python main.py"""
from xep_pallet import ways, count_calls, layouts, parse_length, benchmark

SIZES = (20, 24, 28)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VINAMILK BÌNH DƯƠNG - XẾP PALLET =====")
    print("1. Số cách xếp một dãy kệ")
    print("2. Số lời gọi của bản không nhớ")
    print("3. Liệt kê các cách xếp")
    print("4. Đo bản không nhớ và bản lru_cache")
    print("5. Thoát")


MAX_DIGITS = 30
MAX_WAYS_LENGTH = 1000
MAX_CALLS_LENGTH = 30
MAX_LAYOUTS_LENGTH = 8


def handle_ways():
    """Chức năng 1: Tính số cách xếp một dãy kệ (1-1000 m)."""
    raw_length = input("Chiều dài dãy kệ (m): ")
    length = parse_length(raw_length, MAX_WAYS_LENGTH)
    total_ways, method = ways(length)
    text_ways = str(total_ways)
    if len(text_ways) > MAX_DIGITS:
        display = f"số có {len(text_ways)} chữ số"
    else:
        display = text_ways
    print(f"Dãy {length} m có {display} cách xếp (tính bằng {method}).")


def handle_count_calls():
    """Chức năng 2: Tính số lời gọi của bản không nhớ (1-30 m)."""
    raw_length = input("Chiều dài dãy kệ (m): ")
    length = parse_length(raw_length, MAX_CALLS_LENGTH)
    total_calls = count_calls(length)
    print(f"Bản không nhớ gọi hàm {total_calls} lần với n = {length}.")


def handle_layouts():
    """Chức năng 3: Liệt kê tất cả các cách xếp (1-8 m)."""
    raw_length = input("Chiều dài dãy kệ (m): ")
    length = parse_length(raw_length, MAX_LAYOUTS_LENGTH)
    all_layouts = layouts(length)
    print(f"{len(all_layouts)} cách: {', '.join(all_layouts)}")


def handle_benchmark():
    """Chức năng 4: Đo thời gian bản không nhớ và bản lru_cache."""
    print("n | không nhớ (ms) | lru_cache (ms)")
    for length, naive_ms, cached_ms in benchmark(SIZES):
        print(f"{length} | {naive_ms:.1f} | {cached_ms:.3f}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except (EOFError, KeyboardInterrupt):
            break

        try:
            if choice == "1":
                handle_ways()
            elif choice == "2":
                handle_count_calls()
            elif choice == "3":
                handle_layouts()
            elif choice == "4":
                handle_benchmark()
            elif choice == "5":
                print("Đã lưu phương án xếp kho. Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
