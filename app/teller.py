from app.models.offer_types import choose_offer_type
from app.receipt import Receipt
from datetime import date


class Teller:
    def __init__(self, catalog):
        self.catalog = catalog
        self.offers = {}
        self.coupons = []

    def add_special_offer(self, offer_type, product, amount=None, percent=None):
        if amount:
            self.offers[product] = choose_offer_type(offer_type, product, amount=amount)
        elif percent:
            self.offers[product] = choose_offer_type(
                offer_type, product, percent=percent
            )
        else:
            self.offers[product] = choose_offer_type(offer_type, product)

    def add_coupon(self, coupon):
        self.coupons.append(coupon)

    def checks_out_articles_from(
        self, cart, current_date=date.today(), loyalty_account=None, points_to_use=0
    ):
        receipt = Receipt()
        product_quantities = cart.items
        for pq in product_quantities:
            p = pq.product
            if len(p) == 1:
                p = p[0]
            quantity = pq.quantity
            unit_price = self.catalog.unit_price(p)
            price = quantity * unit_price
            receipt.add_product(p, quantity, unit_price, price)

        cart.handle_offers(receipt, self.offers, self.catalog)
        if self.coupons:
            cart.handle_coupons(receipt, self.catalog, self.coupons, current_date)

        if loyalty_account:
            total_before_points = receipt.total_price()

            if points_to_use > 0:
                actual_points_used, points_discount = loyalty_account.use_points(
                    points_to_use
                )
                receipt.points_used = actual_points_used
                receipt.points_discount = points_discount
                receipt.points_earned = 0
            else:
                points_earned = loyalty_account.calculate_points_earned(
                    total_before_points
                )
                receipt.points_earned = points_earned
                loyalty_account.add_points(points_earned)

        return receipt
