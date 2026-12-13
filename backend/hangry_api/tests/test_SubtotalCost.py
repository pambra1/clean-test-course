import unittest
from types import SimpleNamespace

from api.controllers import Subtotal


def line(quantity, price):
    return SimpleNamespace(quantity=quantity, item=SimpleNamespace(price=price))


class SubtotalTests(unittest.TestCase):
    def test_simple_cost(self):
        order = [line(5, 1.0) for _ in range(3)]
        self.assertEqual(Subtotal.calculate(order), 15)

    def test_complex_cost(self):
        order = [line(2, 3.5), line(1, 4.5)]
        self.assertEqual(Subtotal.calculate(order), 11.5)
