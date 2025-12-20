from app.models.product import ProductQuantity
from app.models.coupon import CouponManager


class ShoppingCart:
    def __init__(self):
        self._items = []
        self._product_quantities = {}

    @property
    def items(self):
        return self._items

    def add_item(self, product):
        self.add_item_quantity(product, 1.0)

    @property
    def product_quantities(self):
        return self._product_quantities

    def add_item_quantity(self, product, quantity):
        self._items.append(ProductQuantity(product, quantity))
        if product in self._product_quantities.keys():
            self._product_quantities[product] = (
                self._product_quantities[product] + quantity
            )
        else:
            self._product_quantities[product] = quantity

    def handle_offers(self, receipt, offers, catalog):
        all_items = list(offers.keys()) + [
            p for p in self._product_quantities.keys() if p not in offers
        ]
        for item in all_items:
            discount = None
            if item in offers:
                offer = offers[item]
                discount = offer.calculate_discount(self._product_quantities, catalog)
            if discount:
                receipt.add_discount(discount)

    def handle_coupons(self, receipt, catalog, coupons, current_date):
        for coupon in coupons:
            coupon_offer = CouponManager(coupon, current_date)
            discount = coupon_offer.calculate_discount(
                self._product_quantities, catalog
            )
            if discount:
                receipt.add_discount(discount)
