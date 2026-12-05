import unittest
from rectangle import area, perimeter
class RectangleTestCase(unittest.TestCase):
    def test_zero_area(self):
        self.assertEqual(area(10, 0), 0)
    def test_square_area(self):
        self.assertEqual(area(10, 10), 100)

    def test_perimeter(self):
        self.assertEqual(perimeter(5, 10), 30)

if __name__ == 'main':
    unittest.main()