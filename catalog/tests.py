from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from .models import Category, Product

class ProductAPITest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="u1", password="pass")
        self.user2 = User.objects.create_user(username="u2", password="pass")
        self.admin = User.objects.create_user(username="admin", password="pass", is_staff=True)
        self.cat = Category.objects.create(name="Test")
        self.client = APIClient()

    def auth(self, user):
        r = self.client.post("/api/auth/token/", {"username": user.username, "password":"pass"}, format="json")
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {r.data['access']}")

    def test_owner_can_edit(self):
        self.auth(self.user)
        r = self.client.post("/api/products/", {"name":"A","price":"10.00","stock":3,"category_id":self.cat.id}, format="json")
        self.assertEqual(r.status_code, 201)
        pid = r.data["id"]

        # other user cannot delete
        self.auth(self.user2)
        r = self.client.delete(f"/api/products/{pid}/")
        self.assertEqual(r.status_code, 403)

        # owner can delete
        self.auth(self.user)
        r = self.client.delete(f"/api/products/{pid}/")
        self.assertEqual(r.status_code, 204)

    def test_admin_can_manage(self):
        self.auth(self.admin)
        r = self.client.post("/api/categories/", {"name":"NewCat"}, format="json")
        self.assertEqual(r.status_code, 201)
