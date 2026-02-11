from celery import shared_task
from django.utils import timezone
from apps.market_data.models import Symbol, MarketDataFeed, Candlestick
from apps.market_data.providers.oanda import OandaProvider
import logging

logger = logging.getLogger(__name__)

@shared_task
def fetch_market_data(symbol_ticker, provider_name):
    """
    Fetch market data for a symbol from a specific provider.
    """
    logger.info(f"Starting fetch for {symbol_ticker} via {provider_name}")
    
    try:
        # 1. Get Feed Config
        feed = MarketDataFeed.objects.get(name=provider_name, is_active=True)
        
        # 2. Instantiate Provider
        if feed.provider == MarketDataFeed.ProviderType.OANDA:
            provider = OandaProvider(api_key=feed.api_key)
        else:
            logger.warning(f"Provider {feed.provider} not supported Yet")
            return
            
        # 3. Fetch (Currently Stubbed)
        candles = provider.fetch_candles(symbol_ticker, 'M1')
        
        # 4. Save to DB (Stub Logic)
        if candles:
            symbol = Symbol.objects.get(ticker=symbol_ticker)
            for candle in candles:
                Candlestick.objects.update_or_create(
                    symbol=symbol,
                    timestamp=candle['timestamp'],
                    timeframe='M1',
                    defaults={
                        'open': candle['open'],
                        'high': candle['high'],
                        'low': candle['low'],
                        'close': candle['close'],
                        'volume': candle['volume']
                    }
                )
            logger.info(f"Saved {len(candles)} candles for {symbol_ticker}")
            
    except MarketDataFeed.DoesNotExist:
        logger.error(f"Feed {provider_name} not found or inactive")
    except Exception as e:
        logger.error(f"Error fetching data: {str(e)}")
