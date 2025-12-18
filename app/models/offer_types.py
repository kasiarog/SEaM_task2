import math
from enum import Enum

from app.models.discount import Discount
from app.models.offer import Offer


class SpecialOfferType(Enum):
    THREE_FOR_TWO = 1
    TEN_PERCENT_DISCOUNT = 2
    TWO_FOR_AMOUNT = 3
    FIVE_FOR_AMOUNT = 4


class ThreeForTwoOffer(Offer):
    def calculate_discount(self, quantity, unit_price):
        quantity_as_int = int(quantity)
        if quantity_as_int <= 2:
            return None

        group_size = 3
        groups_amount = math.floor(quantity_as_int / group_size)
        discount_amount = quantity * unit_price - (
            (groups_amount * 2 * unit_price) + quantity_as_int % group_size * unit_price
        )
        return Discount(self.product, "3 for 2", -discount_amount)


class TwoForAmountOffer(Offer):
    def __init__(self, product, amount):
        super().__init__(product)
        self.amount = amount

    def calculate_discount(self, quantity, unit_price):
        quantity_as_int = int(quantity)
        if quantity_as_int < 2:
            return None

        group_size = 2
        total = self.amount * (quantity_as_int / group_size) + quantity_as_int % 2 * unit_price
        discount_n = unit_price * quantity - total
        return Discount(self.product, "2 for " + str(self.amount), -discount_n)


class TenPercentDiscountOffer(Offer):
    def __init__(self, product, percent):
        super().__init__(product)
        self.percent = percent

    def calculate_discount(self, quantity, unit_price):
        return Discount(
            self.product,
            str(self.percent) + "% off",
            -quantity * unit_price * self.percent / 100.0,
        )


class FiveForAmountOffer(Offer):
    def __init__(self, product, amount):
        super().__init__(product)
        self.amount = amount

    def calculate_discount(self, quantity, unit_price):
        quantity_as_int = int(quantity)
        if quantity_as_int < 5:
            return None

        group_size = 5
        groups_amount = math.floor(quantity_as_int / group_size)
        discount_total = unit_price * quantity - (
            self.amount * groups_amount + quantity_as_int % group_size * unit_price
        )
        return Discount(
            self.product,
            str(group_size) + " for " + str(self.amount),
            -discount_total,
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
    return Offer(product)
