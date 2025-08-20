from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from catalog.models import Category, Product

class OrderFlowTest(TestCase):
    def setUp(self):
        self.u = User.objects.create_user(username="buyer", password="pass")
        self.cat = Category.objects.create(name="C")
        self.prod = Product.objects.create(category=self.cat, name="P", price=100, stock=5, created_by=self.u)
        self.c = APIClient()
        tok = self.c.post("/api/auth/token/", {"username":"buyer","password":"pass"}, format="json").data
        self.c.credentials(HTTP_AUTHORIZATION=f"Bearer {tok['access']}")

    def test_cart_to_order(self):
        r = self.c.post("/api/cart/", {"product_id": self.prod.id, "quantity": 2}, format="json")
        self.assertEqual(r.status_code, 201)
        r = self.c.post("/api/orders/")
        self.assertEqual(r.status_code, 201)
        self.assertEqual(r.data["status"], "PAID")
        self.assertEqual(float(r.data["total_amount"]), 200.0)
