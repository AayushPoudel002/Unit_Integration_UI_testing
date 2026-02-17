from django.test import TestCase
from django.urls import reverse
from product_app.models import Products

#python manage.py test products_app.test_integration --->to test
#integration testing of views and models
class ProductIntergrationTestCase(TestCase):
    def test_create_cheap_product(self):
        #test that a cheap product (price < 100) is not saved via the HTTP POST request

        response = self.client.post(
            reverse("home"),
            {"name": "Cheap Product", "price": 50} #price as string to test validation in the view
        ) 
        self.assertEqual(response.status_code, 302) #302 not found because the view should redirect to home page after processing the form

        #cheap product should not exist due to save() logic
        with self.assertRaises(Products.DoesNotExist):
            Products.objects.get(name = "Cheap Product")