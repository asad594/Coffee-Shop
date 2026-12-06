"""Unit tests for the Coffee Shop order logic. Run: python -m unittest -v"""

import unittest

from order import Order


class OrderTests(unittest.TestCase):
    def setUp(self):
        self.order = Order("Test")
        self.order.add_item("C2", "M", 2)   # 2 x 550 = 1100
        self.order.add_item("B1", "S", 1)   # 1 x 320 =  320

    def test_subtotal(self):
        self.assertEqual(self.order.subtotal(), 1420)

    def test_same_item_is_merged(self):
        self.order.add_item("C2", "M", 1)
        self.assertEqual(len(self.order.items), 2)
        self.assertEqual(self.order.subtotal(), 1970)

    def test_remove_item(self):
        self.assertTrue(self.order.remove_item("B1", "S"))
        self.assertEqual(self.order.subtotal(), 1100)

    def test_tax_and_total(self):
        self.assertEqual(self.order.tax(), 71)
        self.assertEqual(self.order.total(), 1491)

    def test_discount(self):
        self.order.apply_discount("student10")
        self.assertEqual(self.order.discount(), 142)
        self.assertEqual(self.order.total(), 1420 - 142 + 64)

    def test_invalid_inputs(self):
        with self.assertRaises(KeyError):
            self.order.add_item("X9", "M")
        with self.assertRaises(ValueError):
            self.order.add_item("C1", "S", 0)
        with self.assertRaises(KeyError):
            self.order.apply_discount("FREECOFFEE")


if __name__ == "__main__":
    unittest.main()
