import pytest
from unittest.mock import patch
from django.test import override_settings
from apps.market_data.tasks import fetch_market_data
from apps.market_data.models import MarketDataFeed, Symbol, Candlestick
from django.utils import timezone

@pytest.mark.django_db
class TestMarketDataTasks:
    def setup_method(self):
        self.symbol = Symbol.objects.create(ticker='EURUSD', name='Euro', tick_size=0.00001)
        self.feed = MarketDataFeed.objects.create(
            name='Test Oanda',
            provider=MarketDataFeed.ProviderType.OANDA,
            api_key='secret'
        )

    @override_settings(CELERY_TASK_ALWAYS_EAGER=True)
    @patch('apps.market_data.providers.oanda.OandaProvider.fetch_candles')
    def test_fetch_market_data_task(self, mock_fetch):
        # Mock API response
        mock_fetch.return_value = [{
            'timestamp': timezone.now(),
            'open': 1.10, 'high': 1.11, 'low': 1.09, 'close': 1.105, 'volume': 100
        }]

        # Run task synchronously
        fetch_market_data('EURUSD', 'Test Oanda')

        # Verify
        assert Candlestick.objects.count() == 1
        candle = Candlestick.objects.first()
        assert float(candle.close) == 1.105
        assert candle.symbol == self.symbol
