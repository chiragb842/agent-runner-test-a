import unittest

from app import add, divide, parse_number, subtract


class TestApp(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)

    def test_subtract(self):
        self.assertEqual(subtract(5, 3), 2)
        self.assertEqual(subtract(3, 5), -2)

    def test_parse_number(self):
        self.assertEqual(parse_number("2.5"), 2.5)
        self.assertEqual(parse_number("-42"), -42.0)
        self.assertEqual(parse_number("+3"), 3.0)
        self.assertEqual(parse_number("1e3"), 1000.0)

    def test_parse_number_strips_whitespace(self):
        self.assertEqual(parse_number("  2.5\n"), 2.5)
        self.assertEqual(parse_number("\t-7 "), -7.0)

    def test_parse_number_rejects_invalid_input(self):
        for value in [
            "",
            "   ",
            "total 2.5 kg",
            "12abc",
            "1 2",
            "1_000",
            "NaN",
            "nan",
            "inf",
            "-inf",
            "Infinity",
        ]:
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    parse_number(value)

    def test_parse_number_rejects_non_string_input(self):
        for value in [None, 2.5, [], {}]:
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    parse_number(value)

    def test_divide(self):
        self.assertEqual(divide(6, 2), 3)

    def test_divide_by_zero_raises_value_error(self):
        with self.assertRaisesRegex(ValueError, "^division by zero$"):
            divide(1, 0)


if __name__ == "__main__":
    unittest.main()
