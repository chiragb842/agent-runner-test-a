import unittest

from app import add, divide, parse_number


class TestApp(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)

    def test_parse_number(self):
        self.assertEqual(parse_number("total 2.5 kg"), 2.5)

    def test_divide(self):
        self.assertEqual(divide(6, 2), 3)


if __name__ == "__main__":
    unittest.main()
