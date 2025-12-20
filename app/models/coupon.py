from datetime import date

from app.models.discount import Discount


class Coupon:
    def __init__(
        self,
        product,
        required_quantity,
        discount_quantity,
        discount_percent,
        valid_from,
        valid_to,
    ):
        self.product = product
        self.required_quantity = required_quantity
        self.discount_quantity = discount_quantity
        self.discount_percent = discount_percent
        self.valid_from = valid_from
        self.valid_to = valid_to
        self.used = False

    def is_valid(self, current_date=None):
        return not self.used and self.valid_from <= current_date <= self.valid_to

    def mark_as_used(self):
        self.used = True


class CouponManager:
    def __init__(self, coupon, current_date=date.today()):
        self.coupon = coupon
        self.current_date = current_date

    def calculate_discount(self, product_quantities, catalog):
        if not self.coupon.is_valid(self.current_date):
            return None

        quantity = int(product_quantities.get(self.coupon.product, 0))
        if quantity < self.coupon.required_quantity:
            return None

        product = self.coupon.product[0]
        unit_price = catalog.unit_price(product)
        discountable_quantity = min(
            self.coupon.discount_quantity, quantity - self.coupon.required_quantity
        )
        if discountable_quantity <= 0:
            return None

        discount_amount = (
            discountable_quantity * unit_price * (self.coupon.discount_percent / 100.0)
        )
        self.coupon.mark_as_used()

        return Discount(
            product,
            f"Coupon: {self.coupon.discount_percent}% off {discountable_quantity}",
            -discount_amount,
        )
