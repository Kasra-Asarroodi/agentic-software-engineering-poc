"""In-memory inventory for products priced in AUD."""

from dataclasses import dataclass, replace
from decimal import MAX_EMAX, MIN_EMIN, Context, Decimal, localcontext


@dataclass(frozen=True, slots=True)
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
        if type(self.quantity) is not int or self.quantity < 0:
            raise ValueError("Initial quantity must be a non-negative integer.")
        if not isinstance(self.unit_price, Decimal) or not self.unit_price.is_finite():
            raise ValueError("Unit price must be a finite Decimal in AUD.")
        if self.unit_price < 0:
            raise ValueError("Unit price must be non-negative.")
        if self.unit_price.as_tuple().exponent < -2:
            raise ValueError("Unit price must have at most two decimal places.")


class ConfirmationRequiredError(ValueError):
    """Removing a product with remaining stock requires confirmation."""


class Inventory:
    """Store products by their exact IDs for the lifetime of this instance."""

    def __init__(self) -> None:
        self._products: dict[str, Product] = {}

    def add_product(self, product: Product) -> None:
        """Store a product, raising ValueError if its ID is already present."""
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

    def increase_stock(self, product_id: str, amount: int) -> None:
        """Add a positive integer amount to an existing product's stock."""
        product = self.get_product(product_id)
        self._validate_stock_amount(amount)
        self._products[product_id] = replace(product, quantity=product.quantity + amount)

    def decrease_stock(self, product_id: str, amount: int) -> None:
        """Subtract a positive integer amount up to the available stock."""
        product = self.get_product(product_id)
        self._validate_stock_amount(amount)
        if amount > product.quantity:
            raise ValueError(
                f"Cannot decrease stock for {product_id!r}: "
                f"requested {amount}, available {product.quantity}."
            )
        self._products[product_id] = replace(product, quantity=product.quantity - amount)

    def remove_product(self, product_id: str, *, confirm: bool = False) -> None:
        """Remove a product, requiring confirm=True when stock remains."""
        product = self.get_product(product_id)
        if product.quantity > 0 and confirm is not True:
            raise ConfirmationRequiredError(
                f"Product {product_id!r} has {product.quantity} units in stock. "
                "Confirm removal to proceed."
            )
        del self._products[product_id]

    def total_value(self) -> Decimal:
        """Return the exact stock value in AUD, expressed to two decimal places."""
        zero = Decimal("0.00")
        valued_products = [
            product
            for product in self._products.values()
            if product.quantity and product.unit_price
        ]
        if not valued_products:
            return zero

        # Allow for a carry in each multiplication, two cents digits, and
        # extra digits when summing the line totals.
        line_digits = max(
            Decimal(product.quantity).adjusted() + product.unit_price.adjusted() + 4
            for product in valued_products
        )
        precision = line_digits + len(str(len(valued_products)))
        with localcontext(Context(prec=precision, Emax=MAX_EMAX, Emin=MIN_EMIN)):
            total = sum(
                (product.quantity * product.unit_price for product in valued_products),
                start=zero,
            )
            return total.quantize(zero)

    @staticmethod
    def _validate_stock_amount(amount: int) -> None:
        if type(amount) is not int or amount <= 0:
            raise ValueError("Stock adjustment must be a positive integer.")
