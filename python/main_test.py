"""Tests for registering, retrieving and listing products."""

import unittest
from decimal import Decimal

from python.inventory import Inventory, Product


class InventoryProductTests(unittest.TestCase):
    def setUp(self) -> None:
        self.inventory = Inventory()
        self.product = Product("P1", "Notebook", 10, Decimal("2.50"))

    def test_adds_and_retrieves_product(self) -> None:
        self.inventory.add_product(self.product)
        self.assertEqual(self.inventory.get_product("P1"), self.product)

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

    def test_accepts_zero_quantity_and_zero_price(self) -> None:
        out_of_stock = Product("P2", "Pen", 0, Decimal("1.25"))
        free_product = Product("P3", "Sample", 3, Decimal("0.00"))
        self.inventory.add_product(out_of_stock)
        self.inventory.add_product(free_product)
        self.assertEqual(self.inventory.list_products(), [out_of_stock, free_product])
