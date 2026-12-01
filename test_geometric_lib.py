import math
import unittest

import circle
import square
import rectangle
import triangle


class CircleTestCase(unittest.TestCase):
    def test_area_zero(self):
        self.assertEqual(circle.area(0), 0)

    def test_area(self):
        self.assertAlmostEqual(circle.area(2), 4 * math.pi)

    def test_perimeter_zero(self):
        self.assertEqual(circle.perimeter(0), 0)

    def test_perimeter(self):
        self.assertAlmostEqual(circle.perimeter(2), 4 * math.pi)


class SquareTestCase(unittest.TestCase):
    def test_area_zero(self):
        self.assertEqual(square.area(0), 0)

    def test_area(self):
        self.assertEqual(square.area(5), 25)

    def test_perimeter_zero(self):
        self.assertEqual(square.perimeter(0), 0)

    def test_perimeter(self):
        self.assertEqual(square.perimeter(5), 20)


class RectangleTestCase(unittest.TestCase):
    def test_area_zero(self):
        self.assertEqual(rectangle.area(10, 0), 0)

    def test_area(self):
        self.assertEqual(rectangle.area(10, 10), 100)

    def test_perimeter_zero(self):
        self.assertEqual(rectangle.perimeter(0, 0), 0)

    def test_perimeter(self):
        self.assertEqual(rectangle.perimeter(3, 4), 14)


class TriangleTestCase(unittest.TestCase):
    def test_area_zero(self):
        self.assertEqual(triangle.area(6, 0), 0)

    def test_area(self):
        self.assertEqual(triangle.area(6, 4), 12)

    def test_perimeter_zero(self):
        self.assertEqual(triangle.perimeter(0, 0, 0), 1)

    def test_perimeter(self):
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)


if __name__ == '__main__':
    unittest.main()
