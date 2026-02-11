import pytest
from django.utils import timezone
from apps.market_data.models import Symbol, Candlestick
from django.db.utils import IntegrityError

@pytest.mark.django_db
class TestCandlestickStorage:
    def setup_method(self):
        self.symbol = Symbol.objects.create(
            ticker='BTCUSDT', 
            name='Bitcoin', 
            asset_class=Symbol.AssetClass.CRYPTO,
            tick_size=0.01
        )
        self.timestamp = timezone.now()

    def test_create_candlestick(self):
        candle = Candlestick.objects.create(
            symbol=self.symbol,
            timeframe=Candlestick.Timeframe.M1,
            timestamp=self.timestamp,
            open=50000.00,
            high=51000.00,
            low=49000.00,
            close=50500.00,
            volume=100.5
        )
        assert candle.symbol.ticker == 'BTCUSDT'
        assert candle.close == 50500.00

    def test_duplicate_candlestick_constraint(self):
        Candlestick.objects.create(
            symbol=self.symbol,
            timeframe=Candlestick.Timeframe.M1,
            timestamp=self.timestamp,
            open=50000, high=51000, low=49000, close=50500, volume=100
        )
        
        # Try to insert identical point
        with pytest.raises(IntegrityError):
            Candlestick.objects.create(
                symbol=self.symbol,
                timeframe=Candlestick.Timeframe.M1,
                timestamp=self.timestamp,
                open=50000, high=51000, low=49000, close=50500, volume=100
            )

    def test_query_performance_index(self):
        # This just verifies we can query by the indexed fields without error
        # Actual perf testing requires large dataset
        Candlestick.objects.filter(symbol=self.symbol, timeframe=Candlestick.Timeframe.H1).exists()
