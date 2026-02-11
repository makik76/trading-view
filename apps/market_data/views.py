from rest_framework import viewsets, filters, permissions
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page
from django_filters.rest_framework import DjangoFilterBackend
from .models import Symbol, Candlestick
from .serializers import SymbolSerializer, CandlestickSerializer
from .filters import CandlestickFilter

class SymbolViewSet(viewsets.ReadOnlyModelViewSet):
    """
    Public API to retrieve tradable symbols.
    Supports search by ticker or name.
    """
    queryset = Symbol.objects.filter(is_active=True)
    serializer_class = SymbolSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['ticker', 'name']
    ordering_fields = ['ticker', 'asset_class']

class CandlestickViewSet(viewsets.ReadOnlyModelViewSet):
    """
    Read-only API for historical candle data.
    Cached for 1 minute for high-frequency access.
    """
    queryset = Candlestick.objects.all().order_by('timestamp')
    serializer_class = CandlestickSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_class = CandlestickFilter

    @method_decorator(cache_page(60))
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

