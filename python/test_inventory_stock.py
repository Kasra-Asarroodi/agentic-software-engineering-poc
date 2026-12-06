"""Acceptance tests for stock adjustments and product removal."""

import unittest
from decimal import Decimal

from python.inventory import ConfirmationRequiredError, Inventory, Product


class InventoryStockTests(unittest.TestCase):
    def setUp(self) -> None:
        self.inventory = Inventory()
        self.product = Product("P1", "Notebook", 10, Decimal("2.50"))
        self.inventory.add_product(self.product)

    def test_increases_stock(self) -> None:
        self.inventory.increase_stock("P1", 5)
        self.assertEqual(
            self.inventory.get_product("P1"), Product("P1", "Notebook", 15, Decimal("2.50"))
        )
        self.assertEqual(self.product.quantity, 10)

    def test_decreases_stock(self) -> None:
        self.inventory.decrease_stock("P1", 5)
        self.assertEqual(self.inventory.get_product("P1").quantity, 5)

    def test_decreases_stock_to_zero(self) -> None:
        self.inventory.decrease_stock("P1", 10)
        self.assertEqual(self.inventory.get_product("P1").quantity, 0)

    def test_rejects_decrease_past_available_stock_without_changes(self) -> None:
        with self.assertRaisesRegex(ValueError, "requested 15, available 10"):
            self.inventory.decrease_stock("P1", 15)
        self.assertEqual(self.inventory.list_products(), [self.product])

    def test_removes_zero_stock_product_without_confirmation(self) -> None:
        out_of_stock = Product("P2", "Pen", 0, Decimal("1.00"))
        self.inventory.add_product(out_of_stock)
        self.inventory.remove_product("P2")
        self.assertEqual(self.inventory.list_products(), [self.product])

    def test_warns_and_preserves_product_without_explicit_confirmation(self) -> None:
        message = "P1.*10 units in stock.*Confirm removal"
        with self.assertRaisesRegex(ConfirmationRequiredError, message):
            self.inventory.remove_product("P1")
        self.assertEqual(self.inventory.list_products(), [self.product])

        for confirmation in (False, 1, "yes"):
            with self.subTest(confirmation=confirmation):
                with self.assertRaisesRegex(ConfirmationRequiredError, message):
                    self.inventory.remove_product("P1", confirm=confirmation)
                self.assertEqual(self.inventory.list_products(), [self.product])

    def test_removes_product_with_stock_after_confirmation(self) -> None:
        self.inventory.remove_product("P1", confirm=True)
        self.assertEqual(self.inventory.list_products(), [])

    def test_rejects_invalid_adjustment_amounts_without_changes(self) -> None:
        for adjust in (self.inventory.increase_stock, self.inventory.decrease_stock):
            for amount in (-1, 0, 0.5, 1.0, Decimal("1"), "1", True, False):
                with self.subTest(operation=adjust.__name__, amount=amount):
                    with self.assertRaisesRegex(ValueError, "positive integer"):
                        adjust("P1", amount)
                    self.assertEqual(self.inventory.list_products(), [self.product])

    def test_rejects_adjustment_or_removal_of_missing_id_without_changes(self) -> None:
        with self.assertRaisesRegex(KeyError, "missing.*does not exist"):
            self.inventory.increase_stock("missing", 1)
        with self.assertRaisesRegex(KeyError, "missing.*does not exist"):
            self.inventory.decrease_stock("missing", 1)
        with self.assertRaisesRegex(KeyError, "missing.*does not exist"):
            self.inventory.remove_product("missing", confirm=True)
        self.assertEqual(self.inventory.list_products(), [self.product])
