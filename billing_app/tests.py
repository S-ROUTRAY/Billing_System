from django.test import TestCase

# Create your tests here.
from .models import Product
from .services.billing_service import calculate_bill


class BillingTestCase(TestCase):

    def setUp(self):
        self.product = Product.objects.create(
            name="Test Product",
            product_id="P100",
            stock=10,
            price=100,
            tax_percentage=10
        )

    def test_billing_calculation(self):
        items = [
            {"product_id": "P100", "quantity": 2}
        ]

        total, details = calculate_bill(items)

        # base = 200
        # tax = 20
        # total = 220

        self.assertEqual(int(total), 220)


    def test_invalid_product(self):
        items = [
            {"product_id": "INVALID", "quantity": 1}
        ]

        with self.assertRaises(Exception):
            calculate_bill(items)