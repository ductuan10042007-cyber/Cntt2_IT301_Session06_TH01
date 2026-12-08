import unittest
import subprocess
import sys

from ghe_cgv import (
    make_hall,
    make_sample_hall,
    parse_seat,
    book,
    cancel,
    free_count,
    find_block
)


class TestCGVSeatMap(unittest.TestCase):

    def test_01_make_hall(self):
        hall = make_hall(5, 10)

        self.assertEqual(len(hall), 5)
        self.assertEqual(len(hall[0]), 10)

        self.assertIsNot(hall[0], hall[1])

        hall[0][0] = "X"

        self.assertEqual(hall[1][0], ".")

    def test_02_parse_seat(self):
        hall = make_sample_hall()

        self.assertEqual(parse_seat("C5", hall), (2, 4))
        self.assertEqual(parse_seat("a3", hall), (0, 2))

        for seat in ["5B", "CC5", ""]:
            with self.assertRaises(ValueError):
                parse_seat(seat, hall)

        for seat in ["F1", "A11", "A0"]:
            with self.assertRaises(IndexError):
                parse_seat(seat, hall)

    def test_03_book_and_cancel(self):
        hall = make_sample_hall()

        book(hall, "A5")

        self.assertEqual(hall[0][4], "X")

        with self.assertRaises(ValueError):
            book(hall, "A5")

        cancel(hall, "A5")

        self.assertEqual(hall[0][4], ".")

        with self.assertRaises(ValueError):
            cancel(hall, "A5")

    def test_04_free_count(self):
        hall = make_sample_hall()

        self.assertEqual(free_count(hall), 44)

        book(hall, "A5")

        self.assertEqual(free_count(hall), 43)

        cancel(hall, "A5")

        self.assertEqual(free_count(hall), 44)

    def test_05_find_block(self):
        hall = make_sample_hall()

        self.assertEqual(find_block(hall, 3), ("A5", "A7"))

        self.assertEqual(find_block(hall, 10), ("B1", "B10"))

        book(hall, "A5")
        book(hall, "A6")
        book(hall, "A7")

        self.assertEqual(find_block(hall, 3), ("B1", "B3"))

        with self.assertRaises(ValueError):
            find_block(hall, 0)

        with self.assertRaises(ValueError):
            find_block(hall, 11)

    def test_06_main_cli(self):
        user_input = "\n".join([
            "1",
            "4", "3",
            "2", "a5",
            "2", "A5",
            "3", "B1",
            "3", "A5",
            "2", "5B",
            "2", "CC5",
            "2", "",
            "2", "F1",
            "2", "A11",
            "2", "A0",
            "4", "0",
            "4", "abc",
            "4", "11",
            "9",
            "5"
        ])

        result = subprocess.run(
            [sys.executable, "main.py"],
            input=user_input,
            text=True,
            capture_output=True,
            timeout=10
        )

        output = result.stdout

        self.assertEqual(result.returncode, 0)

        expected_messages = [
            "Còn trống 44/50 ghế",
            "Gợi ý: A5 đến A7",
            "Đã đặt ghế A5.",
            "Lỗi: Ghế A5 đã có người đặt",
            "Lỗi: Ghế B1 chưa được đặt",
            "Đã hủy ghế A5.",
            "Lỗi: Ghế không hợp lệ",
            "Lỗi: Ghế ngoài phòng chiếu",
            "Lỗi: Số người phải là số nguyên từ 1 đến 10",
            "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
        ]

        for message in expected_messages:
            self.assertIn(message, output)


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(
        TestCGVSeatMap
    )

    result = unittest.TextTestRunner(verbosity=2).run(suite)

    if not result.wasSuccessful():
        sys.exit(1)