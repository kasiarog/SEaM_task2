from app.models.offer_types import choose_offer_type
from app.receipt import Receipt


class Teller:

    def __init__(self, catalog):
        self.catalog = catalog
        self.offers = {}

    def add_special_offer(self, offer_type, product,  amount=None, percent=None):
        if amount:
            self.offers[product] = choose_offer_type(offer_type, product, amount=amount)
        else:
            self.offers[product] = choose_offer_type(offer_type, product, percent=percent)

    def checks_out_articles_from(self, the_cart):
        receipt = Receipt()
        product_quantities = the_cart.items
        for pq in product_quantities:
            p = pq.product
            quantity = pq.quantity
            unit_price = self.catalog.unit_price(p)
            price = quantity * unit_price
            receipt.add_product(p, quantity, unit_price, price)

        the_cart.handle_offers(receipt, self.offers, self.catalog)

        return receipt
