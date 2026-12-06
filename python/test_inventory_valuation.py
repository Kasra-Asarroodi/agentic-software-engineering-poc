"""Acceptance tests for monetary valuation in AUD."""

import unittest
from decimal import Decimal, localcontext

from python.inventory import Inventory, Product


class InventoryValuationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.inventory = Inventory()

    def test_empty_inventory_returns_decimal_zero_to_two_places(self) -> None:
        total = self.inventory.total_value()
        self.assertEqual(total, Decimal("0.00"))
        self.assertEqual(total.as_tuple().exponent, -2)

    def test_totals_multiple_products_and_counts_zero_contributions(self) -> None:
        self.inventory.add_product(Product("P1", "Notebook", 3, Decimal("2.50")))
        self.inventory.add_product(Product("P2", "Pen", 4, Decimal("1")))
        self.inventory.add_product(Product("P3", "Folder", 0, Decimal("1.25")))
        self.inventory.add_product(Product("P4", "Sample", 5, Decimal("0.00")))
        total = self.inventory.total_value()
        self.assertEqual(total, Decimal("11.50"))
        self.assertEqual(total.as_tuple().exponent, -2)

    def test_decimal_prices_sum_exactly(self) -> None:
        self.inventory.add_product(Product("P1", "A", 3, Decimal("0.10")))
        self.inventory.add_product(Product("P2", "B", 1, Decimal("0.20")))
        self.assertEqual(self.inventory.total_value(), Decimal("0.50"))

    def test_large_values_remain_exact_under_a_low_precision_context(self) -> None:
        self.inventory.add_product(Product("P1", "A", 10**30, Decimal("0.01")))
        self.inventory.add_product(Product("P2", "B", 2, Decimal("0.01")))
        with localcontext() as context:
            context.prec = 3
            context.Emax = 9
            total = self.inventory.total_value()
            self.assertEqual(context.prec, 3)
            self.assertEqual(context.Emax, 9)
        self.assertEqual(total, Decimal("10000000000000000000000000000.02"))

    def test_total_reflects_updates_and_removals(self) -> None:
        self.inventory.add_product(Product("P1", "Notebook", 2, Decimal("2.50")))
        self.inventory.add_product(Product("P2", "Pen", 1, Decimal("1.00")))
        self.inventory.increase_stock("P1", 2)
        self.inventory.decrease_stock("P2", 1)
        self.assertEqual(self.inventory.total_value(), Decimal("10.00"))
        self.inventory.remove_product("P1", confirm=True)
        self.assertEqual(self.inventory.total_value(), Decimal("0.00"))
