import pytest
from rest_framework.test import APIClient
from django.urls import reverse
from apps.users.models import User
from apps.market_data.models import Symbol

@pytest.mark.django_db
class TestSymbolManagement:
    def setup_method(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='trader', password='password')
        self.client.force_authenticate(user=self.user)
        self.url = reverse('symbol-list')

    def test_create_symbol_admin(self):
        # Admin creation via Model
        symbol = Symbol.objects.create(
            ticker='EURUSD',
            name='Euro vs US Dollar',
            asset_class=Symbol.AssetClass.FOREX,
            tick_size=0.00001,
            lot_size=100000.0
        )
        assert symbol.ticker == 'EURUSD'

    def test_list_symbols_api(self):
        Symbol.objects.create(
            ticker='BTCUSDT', 
            name='Bitcoin', 
            asset_class=Symbol.AssetClass.CRYPTO,
            tick_size=0.01
        )
        response = self.client.get(self.url)
        assert response.status_code == 200
        assert len(response.data) == 1
        assert response.data[0]['ticker'] == 'BTCUSDT'

    def test_search_symbol(self):
        Symbol.objects.create(ticker='AAPL', name='Apple Inc', asset_class=Symbol.AssetClass.STOCKS, tick_size=0.01)
        Symbol.objects.create(ticker='TSLA', name='Tesla', asset_class=Symbol.AssetClass.STOCKS, tick_size=0.01)
        
        response = self.client.get(self.url + '?search=Apple')
        assert len(response.data) == 1
        assert response.data[0]['ticker'] == 'AAPL'
