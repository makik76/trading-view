import pytest
from django.urls import reverse
from rest_framework.test import APIClient
from apps.users.models import User

@pytest.mark.django_db
class TestAuthentication:
    def setup_method(self):
        self.client = APIClient()
        self.register_url = reverse('auth_register')
        self.login_url = reverse('token_obtain_pair')
        self.refresh_url = reverse('token_refresh')
        self.user_data = {
            'username': 'newtrader',
            'email': 'new@konduit.pro',
            'password': 'StrongPassword123!'
        }

    def test_registration_success(self):
        response = self.client.post(self.register_url, self.user_data)
        assert response.status_code == 201
        assert User.objects.count() == 1
        assert User.objects.get().username == 'newtrader'

    def test_registration_duplicate_email(self):
        # Create first
        self.client.post(self.register_url, self.user_data)
        # Try again
        response = self.client.post(self.register_url, self.user_data)
        assert response.status_code == 400
        assert 'email' in response.data

    def test_login_success(self):
        # Create user via model manager to ensure hashing
        User.objects.create_user(**self.user_data)
        
        response = self.client.post(self.login_url, {
            'username': self.user_data['username'],
            'password': self.user_data['password']
        })
        assert response.status_code == 200
        assert 'access' in response.data
        assert 'refresh' in response.data

    def test_token_refresh(self):
        # Create and login
        User.objects.create_user(**self.user_data)
        login_res = self.client.post(self.login_url, {
            'username': self.user_data['username'],
            'password': self.user_data['password']
        })
        refresh_token = login_res.data['refresh']
        
        # Refresh
        refresh_res = self.client.post(self.refresh_url, {'refresh': refresh_token})
        assert refresh_res.status_code == 200
        assert 'access' in refresh_res.data
