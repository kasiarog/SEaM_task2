import unittest

from approvaltests import verify
from app.models.discount import Discount
from app.models.product import Product, ProductUnit
from app.receipt import Receipt
from app.utils.receipt_printer import ReceiptPrinter


class ReceiptPrinterTest(unittest.TestCase):
    def setUp(self):
        self.receipt = Receipt()

        self.toothbrush = Product("toothbrush", ProductUnit.EACH)
        self.apples = Product("apples", ProductUnit.KILO)
        self.flour = Product("flour", ProductUnit.EACH)
        self.milk = Product("milk", ProductUnit.EACH)

    def test_print_single_item_receipt(self):
        self.receipt.add_product(self.toothbrush, 1, 0.99, 0.99)
        
        verify(ReceiptPrinter(40).print_receipt(self.receipt))

    def test_print_multiple_items_receipt(self):
        self.receipt.add_product(self.toothbrush, 1, 0.99, 0.99)
        self.receipt.add_product(self.flour, 2, 2.49, 4.98)
        self.receipt.add_product(self.milk, 1, 1.50, 1.50)
        
        verify(ReceiptPrinter(40).print_receipt(self.receipt))

    def test_print_receipt_quantity_three(self):
        self.receipt.add_product(self.flour, 3, 2.49, 7.47)
        
        verify(ReceiptPrinter(40).print_receipt(self.receipt))

    def test_print_receipt_with_kilo_quantity(self):
        self.receipt.add_product(self.apples, 2.5, 1.99, 4.975)
        
        verify(ReceiptPrinter(40).print_receipt(self.receipt))

    def test_print_receipt_with_discount(self):
        self.receipt.add_product(self.toothbrush, 3, 0.99, 2.97)
        discount = Discount(self.toothbrush, "3 for 2", -0.99)
        self.receipt.add_discount(discount)

        verify(ReceiptPrinter(40).print_receipt(self.receipt))

    def test_print_empty_receipt(self):
        verify(ReceiptPrinter(40).print_receipt(self.receipt))
