"""Unit tests for order history. Run: python -m unittest -v"""

import os
import tempfile
import unittest

from history import load_history, save_order
from order import Order


class HistoryTests(unittest.TestCase):
    def test_save_and_load(self):
        path = os.path.join(tempfile.mkdtemp(), "orders.csv")
        order = Order("Ali")
        order.add_item("C1", "L", 2)
        order.apply_discount("LOYAL20")
        save_order(order, path)
        save_order(order, path)
        rows = load_history(path)
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[0]["customer"], "Ali")
        self.assertEqual(rows[0]["discount"], "LOYAL20")
        self.assertEqual(int(rows[0]["total"]), order.total())


if __name__ == "__main__":
    unittest.main()
