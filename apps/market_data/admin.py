from django.contrib import admin
from .models import Symbol, Candlestick

@admin.register(Symbol)
class SymbolAdmin(admin.ModelAdmin):
    list_display = ('ticker', 'name', 'asset_class', 'is_active', 'updated_at')
    list_filter = ('asset_class', 'is_active')
    search_fields = ('ticker', 'name')
    ordering = ('ticker',)

@admin.register(Candlestick)
class CandlestickAdmin(admin.ModelAdmin):
    list_display = ('symbol', 'timeframe', 'timestamp', 'close', 'volume')
    list_filter = ('timeframe', 'symbol')
    date_hierarchy = 'timestamp'
    ordering = ('-timestamp',)

from .models import MarketDataFeed
@admin.register(MarketDataFeed)
class MarketDataFeedAdmin(admin.ModelAdmin):
    list_display = ('name', 'provider', 'is_active', 'priority')
    list_filter = ('provider', 'is_active')
    search_fields = ('name',)

