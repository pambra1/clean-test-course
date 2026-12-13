import unittest

from api.controllers import Tax


class TaxTests(unittest.TestCase):
    def test_default_delivery_fee(self):
        self.assertEqual(Tax.calculate(15, 3.50), 1.53)

    def test_custom_delivery_fee(self):
        self.assertEqual(Tax.calculate(15, 2.50), 1.44)
