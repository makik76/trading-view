import pytest
from rest_framework.test import APIClient
from django.urls import reverse
from django.utils import timezone
from apps.users.models import User
from apps.market_data.models import Symbol, Candlestick
from datetime import timedelta

@pytest.mark.django_db
class TestMarketDataAPI:
    def setup_method(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='trader', password='password')
        self.client.force_authenticate(user=self.user)
        
        self.symbol = Symbol.objects.create(ticker='BTCUSDT', name='Bitcoin', tick_size=0.01)
        self.now = timezone.now()
        
        # Create 2 candles
        Candlestick.objects.create(
            symbol=self.symbol, timeframe='M1', timestamp=self.now - timedelta(minutes=1),
            open=100, high=101, low=99, close=100, volume=10
        )
        Candlestick.objects.create(
            symbol=self.symbol, timeframe='M1', timestamp=self.now - timedelta(minutes=2),
            open=100, high=101, low=99, close=100, volume=10
        )
        
        self.url = reverse('candlestick-list')

    def test_list_candles(self):
        response = self.client.get(self.url)
        assert response.status_code == 200
        assert len(response.data) == 2

    def test_filter_candles(self):
        # Filter by symbol
        response = self.client.get(self.url + f'?symbol=BTCUSDT')
        assert response.status_code == 200
        assert len(response.data) == 2
        
        # Filter by wrong symbol
        response = self.client.get(self.url + f'?symbol=ETHUSDT')
        assert len(response.data) == 0

    def test_filter_timeframe_date(self):
        # Filter by date range (only latest candle)
        # Note: timestamps are strictly checked.
        # Latest candle is T-1m. Previous is T-2m.
        # Query from T-1.5m
        start_time = (self.now - timedelta(minutes=1, seconds=30)).isoformat()
        response = self.client.get(self.url + f'?from_date={start_time}')
        assert len(response.data) == 1
