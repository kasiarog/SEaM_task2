import unittest

from approvaltests import verify
from app.models.product import Product, ProductUnit
from app.models.loyalty_account import LoyaltyAccount
from app.models.offer_types import SpecialOfferType
from app.utils.receipt_printer import ReceiptPrinter
from app.shopping_cart import ShoppingCart
from app.teller import Teller
from tests.fake_catalog import FakeCatalog


class LoyaltyProgramTest(unittest.TestCase):
    def setUp(self):
        self.catalog = FakeCatalog()
        self.cart = ShoppingCart()
        self.teller = Teller(self.catalog)
        self.loyalty_account = LoyaltyAccount()

        self.apples = Product("apples", ProductUnit.KILO)
        self.flour = Product("flour", ProductUnit.EACH)
        self.chocolate = Product("chocolate", ProductUnit.EACH)

        self.catalog.add_product(self.apples, 1.99)
        self.catalog.add_product(self.flour, 2.49)
        self.catalog.add_product(self.chocolate, 4.69)

    def test_points_earned_from_purchase(self):
        self.cart.add_item_quantity((self.apples,), 2)
        self.cart.add_item_quantity((self.flour,), 1)

        receipt = self.teller.checks_out_articles_from(
            self.cart, loyalty_account=self.loyalty_account
        )

        verify(ReceiptPrinter(40).print_receipt(receipt))

    def test_points_used_for_payment(self):
        self.loyalty_account.points_balance = 500
        self.cart.add_item_quantity((self.chocolate,), 1)

        receipt = self.teller.checks_out_articles_from(
            self.cart, loyalty_account=self.loyalty_account, points_to_use=500
        )

        verify(ReceiptPrinter(40).print_receipt(receipt))

    def test_points_partial_payment(self):
        self.loyalty_account.points_balance = 200
        self.cart.add_item_quantity((self.chocolate,), 1)
        self.cart.add_item_quantity((self.flour,), 1)

        receipt = self.teller.checks_out_articles_from(
            self.cart, loyalty_account=self.loyalty_account, points_to_use=200
        )

        verify(ReceiptPrinter(40).print_receipt(receipt))

    def test_points_insufficient_balance(self):
        self.loyalty_account.points_balance = 100
        self.cart.add_item_quantity((self.chocolate,), 1)

        receipt = self.teller.checks_out_articles_from(
            self.cart, loyalty_account=self.loyalty_account, points_to_use=500
        )

        verify(ReceiptPrinter(40).print_receipt(receipt))

    def test_loyalty_with_discounts(self):
        self.teller.add_special_offer(
            SpecialOfferType.PERCENT_DISCOUNT, (self.apples,), percent=10.0
        )
        self.cart.add_item_quantity((self.apples,), 20.0)

        receipt = self.teller.checks_out_articles_from(
            self.cart, loyalty_account=self.loyalty_account
        )

        verify(ReceiptPrinter(40).print_receipt(receipt))
