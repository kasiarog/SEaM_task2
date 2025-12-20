import unittest
from dateutil.parser import parse as parse_date

from approvaltests import verify
from app.models.product import Product, ProductUnit
from app.models.coupon import Coupon
from app.utils.receipt_printer import ReceiptPrinter
from app.shopping_cart import ShoppingCart
from app.teller import Teller
from tests.fake_catalog import FakeCatalog


class SupermarketCouponsTest(unittest.TestCase):
    def setUp(self):
        self.catalog = FakeCatalog()
        self.cart = ShoppingCart()
        self.teller = Teller(self.catalog)

        self.orange_juice = Product("orange juice", ProductUnit.EACH)
        self.catalog.add_product(self.orange_juice, 2.50)

        self.coupon = Coupon(
            product=(self.orange_juice,),
            required_quantity=6,
            discount_quantity=6,
            discount_percent=50.0,
            valid_from=parse_date("2025-11-13").date(),
            valid_to=parse_date("2025-11-15").date(),
        )

    def test_coupon_discount_valid(self):
        self.teller.add_coupon(self.coupon)
        self.cart.add_item_quantity((self.orange_juice,), 12)

        receipt = self.teller.checks_out_articles_from(
            self.cart, current_date=parse_date("2025-11-14").date()
        )

        verify(ReceiptPrinter(40).print_receipt(receipt))

    def test_coupon_discount_not_enough_items(self):
        self.teller.add_coupon(self.coupon)
        self.cart.add_item_quantity((self.orange_juice,), 8)

        receipt = self.teller.checks_out_articles_from(
            self.cart, current_date=parse_date("2025-11-14").date()
        )

        verify(ReceiptPrinter(40).print_receipt(receipt))

    def test_coupon_discount_expired(self):
        self.teller.add_coupon(self.coupon)
        self.cart.add_item_quantity((self.orange_juice,), 12)

        receipt = self.teller.checks_out_articles_from(
            self.cart, current_date=parse_date("2025-11-16").date()
        )

        verify(ReceiptPrinter(40).print_receipt(receipt))

    def test_coupon_single_use(self):
        self.teller.add_coupon(self.coupon)
        self.cart.add_item_quantity((self.orange_juice,), 12)
        self.teller.checks_out_articles_from(
            self.cart, current_date=parse_date("2025-11-14").date()
        )

        cart2 = ShoppingCart()
        cart2.add_item_quantity((self.orange_juice,), 12)
        receipt2 = self.teller.checks_out_articles_from(
            cart2, current_date=parse_date("2025-11-14").date()
        )

        verify(ReceiptPrinter(40).print_receipt(receipt2))
