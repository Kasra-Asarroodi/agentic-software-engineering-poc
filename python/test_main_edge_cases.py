"""Tests for product validation and inventory integrity."""

import unittest
from dataclasses import FrozenInstanceError
from types import SimpleNamespace
from decimal import Decimal

from python.inventory import Inventory, Product


class InventoryProductEdgeCaseTests(unittest.TestCase):
    def setUp(self) -> None:
        self.inventory = Inventory()
        self.product = Product("P1", "Notebook", 10, Decimal("2.50"))

    def test_rejects_unvalidated_product_without_changing_inventory(self) -> None:
        self.inventory.add_product(self.product)
        invalid_product = SimpleNamespace(product_id="P2", quantity=-1)

        with self.assertRaisesRegex(TypeError, "only add Product objects"):
            self.inventory.add_product(invalid_product)

        self.assertEqual(self.inventory.list_products(), [self.product])

    def test_rejects_duplicate_id_and_preserves_original(self) -> None:
        self.inventory.add_product(self.product)
        duplicate = Product("P1", "Pen", 1, Decimal("1.00"))
        with self.assertRaisesRegex(ValueError, "P1.*already exists"):
            self.inventory.add_product(duplicate)
        self.assertEqual(self.inventory.list_products(), [self.product])

    def test_lookup_of_missing_id_raises_descriptive_error(self) -> None:
        with self.assertRaisesRegex(KeyError, "missing.*does not exist"):
            self.inventory.get_product("missing")

    def test_returned_list_and_product_cannot_change_inventory(self) -> None:
        self.inventory.add_product(self.product)
        listed = self.inventory.list_products()
        with self.assertRaises(FrozenInstanceError):
            listed[0].quantity = -1
        listed.clear()
        self.assertEqual(self.inventory.list_products(), [self.product])

    def test_rejects_invalid_initial_quantities(self) -> None:
        self.inventory.add_product(self.product)
        for quantity in (-1, 1.5, 1.0, Decimal("1"), "1", True, False):
            with self.subTest(quantity=quantity):
                with self.assertRaisesRegex(ValueError, "non-negative integer"):
                    self.inventory.add_product(
                        Product("P2", "Pen", quantity, Decimal("1.00"))
                    )
                self.assertEqual(self.inventory.list_products(), [self.product])

    def test_rejects_invalid_prices(self) -> None:
        self.inventory.add_product(self.product)
        invalid_prices = (
            (Decimal("-0.01"), "non-negative"),
            (Decimal("1.234"), "two decimal places"),
            (Decimal("1.230"), "two decimal places"),
            (Decimal("NaN"), "finite Decimal"),
            (Decimal("sNaN"), "finite Decimal"),
            (Decimal("Infinity"), "finite Decimal"),
            (Decimal("-Infinity"), "finite Decimal"),
            (0.5, "finite Decimal"),
            (0, "finite Decimal"),
            ("1.00", "finite Decimal"),
        )
        for price, message in invalid_prices:
            with self.subTest(price=price):
                with self.assertRaisesRegex(ValueError, message):
                    self.inventory.add_product(Product("P2", "Pen", 1, price))
                self.assertEqual(self.inventory.list_products(), [self.product])

    def test_rejects_invalid_ids_and_names(self) -> None:
        for value in ("", " \t\n", None, 1):
            with self.subTest(value=value):
                with self.assertRaisesRegex(ValueError, "Product ID"):
                    Product(value, "Pen", 1, Decimal("1.00"))
                with self.assertRaisesRegex(ValueError, "Product name"):
                    Product("P2", value, 1, Decimal("1.00"))
