from abc import ABC, abstractmethod
from typing import List, Dict, Any
from datetime import datetime

class BaseProvider(ABC):
    """
    Abstract Base Class for Market Data Providers.
    All connectors must implement these methods.
    """
    
    def __init__(self, api_key: str, api_secret: str = None, config: Dict = None):
        self.api_key = api_key
        self.api_secret = api_secret
        self.config = config or {}

    @abstractmethod
    def fetch_candles(self, symbol: str, timeframe: str, count: int = 100) -> List[Dict]:
        """
        Fetch OHLCV data.
        Returns list of dicts: {'timestamp': dt, 'open': 1.0, ...}
        """
        pass

    @abstractmethod
    def get_latest_price(self, symbol: str) -> float:
        """
        Fetch latest L1 quote/price.
        """
        pass
    
    @abstractmethod
    def validate_connection(self) -> bool:
        """
        Test if the API credentials are valid.
        """
        pass
