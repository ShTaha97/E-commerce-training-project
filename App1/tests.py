from rest_framework.test import APITestCase
from django.urls import reverse

# Create your tests here.

class SignupTestCase(APITestCase):  

    def test_valid_signup(self):  
        response = self.client.post(reverse('signup'), {  
            'first_name': 'Test',  
            'last_name': 'User',  
            'username': 'testuser',  
            'email': 'test@example.com',  
            'phone_number': '1234567890',  
            'password': 'securepassword123'  
        })  
        print("Response Data:", response.data)  # For diagnostics  
        self.assertEqual(response.status_code, 201)  

    def test_missing_email(self):  
        response = self.client.post(reverse('signup'), {  
            'first_name': 'Test',  
            'last_name': 'User',  
            'username': 'testuser',  
            'phone_number': '1234567890',  
            'password': 'securepassword123'  
        })  
        self.assertEqual(response.status_code, 400)  
        self.assertIn('email', response.data)  