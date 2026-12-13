"""Chương trình menu dòng lệnh sơ đồ ghế CGV. Chạy: python main.py"""
from ghe_cgv import make_sample_hall, render, book, cancel, free_count, find_block


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CGV VINCOM BÀ TRIỆU - PHÒNG 3 =====")
    print("1. Xem sơ đồ ghế")
    print("2. Đặt ghế")
    print("3. Hủy ghế")
    print("4. Tìm ghế ngồi cùng nhau")
    print("5. Thoát")


def show_hall(hall):
    """Chức năng 1: in sơ đồ ghế và số ghế còn trống."""
    print(render(hall))
    free, total = free_count(hall)
    print(f"Còn trống {free}/{total} ghế")


def book_seat(hall):
    """Chức năng 2: nhập tên ghế và đặt ghế."""
    name = book(hall, input("Ghế (ví dụ C5): "))
    print(f"Đã đặt ghế {name}.")


def cancel_seat(hall):
    """Chức năng 3: nhập tên ghế và hủy ghế."""
    name = cancel(hall, input("Ghế (ví dụ C5): "))
    print(f"Đã hủy ghế {name}.")


def read_party_size():
    """Đọc số người (1-10); sai báo ValueError."""
    text = input("Số người: ")
    try:
        size = int(text)
    except ValueError:
        size = 0
    if not 1 <= size <= 10:
        raise ValueError("Số người phải là số nguyên từ 1 đến 10")
    return size


def find_seats(hall):
    """Chức năng 4: gợi ý khối ghế trống liền nhau."""
    block = find_block(hall, read_party_size())
    if block is None:
        print("Không còn đủ ghế liền nhau.")
    else:
        print(f"Gợi ý: {block[0]} đến {block[1]}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    hall = make_sample_hall()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                show_hall(hall)
            elif choice == "2":
                book_seat(hall)
            elif choice == "3":
                cancel_seat(hall)
            elif choice == "4":
                find_seats(hall)
            elif choice == "5":
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except (EOFError, KeyboardInterrupt):
            print()
            break
    print("Chúc quý khách xem phim vui vẻ!")


if __name__ == "__main__":
    main()
