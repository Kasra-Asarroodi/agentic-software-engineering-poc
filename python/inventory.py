"""In-memory inventory for products priced in AUD."""

from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class Product:
    """A validated snapshot of a product and its available stock."""

    product_id: str
    name: str
    quantity: int
    unit_price: Decimal

    def __post_init__(self) -> None:
        if not isinstance(self.product_id, str) or not self.product_id.strip():
            raise ValueError("Product ID must be a non-empty string.")
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("Product name must be a non-empty string.")

        # An exact int check rejects True and False, which are also ints in Python.
        if type(self.quantity) is not int or self.quantity < 0:
            raise ValueError("Initial quantity must be a non-negative integer.")

        if not isinstance(self.unit_price, Decimal) or not self.unit_price.is_finite():
            raise ValueError("Unit price must be a finite Decimal in AUD.")
        if self.unit_price < 0:
            raise ValueError("Unit price must be non-negative.")
        # The Decimal exponent preserves the entered precision, including trailing zeros.
        if self.unit_price.as_tuple().exponent < -2:
            raise ValueError("Unit price must have at most two decimal places.")


class Inventory:
    """Store products by their exact IDs for the lifetime of this instance."""

    def __init__(self) -> None:
        self._products: dict[str, Product] = {}

    def add_product(self, product: Product) -> None:
        """Store a Product, raising TypeError for other objects or ValueError for duplicates."""
        if not isinstance(product, Product):
            raise TypeError("Inventory can only add Product objects.")
        if product.product_id in self._products:
            raise ValueError(f"Product ID {product.product_id!r} already exists.")
        self._products[product.product_id] = product

    def get_product(self, product_id: str) -> Product:
        """Return a product by exact ID or raise KeyError if it is missing."""
        if product_id not in self._products:
            raise KeyError(f"Product ID {product_id!r} does not exist.")
        return self._products[product_id]

    def list_products(self) -> list[Product]:
        """Return a list of products in insertion order."""
        return list(self._products.values())
