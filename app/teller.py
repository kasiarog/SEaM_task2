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

    def checks_out_articles_from(self, cart, current_date=date.today()):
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

        return receipt
