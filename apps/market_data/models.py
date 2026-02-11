from django.db import models
from django.utils.translation import gettext_lazy as _
import uuid

class Symbol(models.Model):
    class AssetClass(models.TextChoices):
        FOREX = 'FOREX', _('Forex')
        CRYPTO = 'CRYPTO', _('Crypto')
        STOCKS = 'STOCKS', _('Stocks')
        INDICES = 'INDICES', _('Indices')
        COMMODITIES = 'COMMODITIES', _('Commodities')
        FUTURES = 'FUTURES', _('Futures')

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    ticker = models.CharField(max_length=20, unique=True, help_text=_("e.g. EURUSD, BTCUSDT"))
    name = models.CharField(max_length=100)
    asset_class = models.CharField(
        max_length=20,
        choices=AssetClass.choices,
        default=AssetClass.FOREX
    )
    
    # Trading Specs
    tick_size = models.DecimalField(max_digits=12, decimal_places=8)
    lot_size = models.DecimalField(max_digits=12, decimal_places=2, default=1.0)
    min_trade_size = models.DecimalField(max_digits=12, decimal_places=4, default=0.01)
    max_leverage = models.IntegerField(default=100)
    
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'market_data_symbols'
        verbose_name = 'Symbol'
        verbose_name_plural = 'Symbols'
        ordering = ['asset_class', 'ticker']

    def __str__(self):
        return self.ticker

class Candlestick(models.Model):
    class Timeframe(models.TextChoices):
        M1 = 'M1', _('1 Minute')
        M5 = 'M5', _('5 Minutes')
        M15 = 'M15', _('15 Minutes')
        M30 = 'M30', _('30 Minutes')
        H1 = 'H1', _('1 Hour')
        H4 = 'H4', _('4 Hours')
        D1 = 'D1', _('1 Day')
        W1 = 'W1', _('1 Week')
        MN = 'MN', _('1 Month')

    symbol = models.ForeignKey(Symbol, on_delete=models.CASCADE, related_name='candles')
    timestamp = models.DateTimeField()
    timeframe = models.CharField(max_length=3, choices=Timeframe.choices)
    
    # OHLCV Data (18 digits, 8 decimals for extreme precision like small crypto)
    open = models.DecimalField(max_digits=18, decimal_places=8)
    high = models.DecimalField(max_digits=18, decimal_places=8)
    low = models.DecimalField(max_digits=18, decimal_places=8)
    close = models.DecimalField(max_digits=18, decimal_places=8)
    volume = models.DecimalField(max_digits=18, decimal_places=8)
    
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'market_data_candlestick'
        ordering = ['-timestamp']
        unique_together = ('symbol', 'timeframe', 'timestamp')
        indexes = [
            models.Index(fields=['symbol', 'timeframe', '-timestamp']),
        ]

    def __str__(self):
        return f"{self.symbol.ticker} {self.timeframe} {self.timestamp}"

class MarketDataFeed(models.Model):
    class ProviderType(models.TextChoices):
        OANDA = 'OANDA', _('Oanda')
        BINANCE = 'BINANCE', _('Binance')
        TWELVE_DATA = 'TWELVE_DATA', _('Twelve Data')

    name = models.CharField(max_length=50, unique=True)
    provider = models.CharField(max_length=20, choices=ProviderType.choices)
    api_key = models.CharField(max_length=255, help_text=_("Encrypted API Key or Env Var Name"))
    api_secret = models.CharField(max_length=255, blank=True, help_text=_("Encrypted API Secret"))
    is_active = models.BooleanField(default=True)
    priority = models.IntegerField(default=1, help_text=_("Higher number = Higher priority"))
    
    config = models.JSONField(default=dict, blank=True, help_text=_("Additional provider config"))

    class Meta:
        db_table = 'market_data_feeds'
        verbose_name = 'Market Data Feed'
        verbose_name_plural = 'Market Data Feeds'
        ordering = ['-priority', 'name']

    def __str__(self):
        return f"{self.name} ({self.provider})"
