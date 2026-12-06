"""Acceptance tests for product registration, lookup and listing."""

import unittest
from dataclasses import FrozenInstanceError
from decimal import Decimal

from python.inventory import Inventory, Product


class ProductRegistrationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.inventory = Inventory()
        self.product = Product("P1", "Notebook", 10, Decimal("2.50"))

    def test_adds_and_retrieves_product(self) -> None:
        self.inventory.add_product(self.product)
        self.assertEqual(self.inventory.get_product("P1"), self.product)

    def test_rejects_duplicate_id_and_preserves_original(self) -> None:
        self.inventory.add_product(self.product)
        duplicate = Product("P1", "Pen", 1, Decimal("1.00"))
        with self.assertRaisesRegex(ValueError, "P1.*already exists"):
            self.inventory.add_product(duplicate)
        self.assertEqual(self.inventory.list_products(), [self.product])

    def test_lookup_of_missing_id_raises_descriptive_error(self) -> None:
        with self.assertRaisesRegex(KeyError, "missing.*does not exist"):
            self.inventory.get_product("missing")

    def test_ids_are_exact_and_names_are_preserved(self) -> None:
        products = [
            self.product,
            Product("p1", "  Pen  ", 1, Decimal("1.00")),
            Product(" P1 ", "Folder", 2, Decimal("2.00")),
        ]
        for product in products:
            self.inventory.add_product(product)
        for product in products:
            self.assertEqual(self.inventory.get_product(product.product_id), product)
        self.assertEqual(self.inventory.get_product("p1").name, "  Pen  ")

    def test_lists_empty_inventory(self) -> None:
        self.assertEqual(self.inventory.list_products(), [])

    def test_lists_products_in_insertion_order(self) -> None:
        another = Product("A1", "Pen", 1, Decimal("1.00"))
        self.inventory.add_product(self.product)
        self.inventory.add_product(another)
        self.assertEqual(self.inventory.list_products(), [self.product, another])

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

    def test_accepts_zero_quantity_and_zero_price(self) -> None:
        out_of_stock = Product("P2", "Pen", 0, Decimal("1.25"))
        free_product = Product("P3", "Sample", 3, Decimal("0.00"))
        self.inventory.add_product(out_of_stock)
        self.inventory.add_product(free_product)
        self.assertEqual(self.inventory.list_products(), [out_of_stock, free_product])

    def test_rejects_invalid_ids_and_names(self) -> None:
        for value in ("", " \t\n", None, 1):
            with self.subTest(value=value):
                with self.assertRaisesRegex(ValueError, "Product ID"):
                    Product(value, "Pen", 1, Decimal("1.00"))
                with self.assertRaisesRegex(ValueError, "Product name"):
                    Product("P2", value, 1, Decimal("1.00"))
