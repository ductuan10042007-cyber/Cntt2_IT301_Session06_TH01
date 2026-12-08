def make_hall(rows, cols):
    hall = []

    for _ in range(rows):
        hall.append(["."] * cols)

    return hall


def make_sample_hall():
    hall = make_hall(5, 10)

    hall[0][2] = "X"
    hall[0][3] = "X"

    hall[2][4] = "X"
    hall[2][5] = "X"
    hall[2][6] = "X"

    hall[4][0] = "X"

    return hall


def render(hall):
    for row_index, row in enumerate(hall):
        row_name = chr(65 + row_index)
        print(row_name, " ", " ".join(row))

    print("   ======MÀN HÌNH======")


def parse_seat(seat, hall):
    seat = seat.strip().upper()

    if len(seat) < 2:
        raise ValueError("Lỗi: Ghế không hợp lệ")

    row_name = seat[0]
    col_name = seat[1:]

    if not row_name.isalpha() or not col_name.isdigit():
        raise ValueError("Lỗi: Ghế không hợp lệ")

    if len(row_name) != 1:
        raise ValueError("Lỗi: Ghế không hợp lệ")

    row_index = ord(row_name) - ord("A")
    col_index = int(col_name) - 1

    if (
        row_index < 0
        or row_index >= len(hall)
        or col_index < 0
        or col_index >= len(hall[0])
    ):
        raise IndexError("Lỗi: Ghế ngoài phòng chiếu")

    return row_index, col_index


def book(hall, seat):
    row_index, col_index = parse_seat(seat, hall)

    seat_name = seat.strip().upper()

    if hall[row_index][col_index] == "X":
        raise ValueError(
            f"Lỗi: Ghế {seat_name} đã có người đặt"
        )

    hall[row_index][col_index] = "X"

    return seat_name


def cancel(hall, seat):
    row_index, col_index = parse_seat(seat, hall)

    seat_name = seat.strip().upper()

    if hall[row_index][col_index] == ".":
        raise ValueError(
            f"Lỗi: Ghế {seat_name} chưa được đặt"
        )

    hall[row_index][col_index] = "."

    return seat_name


def free_count(hall):
    count = 0

    for row in hall:
        for seat in row:
            if seat == ".":
                count += 1

    return count


def find_block(hall, k):
    if not isinstance(k, int) or isinstance(k, bool) or k < 1 or k > 10:
        raise ValueError(
            "Lỗi: Số người phải là số nguyên từ 1 đến 10"
        )

    for row_index, row in enumerate(hall):
        consecutive = 0

        for col_index, seat in enumerate(row):
            if seat == ".":
                consecutive += 1
            else:
                consecutive = 0

            if consecutive == k:
                start_col = col_index - k + 1
                end_col = col_index

                row_name = chr(65 + row_index)

                start_seat = f"{row_name}{start_col + 1}"
                end_seat = f"{row_name}{end_col + 1}"

                return start_seat, end_seat

    return None