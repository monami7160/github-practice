import unittest

from simple_math import (
    add_numbers,
    calculate_average,
    divide_numbers,
    find_largest_number,
    is_even,
    multiply_numbers,
)


class TestSimpleMath(unittest.TestCase):
    """simple_math.py에 있는 함수들이 잘 동작하는지 확인합니다."""

    def test_add_numbers(self):
        self.assertEqual(add_numbers(2, 3), 5)

    def test_multiply_numbers(self):
        self.assertEqual(multiply_numbers(4, 5), 20)

    def test_divide_numbers(self):
        self.assertEqual(divide_numbers(10, 2), 5)

    def test_divide_numbers_with_zero(self):
        with self.assertRaises(ValueError):
            divide_numbers(10, 0)

    def test_calculate_average(self):
        self.assertEqual(calculate_average([10, 20, 30]), 20)

    def test_calculate_average_with_empty_list(self):
        with self.assertRaises(ValueError):
            calculate_average([])

    def test_find_largest_number(self):
        self.assertEqual(find_largest_number([3, 9, 1, 7]), 9)

    def test_find_largest_number_with_empty_list(self):
        with self.assertRaises(ValueError):
            find_largest_number([])

    def test_is_even(self):
        self.assertTrue(is_even(8))
        self.assertFalse(is_even(7))


if __name__ == "__main__":
    unittest.main()
