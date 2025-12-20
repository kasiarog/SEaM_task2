import math
from enum import Enum

from app.models.discount import Discount
from app.models.offer import Offer
from app.models.product import Product, ProductUnit

from dotenv import load_dotenv
import os

load_dotenv()


class SpecialOfferType(Enum):
    THREE_FOR_TWO = 1
    TEN_PERCENT_DISCOUNT = 2
    TWO_FOR_AMOUNT = 3
    FIVE_FOR_AMOUNT = 4
    BUNDLE = 5


class ThreeForTwoOffer(Offer):
    def calculate_discount(self, product_quantities, catalog):
        quantity = product_quantities.get(self.product, 0)
        quantity_as_int = int(quantity)
        if quantity_as_int <= 2:
            return None

        group_size = 3
        product = self.product[0]
        unit_price = catalog.unit_price(product)
        groups_amount = math.floor(quantity_as_int / group_size)
        discount_amount = quantity * unit_price - (
            (groups_amount * 2 * unit_price) + quantity_as_int % group_size * unit_price
        )
        return Discount(product, "3 for 2", -discount_amount)


class TwoForAmountOffer(Offer):
    def __init__(self, product, amount):
        super().__init__(product)
        self.amount = amount

    def calculate_discount(self, product_quantities, catalog):
        quantity = product_quantities.get(self.product, 0)
        quantity_as_int = int(quantity)
        if quantity_as_int < 2:
            return None

        group_size = 2
        product = self.product[0]
        unit_price = catalog.unit_price(product)
        total = (
            self.amount * (quantity_as_int / group_size)
            + quantity_as_int % 2 * unit_price
        )
        discount_n = unit_price * quantity - total
        return Discount(product, "2 for " + str(self.amount), -discount_n)


class TenPercentDiscountOffer(Offer):
    def __init__(self, product, percent):
        super().__init__(product)
        self.percent = percent

    def calculate_discount(self, product_quantities, catalog):
        quantity = product_quantities.get(self.product, 0)
        product = self.product[0]
        return Discount(
            product,
            str(self.percent) + "% off",
            -quantity * catalog.unit_price(product) * self.percent / 100.0,
        )


class FiveForAmountOffer(Offer):
    def __init__(self, product, amount):
        super().__init__(product)
        self.amount = amount

    def calculate_discount(self, product_quantities, catalog):
        quantity = product_quantities.get(self.product, 0)
        quantity_as_int = int(quantity)
        if quantity_as_int < 5:
            return None

        group_size = 5
        product = self.product[0]
        unit_price = catalog.unit_price(product)
        groups_amount = math.floor(quantity_as_int / group_size)
        discount_total = unit_price * quantity - (
            self.amount * groups_amount + quantity_as_int % group_size * unit_price
        )
        return Discount(
            product,
            str(group_size) + " for " + str(self.amount),
            -discount_total,
        )


class BundleOffer(Offer):
    def __init__(self, product, percent=None):
        super().__init__(product)
        if percent is None:
            percent = os.getenv("DEFAULT_BUNDLE_OFFER_DISCOUNT_PERCENT", "10.0")
        self.percent = float(percent)
        bundle_name = "+".join([p.name for p in self.product])
        self.display_product = Product(bundle_name, ProductUnit.EACH)

    def calculate_discount(self, product_quantities, catalog):
        if not self.product:
            return None

        bundle_count = None
        for product in self.product:
            product_key = (product,)
            quantity = math.floor(product_quantities.get(product_key, 0))
            bundle_count = (
                quantity if bundle_count is None else min(bundle_count, quantity)
            )

        if not bundle_count or bundle_count <= 0:
            return None

        bundle_total = 0.0
        for product in self.product:
            bundle_total += catalog.unit_price(product)

        discount_amount = bundle_total * bundle_count * (self.percent / 100.0)
        return Discount(
            self.display_product, f"{self.percent}% bundle", -discount_amount
        )


def choose_offer_type(offer_type: SpecialOfferType, product, amount=None, percent=None):
    if offer_type == SpecialOfferType.THREE_FOR_TWO:
        return ThreeForTwoOffer(product)
    if offer_type == SpecialOfferType.TWO_FOR_AMOUNT:
        return TwoForAmountOffer(product, amount)
    if offer_type == SpecialOfferType.FIVE_FOR_AMOUNT:
        return FiveForAmountOffer(product, amount)
    if offer_type == SpecialOfferType.TEN_PERCENT_DISCOUNT:
        return TenPercentDiscountOffer(product, percent)
    if offer_type == SpecialOfferType.BUNDLE:
        return BundleOffer(product, percent)
    return Offer(product)
