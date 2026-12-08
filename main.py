from ghe_cgv import (
    make_sample_hall,
    render,
    book,
    cancel,
    free_count,
    find_block
)


def show_menu():
    print("1. Xem sơ đồ ghế")
    print("2. Đặt ghế")
    print("3. Hủy ghế")
    print("4. Tìm ghế ngồi cùng nhau")
    print("5. Thoát")


def main():
    hall = make_sample_hall()

    print("===== CGV VINCOM BÀ TRIỆU - PHÒNG 3 =====")

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            render(hall)

            total_seats = sum(len(row) for row in hall)
            available = free_count(hall)

            print(f"Còn trống {available}/{total_seats} ghế")

        elif choice == "2":
            seat = input("Ghế (ví dụ C5): ")

            try:
                seat_name = book(hall, seat)
                print(f"Đã đặt ghế {seat_name}.")

            except (ValueError, IndexError) as error:
                print(error)

        elif choice == "3":
            seat = input("Ghế (ví dụ C5): ")

            try:
                seat_name = cancel(hall, seat)
                print(f"Đã hủy ghế {seat_name}.")

            except (ValueError, IndexError) as error:
                print(error)

        elif choice == "4":
            number = input("Số người: ")

            try:
                k = int(number)
                result = find_block(hall, k)

                if result is None:
                    print("Không còn đủ ghế liền nhau.")
                else:
                    start_seat, end_seat = result
                    print(f"Gợi ý: {start_seat} đến {end_seat}")

            except ValueError:
                print(
                    "Lỗi: Số người phải là số nguyên từ 1 đến 10"
                )

        elif choice == "5":
            break

        else:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()