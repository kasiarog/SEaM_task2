import unittest

from approvaltests import verify
from app.models.product import Product, ProductUnit
from app.models.offer_types import SpecialOfferType
from app.utils.receipt_printer import ReceiptPrinter
from app.shopping_cart import ShoppingCart
from app.teller import Teller
from tests.fake_catalog import FakeCatalog


class SupermarketTest(unittest.TestCase):
    def setUp(self):
        self.catalog = FakeCatalog()
        self.cart = ShoppingCart()
        self.teller = Teller(self.catalog)

        self.toothbrush = Product("toothbrush", ProductUnit.EACH)
        self.apples = Product("apples", ProductUnit.KILO)
        self.flour = Product("flour", ProductUnit.EACH)
        self.toothpaste = Product("toothpaste", ProductUnit.EACH)
        self.chocolate = Product("chocolate", ProductUnit.EACH)
        self.oranges = Product("oranges", ProductUnit.KILO)

        self.catalog.add_product(self.toothbrush, 0.99)
        self.catalog.add_product(self.apples, 1.99)
        self.catalog.add_product(self.flour, 2.49)
        self.catalog.add_product(self.toothpaste, 1.79)
        self.catalog.add_product(self.chocolate, 4.69)
        self.catalog.add_product(self.oranges, 1.50)

    def test_twenty_percent_discount(self):
        self.teller.add_special_offer(
            SpecialOfferType.TEN_PERCENT_DISCOUNT, (self.apples,), percent=20.0
        )
        self.cart.add_item_quantity((self.apples,), 2.5)
        receipt = self.teller.checks_out_articles_from(self.cart)

        verify(ReceiptPrinter(40).print_receipt(receipt))

    def test_basic_shopping_no_offers(self):
        self.cart.add_item_quantity((self.flour,), 2)
        self.cart.add_item_quantity((self.oranges,), 1)
        receipt = self.teller.checks_out_articles_from(self.cart)

        verify(ReceiptPrinter(40).print_receipt(receipt))

    def test_three_for_two(self):
        self.teller.add_special_offer(
            SpecialOfferType.THREE_FOR_TWO, (self.toothbrush,), amount=0
        )
        self.cart.add_item_quantity((self.toothbrush,), 3)
        receipt = self.teller.checks_out_articles_from(self.cart)

        verify(ReceiptPrinter(40).print_receipt(receipt))

    def test_three_for_two_multiple_groups(self):
        self.teller.add_special_offer(
            SpecialOfferType.THREE_FOR_TWO, (self.toothbrush,), amount=0
        )
        self.cart.add_item_quantity((self.toothbrush,), 6)
        receipt = self.teller.checks_out_articles_from(self.cart)

        verify(ReceiptPrinter(40).print_receipt(receipt))

    def test_three_for_two_not_enough_items(self):
        self.teller.add_special_offer(
            SpecialOfferType.THREE_FOR_TWO, (self.toothbrush,), amount=0
        )
        self.cart.add_item_quantity((self.toothbrush,), 2)
        receipt = self.teller.checks_out_articles_from(self.cart)

        verify(ReceiptPrinter(40).print_receipt(receipt))

    def test_five_for_amount(self):
        self.teller.add_special_offer(
            SpecialOfferType.FIVE_FOR_AMOUNT, (self.toothpaste,), amount=7.49
        )
        self.cart.add_item_quantity((self.toothpaste,), 5)
        receipt = self.teller.checks_out_articles_from(self.cart)

        verify(ReceiptPrinter(40).print_receipt(receipt))

    def test_five_for_amount_multiple_groups(self):
        self.teller.add_special_offer(
            SpecialOfferType.FIVE_FOR_AMOUNT, (self.toothpaste,), amount=7.49
        )
        self.cart.add_item_quantity((self.toothpaste,), 10)
        receipt = self.teller.checks_out_articles_from(self.cart)

        verify(ReceiptPrinter(40).print_receipt(receipt))

    def test_five_for_amount_with_remainder(self):
        self.teller.add_special_offer(
            SpecialOfferType.FIVE_FOR_AMOUNT, (self.toothpaste,), amount=7.49
        )
        self.cart.add_item_quantity((self.toothpaste,), 7)
        receipt = self.teller.checks_out_articles_from(self.cart)

        verify(ReceiptPrinter(40).print_receipt(receipt))

    def test_five_for_amount_not_enough_items(self):
        self.teller.add_special_offer(
            SpecialOfferType.FIVE_FOR_AMOUNT, (self.toothpaste,), amount=7.49
        )
        self.cart.add_item_quantity((self.toothpaste,), 3)
        receipt = self.teller.checks_out_articles_from(self.cart)

        verify(ReceiptPrinter(40).print_receipt(receipt))

    def test_two_for_amount(self):
        self.teller.add_special_offer(
            SpecialOfferType.TWO_FOR_AMOUNT, (self.chocolate,), amount=0.99
        )
        self.cart.add_item_quantity((self.chocolate,), 2)
        receipt = self.teller.checks_out_articles_from(self.cart)

        verify(ReceiptPrinter(40).print_receipt(receipt))

    def test_two_for_amount_multiple_groups(self):
        self.teller.add_special_offer(
            SpecialOfferType.TWO_FOR_AMOUNT, (self.chocolate,), amount=0.99
        )
        self.cart.add_item_quantity((self.chocolate,), 6)
        receipt = self.teller.checks_out_articles_from(self.cart)

        verify(ReceiptPrinter(40).print_receipt(receipt))

    def test_two_for_amount_with_remainder(self):
        self.teller.add_special_offer(
            SpecialOfferType.TWO_FOR_AMOUNT, (self.chocolate,), amount=0.99
        )
        self.cart.add_item_quantity((self.chocolate,), 3)
        receipt = self.teller.checks_out_articles_from(self.cart)

        verify(ReceiptPrinter(40).print_receipt(receipt))

    def test_two_for_amount_not_enough_items(self):
        self.teller.add_special_offer(
            SpecialOfferType.TWO_FOR_AMOUNT, (self.chocolate,), amount=0.99
        )
        self.cart.add_item_quantity((self.chocolate,), 1)
        receipt = self.teller.checks_out_articles_from(self.cart)

        verify(ReceiptPrinter(40).print_receipt(receipt))

    def test_mixed_cart_multiple_offers(self):
        self.teller.add_special_offer(
            SpecialOfferType.THREE_FOR_TWO, (self.toothbrush,), amount=0
        )
        self.teller.add_special_offer(
            SpecialOfferType.TEN_PERCENT_DISCOUNT, (self.apples,), percent=20.0
        )
        self.teller.add_special_offer(
            SpecialOfferType.TEN_PERCENT_DISCOUNT, (self.flour,), percent=10.0
        )
        self.teller.add_special_offer(
            SpecialOfferType.FIVE_FOR_AMOUNT, (self.toothpaste,), amount=7.49
        )
        self.teller.add_special_offer(
            SpecialOfferType.TWO_FOR_AMOUNT, (self.chocolate,), amount=0.99
        )

        self.cart.add_item_quantity((self.toothbrush,), 3)
        self.cart.add_item_quantity((self.apples,), 2.0)
        self.cart.add_item_quantity((self.flour,), 2)
        self.cart.add_item_quantity((self.toothpaste,), 5)
        self.cart.add_item_quantity((self.chocolate,), 4)
        self.cart.add_item_quantity((self.oranges,), 1)

        receipt = self.teller.checks_out_articles_from(self.cart)

        verify(ReceiptPrinter(40).print_receipt(receipt))

    def test_add_item_single_quantity(self):
        self.cart.add_item((self.flour,))
        self.cart.add_item((self.flour,))
        receipt = self.teller.checks_out_articles_from(self.cart)

        verify(ReceiptPrinter(40).print_receipt(receipt))

    def test_bundle_discount_incomplete_bundles(self):
        self.teller.add_special_offer(
            SpecialOfferType.BUNDLE, (self.toothbrush, self.toothpaste)
        )
        self.cart.add_item_quantity((self.toothbrush,), 2)
        self.cart.add_item_quantity((self.toothpaste,), 1)

        receipt = self.teller.checks_out_articles_from(self.cart)

        verify(ReceiptPrinter(40).print_receipt(receipt))

    def test_bundle_discount_complete_bundles_only(self):
        self.teller.add_special_offer(
            SpecialOfferType.BUNDLE, (self.toothbrush, self.toothpaste)
        )
        self.cart.add_item_quantity((self.toothbrush,), 2)
        self.cart.add_item_quantity((self.toothpaste,), 2)

        receipt = self.teller.checks_out_articles_from(self.cart)

        verify(ReceiptPrinter(40).print_receipt(receipt))

    def test_bundle_discount_not_included(self):
        self.teller.add_special_offer(
            SpecialOfferType.BUNDLE, (self.apples, self.oranges)
        )
        self.cart.add_item_quantity((self.flour,), 3)

        receipt = self.teller.checks_out_articles_from(self.cart)

        verify(ReceiptPrinter(40).print_receipt(receipt))
