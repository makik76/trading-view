from django.core.management.base import BaseCommand
from apps.market_data.models import Symbol

class Command(BaseCommand):
    help = 'Seeds initial market data symbols'

    def handle(self, *args, **kwargs):
        symbols = [
            # Forex
            ('EURUSD', 'Euro vs US Dollar', Symbol.AssetClass.FOREX, 0.00001),
            ('GBPUSD', 'British Pound vs US Dollar', Symbol.AssetClass.FOREX, 0.00001),
            ('USDJPY', 'US Dollar vs Japanese Yen', Symbol.AssetClass.FOREX, 0.001),
            
            # Crypto
            ('BTCUSDT', 'Bitcoin Tether', Symbol.AssetClass.CRYPTO, 0.01),
            ('ETHUSDT', 'Ethereum Tether', Symbol.AssetClass.CRYPTO, 0.01),
            ('SOLUSDT', 'Solana Tether', Symbol.AssetClass.CRYPTO, 0.01),
            
            # Stocks
            ('AAPL', 'Apple Inc.', Symbol.AssetClass.STOCKS, 0.01),
            ('TSLA', 'Tesla Inc.', Symbol.AssetClass.STOCKS, 0.01),
            ('NVDA', 'NVIDIA Corp.', Symbol.AssetClass.STOCKS, 0.01),
        ]

        count = 0
        for ticker, name, asset, tick in symbols:
            obj, created = Symbol.objects.get_or_create(
                ticker=ticker,
                defaults={
                    'name': name,
                    'asset_class': asset,
                    'tick_size': tick
                }
            )
            if created:
                count += 1
        
        self.stdout.write(self.style.SUCCESS(f'Successfully seeded {count} symbols'))
