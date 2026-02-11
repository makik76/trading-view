import django_filters
from .models import Candlestick

class CandlestickFilter(django_filters.FilterSet):
    symbol = django_filters.CharFilter(field_name='symbol__ticker', lookup_expr='iexact')
    timeframe = django_filters.CharFilter(lookup_expr='exact')
    from_date = django_filters.DateTimeFilter(field_name='timestamp', lookup_expr='gte')
    to_date = django_filters.DateTimeFilter(field_name='timestamp', lookup_expr='lte')

    class Meta:
        model = Candlestick
        fields = ['symbol', 'timeframe']
