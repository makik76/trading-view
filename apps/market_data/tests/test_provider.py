import pytest
from apps.market_data.models import MarketDataFeed
from apps.market_data.providers.oanda import OandaProvider
from apps.market_data.providers.base import BaseProvider

@pytest.mark.django_db
class TestDataProvider:
    def test_create_feed_config(self):
        feed = MarketDataFeed.objects.create(
            name='Primary Oanda',
            provider=MarketDataFeed.ProviderType.OANDA,
            api_key='secret_key',
            priority=10
        )
        assert feed.provider == 'OANDA'
        assert str(feed) == 'Primary Oanda (OANDA)'

    def test_oanda_provider_interface(self):
        # Verify it adheres to BaseProvider
        provider = OandaProvider(api_key='test')
        assert isinstance(provider, BaseProvider)
        
        # Verify stub methods
        candles = provider.fetch_candles('EUR_USD', 'M1')
        assert candles == []
        
        price = provider.get_latest_price('EUR_USD')
        assert price == 0.0
        
        assert provider.validate_connection() is True
