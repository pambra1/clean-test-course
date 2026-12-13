import unittest
from types import SimpleNamespace

from api.controllers import Delivery


class DeliveryTests(unittest.TestCase):
    def check_fee(self, quantities, distance, expected):
        order = [SimpleNamespace(quantity=q) for q in quantities]
        self.assertEqual(Delivery.calculate(order, distance), expected)

    def test_large_distant_order(self):
        self.check_fee([5, 5, 5], 6, 7.50)

    def test_medium_order(self):
        self.check_fee([2, 2, 2], 4, 5.00)

    def test_default_fee(self):
        self.check_fee([4, 2, 3], 2, 3.50)

    def test_five_items_still_use_default_fee(self):
        self.check_fee([5], 4, 3.50)

    def test_distance_of_three_still_uses_default_fee(self):
        self.check_fee([6], 3, 3.50)
