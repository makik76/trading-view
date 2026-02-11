from rest_framework.routers import DefaultRouter
from .views import SymbolViewSet, CandlestickViewSet

router = DefaultRouter()
router.register(r'symbols', SymbolViewSet, basename='symbol')
router.register(r'candles', CandlestickViewSet, basename='candlestick')

urlpatterns = router.urls
