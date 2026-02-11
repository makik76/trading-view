# **DJANGO PROJECT IMPLEMENTATION SPECIFICATION**

## **KONDUIT PRO: Trading Intelligence Platform**

## **Django Implementation Guide**

## **Version 1.0**

| **Document Version:** | 1.0                                                                          |
|-----------------------|------------------------------------------------------------------------------|
| **Date:**             | October 26, 2023                                                             |
| **Prepared for:**     | Django Development Team & AI Agent                                           |
| **Prepared by:**      | Enterprise Architecture & Django Specialists                                 |
| **Status:**           | **IMPLEMENTATION READY**                                                     |
| **Django Version:**   | 4.2+                                                                         |
| **Python Version:**   | 3.10+                                                                        |

---

## **1. PROJECT STRUCTURE & SETUP**

### **1.1 Django Project Structure**

```text
konduit_pro/
│
├── config/                          # Main Django project configuration
│   ├── __init__.py
│   ├── settings/
│   │   ├── __init__.py
│   │   ├── base.py                 # Base settings
│   │   ├── development.py          # Dev environment
│   │   ├── production.py           # Production environment
│   │   └── testing.py              # Testing environment
│   ├── urls.py                     # Main URL routing
│   ├── asgi.py                     # ASGI configuration
│   └── wsgi.py                     # WSGI configuration
│
├── apps/                           # Django applications
│   ├── __init__.py
│   ├── users/                      # User management app
│   ├── market_data/               # Market data processing
│   ├── analysis/                  # AI and technical analysis
│   ├── trading/                   # Trade management
│   ├── backtesting/               # Strategy backtesting
│   ├── notifications/             # Alerts and notifications
│   ├── api/                       # REST API endpoints
│   ├── webhooks/                  # External service integrations
│   └── dashboard/                 # Frontend dashboard
│
├── core/                          # Shared utilities and base classes
│   ├── __init__.py
│   ├── middleware/
│   ├── utils/
│   ├── managers/
│   ├── validators/
│   └── mixins/
│
├── static/                        # Static files
│   ├── css/
│   ├── js/
│   ├── images/
│   └── vendors/
│
├── media/                         # User uploaded files
│   ├── charts/
│   ├── exports/
│   └── temp/
│
├── templates/                     # Django templates
│   ├── base.html
│   ├── includes/
│   └── components/
│
├── requirements/                  # Python dependencies
│   ├── base.txt
│   ├── development.txt
│   ├── production.txt
│   └── testing.txt
│
├── docker/                        # Docker configuration
│   ├── Dockerfile
│   ├── docker-compose.yml
│   └── nginx/
│
├── scripts/                       # Management scripts
│   ├── setup.sh
│   ├── deploy.sh
│   └── migration_helpers/
│
├── tests/                         # Test suites
│   ├── unit/
│   ├── integration/
│   ├── functional/
│   └── fixtures/
│
├── docs/                          # Project documentation
├── .env.example                   # Environment variables template
├── manage.py
├── pyproject.toml                 # Modern Python project config
├── README.md
└── Makefile
```

### **1.2 Django Settings Configuration**

```python
# config/settings/base.py
"""
Base Django settings for Konduit Pro
"""
import os
from pathlib import Path
from datetime import timedelta

# Build paths
BASE_DIR = Path(__file__).resolve().parent.parent.parent

# Security
SECRET_KEY = os.environ.get('SECRET_KEY')
DEBUG = os.environ.get('DEBUG', 'False') == 'True'
ALLOWED_HOSTS = os.environ.get('ALLOWED_HOSTS', 'localhost,127.0.0.1').split(',')

# Application definition
INSTALLED_APPS = [
    # Django core
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    
    # Third-party apps
    'rest_framework',
    'rest_framework_simplejwt',
    'drf_yasg',  # API documentation
    'corsheaders',
    'channels',
    'django_celery_beat',
    'django_celery_results',
    'django_filters',
    'health_check',
    'health_check.db',
    'health_check.cache',
    'health_check.storage',
    
    # Konduit Pro apps
    'apps.users',
    'apps.market_data',
    'apps.analysis',
    'apps.trading',
    'apps.backtesting',
    'apps.notifications',
    'apps.api',
    'apps.webhooks',
    'apps.dashboard',
]

# Middleware
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'corsheaders.middleware.CorsMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'apps.users.middleware.TwoFactorMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
    'core.middleware.RequestLoggingMiddleware',
]

# Database
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.environ.get('DB_NAME', 'konduit_pro'),
        'USER': os.environ.get('DB_USER', 'postgres'),
        'PASSWORD': os.environ.get('DB_PASSWORD', ''),
        'HOST': os.environ.get('DB_HOST', 'localhost'),
        'PORT': os.environ.get('DB_PORT', '5432'),
    },
    'timeseries': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.environ.get('TSDB_NAME', 'konduit_timeseries'),
        'USER': os.environ.get('DB_USER', 'postgres'),
        'PASSWORD': os.environ.get('DB_PASSWORD', ''),
        'HOST': os.environ.get('DB_HOST', 'localhost'),
        'PORT': os.environ.get('DB_PORT', '5432'),
    }
}

# Cache
CACHES = {
    'default': {
        'BACKEND': 'django_redis.cache.RedisCache',
        'LOCATION': os.environ.get('REDIS_URL', 'redis://localhost:6379/0'),
        'OPTIONS': {
            'CLIENT_CLASS': 'django_redis.client.DefaultClient',
            'COMPRESSOR': 'django_redis.compressors.zlib.ZlibCompressor',
        }
    },
    'market_data': {
        'BACKEND': 'django_redis.cache.RedisCache',
        'LOCATION': os.environ.get('REDIS_URL', 'redis://localhost:6379/1'),
    }
}

# REST Framework
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework_simplejwt.authentication.JWTAuthentication',
        'rest_framework.authentication.SessionAuthentication',
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticated',
    ],
    'DEFAULT_RENDERER_CLASSES': [
        'rest_framework.renderers.JSONRenderer',
        'rest_framework.renderers.BrowsableAPIRenderer',
    ],
    'DEFAULT_PARSER_CLASSES': [
        'rest_framework.parsers.JSONParser',
        'rest_framework.parsers.FormParser',
        'rest_framework.parsers.MultiPartParser',
    ],
    'DEFAULT_FILTER_BACKENDS': [
        'django_filters.rest_framework.DjangoFilterBackend',
        'rest_framework.filters.SearchFilter',
        'rest_framework.filters.OrderingFilter',
    ],
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 50,
    'DEFAULT_THROTTLE_CLASSES': [
        'rest_framework.throttling.UserRateThrottle',
        'rest_framework.throttling.AnonRateThrottle',
    ],
    'DEFAULT_THROTTLE_RATES': {
        'user': '1000/minute',
        'anon': '100/minute',
    }
}

# JWT Settings
SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(minutes=30),
    'REFRESH_TOKEN_LIFETIME': timedelta(days=7),
    'ROTATE_REFRESH_TOKENS': True,
    'BLACKLIST_AFTER_ROTATION': True,
    'UPDATE_LAST_LOGIN': True,
    'ALGORITHM': 'HS256',
    'SIGNING_KEY': SECRET_KEY,
    'AUTH_HEADER_TYPES': ('Bearer',),
}

# Celery Configuration
CELERY_BROKER_URL = os.environ.get('CELERY_BROKER_URL', 'redis://localhost:6379/2')
CELERY_RESULT_BACKEND = 'django-db'
CELERY_ACCEPT_CONTENT = ['json']
CELERY_TASK_SERIALIZER = 'json'
CELERY_RESULT_SERIALIZER = 'json'
CELERY_TIMEZONE = 'UTC'
CELERY_TASK_TRACK_STARTED = True
CELERY_TASK_TIME_LIMIT = 30 * 60
CELERY_TASK_SOFT_TIME_LIMIT = 25 * 60

# Channels (WebSockets)
ASGI_APPLICATION = 'config.asgi.application'
CHANNEL_LAYERS = {
    'default': {
        'BACKEND': 'channels_redis.core.RedisChannelLayer',
        'CONFIG': {
            "hosts": [(os.environ.get('REDIS_HOST', 'localhost'), 
                      int(os.environ.get('REDIS_PORT', 6379)))],
        },
    },
}
```

---

## **2. DJANGO APPS IMPLEMENTATION**

### **2.1 Users App (`apps/users/`)**

```python
# apps/users/models.py
from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils import timezone
import uuid

class User(AbstractUser):
    """Custom User model with trading-specific fields"""
    
    USER_TIERS = (
        ('FREE', 'Free Tier'),
        ('PRO', 'Professional'),
        ('INSTITUTIONAL', 'Institutional'),
        ('ENTERPRISE', 'Enterprise'),
    )
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tier = models.CharField(max_length=20, choices=USER_TIERS, default='FREE')
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    mfa_enabled = models.BooleanField(default=False)
    mfa_secret = models.CharField(max_length=32, blank=True, null=True)
    
    # Trading preferences
    risk_profile = models.JSONField(default=dict, blank=True)
    default_account_size = models.DecimalField(max_digits=12, decimal_places=2, default=10000.00)
    default_risk_percent = models.DecimalField(max_digits=5, decimal_places=2, default=2.00)
    
    # Account limits
    daily_trade_limit = models.IntegerField(default=10)
    monthly_data_limit = models.BigIntegerField(default=1000000000)  # 1GB
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    last_login_ip = models.GenericIPAddressField(blank=True, null=True)
    
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']
    
    class Meta:
        indexes = [
            models.Index(fields=['email']),
            models.Index(fields=['tier']),
            models.Index(fields=['created_at']),
        ]
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.email} ({self.tier})"
    
    @property
    def is_pro_tier(self):
        return self.tier in ['PRO', 'INSTITUTIONAL', 'ENTERPRISE']
    
    @property
    def remaining_daily_trades(self):
        from django.db.models import Count
        today = timezone.now().date()
        trades_today = self.trades.filter(created_at__date=today).count()
        return max(0, self.daily_trade_limit - trades_today)


class BrokerConnection(models.Model):
    """User's broker API connections"""
    
    BROKER_CHOICES = (
        ('OANDA', 'OANDA'),
        ('INTERACTIVE_BROKERS', 'Interactive Brokers'),
        ('METATRADER', 'MetaTrader'),
        ('CTRADER', 'cTrader'),
        ('BINANCE', 'Binance'),
        ('COINBASE', 'Coinbase'),
        ('DERIBIT', 'Deribit'),
    )
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='broker_connections')
    broker = models.CharField(max_length=50, choices=BROKER_CHOICES)
    account_id = models.CharField(max_length=100)
    account_name = models.CharField(max_length=200, blank=True)
    
    # API credentials (encrypted)
    api_key = models.TextField()
    api_secret = models.TextField()
    api_passphrase = models.TextField(blank=True, null=True)  # For exchanges that need it
    
    # Connection status
    is_active = models.BooleanField(default=True)
    is_default = models.BooleanField(default=False)
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    last_used = models.DateTimeField(auto_now=True)
    last_sync = models.DateTimeField(blank=True, null=True)
    
    class Meta:
        unique_together = ['user', 'broker', 'account_id']
        ordering = ['-is_default', '-last_used']
    
    def __str__(self):
        return f"{self.user.email} - {self.broker} ({self.account_id})"


class UserSession(models.Model):
    """Track user sessions for security and analytics"""
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sessions')
    session_key = models.CharField(max_length=40)
    ip_address = models.GenericIPAddressField()
    user_agent = models.TextField()
    location = models.JSONField(default=dict, blank=True)  # GeoIP data
    
    # Device info
    device_type = models.CharField(max_length=50, blank=True)
    browser = models.CharField(max_length=100, blank=True)
    os = models.CharField(max_length=100, blank=True)
    
    # Status
    is_active = models.BooleanField(default=True)
    expires_at = models.DateTimeField()
    
    created_at = models.DateTimeField(auto_now_add=True)
    last_activity = models.DateTimeField(auto_now=True)
    
    class Meta:
        indexes = [
            models.Index(fields=['user', 'is_active']),
            models.Index(fields=['expires_at']),
        ]
        ordering = ['-last_activity']
    
    def __str__(self):
        return f"{self.user.email} - {self.ip_address}"


class APIKey(models.Model):
    """API keys for programmatic access"""
    
    PERMISSION_CHOICES = (
        ('READ_ONLY', 'Read Only'),
        ('TRADE', 'Trade'),
        ('ADMIN', 'Administrative'),
    )
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='api_keys')
    name = models.CharField(max_length=100)
    key = models.CharField(max_length=64, unique=True, editable=False)
    secret = models.CharField(max_length=64, editable=False)
    
    # Permissions
    permissions = models.JSONField(default=list)  # List of allowed endpoints
    rate_limit = models.IntegerField(default=1000)  # Requests per minute
    
    # Status
    is_active = models.BooleanField(default=True)
    expires_at = models.DateTimeField(blank=True, null=True)
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    last_used = models.DateTimeField(blank=True, null=True)
    
    class Meta:
        indexes = [
            models.Index(fields=['key']),
            models.Index(fields=['user', 'is_active']),
        ]
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.name} ({self.user.email})"
    
    def save(self, *args, **kwargs):
        if not self.key:
            self.key = self.generate_key()
            self.secret = self.generate_secret()
        super().save(*args, **kwargs)
    
    def generate_key(self):
        import secrets
        return secrets.token_urlsafe(32)
    
    def generate_secret(self):
        import secrets
        return secrets.token_urlsafe(32)
```

```python
# apps/users/views.py
from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate
from django.utils import timezone
import logging

from .models import User, BrokerConnection, APIKey
from .serializers import (
    UserSerializer, UserRegistrationSerializer,
    BrokerConnectionSerializer, APIKeySerializer,
    LoginSerializer, MFASetupSerializer
)
from .permissions import IsOwner, IsAdminOrSelf
from .throttles import LoginThrottle

logger = logging.getLogger(__name__)

class UserViewSet(viewsets.ModelViewSet):
    """ViewSet for user management"""
    
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated, IsAdminOrSelf]
    
    def get_queryset(self):
        """Users can only see their own profile unless admin"""
        if self.request.user.is_staff:
            return User.objects.all()
        return User.objects.filter(id=self.request.user.id)
    
    @action(detail=False, methods=['post'], permission_classes=[permissions.AllowAny])
    def register(self, request):
        """User registration endpoint"""
        serializer = UserRegistrationSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            refresh = RefreshToken.for_user(user)
            
            # Log registration
            logger.info(f"New user registered: {user.email}")
            
            return Response({
                'user': UserSerializer(user).data,
                'refresh': str(refresh),
                'access': str(refresh.access_token),
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=False, methods=['post'], permission_classes=[permissions.AllowAny])
    def login(self, request):
        """User login with MFA support"""
        throttle_classes = [LoginThrottle]
        
        serializer = LoginSerializer(data=request.data)
        if serializer.is_valid():
            email = serializer.validated_data['email']
            password = serializer.validated_data['password']
            user = authenticate(request, username=email, password=password)
            
            if user:
                # Check if MFA is enabled
                if user.mfa_enabled:
                    mfa_token = RefreshToken.for_user(user)
                    return Response({
                        'requires_mfa': True,
                        'mfa_token': str(mfa_token.access_token),
                    }, status=status.HTTP_200_OK)
                
                # Regular login
                refresh = RefreshToken.for_user(user)
                
                # Update last login
                user.last_login = timezone.now()
                user.save(update_fields=['last_login'])
                
                logger.info(f"User logged in: {user.email}")
                
                return Response({
                    'user': UserSerializer(user).data,
                    'refresh': str(refresh),
                    'access': str(refresh.access_token),
                })
            
            logger.warning(f"Failed login attempt for email: {email}")
            return Response(
                {'error': 'Invalid credentials'},
                status=status.HTTP_401_UNAUTHORIZED
            )
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=False, methods=['post'])
    def setup_mfa(self, request):
        """Setup Multi-Factor Authentication"""
        serializer = MFASetupSerializer(data=request.data)
        if serializer.is_valid():
            secret = serializer.validated_data.get('secret')
            code = serializer.validated_data.get('code')
            
            # Verify code
            import pyotp
            totp = pyotp.TOTP(secret)
            if totp.verify(code):
                request.user.mfa_enabled = True
                request.user.mfa_secret = secret
                request.user.save()
                
                logger.info(f"MFA enabled for user: {request.user.email}")
                
                return Response({'message': 'MFA setup successful'})
            
            return Response(
                {'error': 'Invalid verification code'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class BrokerConnectionViewSet(viewsets.ModelViewSet):
    """ViewSet for broker connections"""
    
    queryset = BrokerConnection.objects.all()
    serializer_class = BrokerConnectionSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwner]
    
    def get_queryset(self):
        return BrokerConnection.objects.filter(user=self.request.user)
    
    def perform_create(self, serializer):
        # Encrypt API credentials before saving
        connection = serializer.save(user=self.request.user)
        connection.encrypt_credentials()
        connection.save()
        
        logger.info(f"New broker connection created: {connection.broker} for {self.request.user.email}")
    
    @action(detail=True, methods=['post'])
    def test(self, request, pk=None):
        """Test broker connection"""
        connection = self.get_object()
        try:
            # Test connection
            is_valid = connection.test_connection()
            if is_valid:
                return Response({'status': 'connected'})
            return Response(
                {'error': 'Connection failed'},
                status=status.HTTP_400_BAD_REQUEST
            )
        except Exception as e:
            logger.error(f"Broker connection test failed: {str(e)}")
            return Response(
                {'error': str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )
    
    @action(detail=True, methods=['post'])
    def sync(self, request, pk=None):
        """Sync account data from broker"""
        connection = self.get_object()
        
        # Trigger async sync task
        from .tasks import sync_broker_account
        sync_broker_account.delay(connection.id)
        
        return Response({'message': 'Sync started'})


class APIKeyViewSet(viewsets.ModelViewSet):
    """ViewSet for API key management"""
    
    queryset = APIKey.objects.all()
    serializer_class = APIKeySerializer
    permission_classes = [permissions.IsAuthenticated, IsOwner]
    
    def get_queryset(self):
        return APIKey.objects.filter(user=self.request.user)
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
        
        logger.info(f"New API key created for {self.request.user.email}")
    
    @action(detail=True, methods=['post'])
    def rotate(self, request, pk=None):
        """Rotate API key (generate new secret)"""
        api_key = self.get_object()
        api_key.secret = api_key.generate_secret()
        api_key.save()
        
        logger.info(f"API key rotated for {self.request.user.email}")
        
        return Response({'message': 'API key rotated successfully'})
    
    @action(detail=True, methods=['post'])
    def revoke(self, request, pk=None):
        """Revoke API key"""
        api_key = self.get_object()
        api_key.is_active = False
        api_key.save()
        
        logger.info(f"API key revoked for {self.request.user.email}")
        
        return Response({'message': 'API key revoked'})
```

### **2.2 Market Data App (`apps/market_data/`)**

```python
# apps/market_data/models.py
from django.db import models
from django.core.validators import MinValueValidator
import uuid
from decimal import Decimal

class Symbol(models.Model):
    """Financial instrument/trading pair"""
    
    ASSET_CLASSES = (
        ('FOREX', 'Forex'),
        ('CRYPTO', 'Cryptocurrency'),
        ('STOCKS', 'Stocks'),
        ('INDICES', 'Indices'),
        ('COMMODITIES', 'Commodities'),
        ('FUTURES', 'Futures'),
        ('OPTIONS', 'Options'),
    )
    
    EXCHANGES = (
        ('OANDA', 'OANDA'),
        ('BINANCE', 'Binance'),
        ('COINBASE', 'Coinbase'),
        ('NYSE', 'New York Stock Exchange'),
        ('NASDAQ', 'NASDAQ'),
        ('CME', 'Chicago Mercantile Exchange'),
        ('DERIBIT', 'Deribit'),
    )
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    symbol = models.CharField(max_length=20, unique=True)  # e.g., EURUSD, BTCUSDT
    name = models.CharField(max_length=100)  # Full name
    base_currency = models.CharField(max_length=10)  # e.g., EUR, BTC
    quote_currency = models.CharField(max_length=10)  # e.g., USD, USDT
    asset_class = models.CharField(max_length=20, choices=ASSET_CLASSES)
    exchange = models.CharField(max_length=20, choices=EXCHANGES)
    
    # Trading specifications
    tick_size = models.DecimalField(max_digits=12, decimal_places=8)  # Minimum price movement
    lot_size = models.DecimalField(max_digits=12, decimal_places=2, default=1.0)
    min_trade_size = models.DecimalField(max_digits=12, decimal_places=2)
    max_trade_size = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal('1000000'))
    
    # Margin and leverage
    margin_requirement = models.DecimalField(max_digits=5, decimal_places=2, default=100.0)
    max_leverage = models.DecimalField(max_digits=5, decimal_places=2, default=1.0)
    
    # Status
    is_active = models.BooleanField(default=True)
    is_tradable = models.BooleanField(default=True)
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        indexes = [
            models.Index(fields=['symbol']),
            models.Index(fields=['asset_class', 'is_active']),
            models.Index(fields=['exchange', 'is_tradable']),
        ]
        ordering = ['symbol']
    
    def __str__(self):
        return f"{self.symbol} ({self.exchange})"
    
    @property
    def pip_value(self):
        """Calculate pip value based on quote currency"""
        if self.quote_currency in ['USD', 'USDT']:
            return Decimal('0.0001') if self.symbol.endswith('JPY') else Decimal('0.00001')
        return Decimal('0.01')
    
    @property
    def pip_position(self):
        """Position of pip in price (4 or 2 decimal places)"""
        return 4 if self.symbol.endswith('JPY') else 5


class MarketDataFeed(models.Model):
    """Configuration for market data feeds"""
    
    PROVIDERS = (
        ('OANDA', 'OANDA'),
        ('BINANCE', 'Binance'),
        ('COINBASE', 'Coinbase'),
        ('POLYGON', 'Polygon.io'),
        ('ALPACA', 'Alpaca'),
        ('TWELVE_DATA', 'Twelve Data'),
    )
    
    PROTOCOLS = (
        ('REST', 'REST API'),
        ('WEBSOCKET', 'WebSocket'),
        ('FIX', 'FIX Protocol'),
        ('SOCKETIO', 'Socket.IO'),
    )
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100)
    provider = models.CharField(max_length=20, choices=PROVIDERS)
    protocol = models.CharField(max_length=20, choices=PROTOCOLS)
    
    # Connection details
    base_url = models.URLField()
    websocket_url = models.URLField(blank=True, null=True)
    api_key = models.TextField(blank=True, null=True)  # Encrypted
    api_secret = models.TextField(blank=True, null=True)  # Encrypted
    
    # Capabilities
    supports_realtime = models.BooleanField(default=False)
    supports_historical = models.BooleanField(default=False)
    supports_orderbook = models.BooleanField(default=False)
    max_symbols_per_connection = models.IntegerField(default=100)
    
    # Rate limits
    requests_per_minute = models.IntegerField(default=60)
    requests_per_day = models.IntegerField(default=50000)
    
    # Status
    is_active = models.BooleanField(default=True)
    last_heartbeat = models.DateTimeField(blank=True, null=True)
    error_count = models.IntegerField(default=0)
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        indexes = [
            models.Index(fields=['provider', 'is_active']),
            models.Index(fields=['last_heartbeat']),
        ]
        ordering = ['provider']
    
    def __str__(self):
        return f"{self.name} ({self.provider})"


class Candlestick(models.Model):
    """OHLCV candlestick data"""
    
    TIMEFRAMES = (
        ('M1', '1 Minute'),
        ('M5', '5 Minutes'),
        ('M15', '15 Minutes'),
        ('M30', '30 Minutes'),
        ('H1', '1 Hour'),
        ('H4', '4 Hours'),
        ('D1', 'Daily'),
        ('W1', 'Weekly'),
        ('MN', 'Monthly'),
    )
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    symbol = models.ForeignKey(Symbol, on_delete=models.CASCADE, related_name='candles')
    timeframe = models.CharField(max_length=5, choices=TIMEFRAMES)
    
    # OHLCV data
    timestamp = models.DateTimeField()  # Start time of candle
    open = models.DecimalField(max_digits=20, decimal_places=8)
    high = models.DecimalField(max_digits=20, decimal_places=8)
    low = models.DecimalField(max_digits=20, decimal_places=8)
    close = models.DecimalField(max_digits=20, decimal_places=8)
    volume = models.DecimalField(max_digits=20, decimal_places=2)
    
    # Additional data
    trades = models.IntegerField(default=0)  # Number of trades in period
    vwap = models.DecimalField(max_digits=20, decimal_places=8, blank=True, null=True)  # Volume weighted avg price
    
    # Source
    feed = models.ForeignKey(MarketDataFeed, on_delete=models.SET_NULL, null=True, blank=True)
    is_complete = models.BooleanField(default=True)  # Whether candle is finalized
    
    class Meta:
        indexes = [
            models.Index(fields=['symbol', 'timeframe', 'timestamp']),
            models.Index(fields=['timestamp']),
            models.Index(fields=['symbol', 'is_complete']),
        ]
        unique_together = ['symbol', 'timeframe', 'timestamp']
        ordering = ['timestamp']
    
    def __str__(self):
        return f"{self.symbol.symbol} {self.timeframe} - {self.timestamp}"
    
    @property
    def body(self):
        """Absolute candle body size"""
        return abs(self.close - self.open)
    
    @property
    def upper_shadow(self):
        """Upper shadow/wick size"""
        return self.high - max(self.open, self.close)
    
    @property
    def lower_shadow(self):
        """Lower shadow/wick size"""
        return min(self.open, self.close) - self.low
    
    @property
    def is_bullish(self):
        """Check if candle is bullish"""
        return self.close > self.open
    
    @property
    def is_bearish(self):
        """Check if candle is bearish"""
        return self.close < self.open


class TickData(models.Model):
    """Tick-by-tick market data"""
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    symbol = models.ForeignKey(Symbol, on_delete=models.CASCADE, related_name='ticks')
    
    # Price data
    timestamp = models.DateTimeField(db_index=True)
    bid = models.DecimalField(max_digits=20, decimal_places=8)
    ask = models.DecimalField(max_digits=20, decimal_places=8)
    last = models.DecimalField(max_digits=20, decimal_places=8, blank=True, null=True)
    
    # Volume
    volume = models.DecimalField(max_digits=20, decimal_places=2)
    
    # Market conditions
    spread = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    
    # Source
    feed = models.ForeignKey(MarketDataFeed, on_delete=models.SET_NULL, null=True, blank=True)
    
    class Meta:
        indexes = [
            models.Index(fields=['symbol', 'timestamp']),
            models.Index(fields=['timestamp']),
        ]
        ordering = ['timestamp']
    
    def __str__(self):
        return f"{self.symbol.symbol} - {self.timestamp}"
    
    def save(self, *args, **kwargs):
        # Calculate spread
        if self.bid and self.ask:
            self.spread = self.ask - self.bid
        super().save(*args, **kwargs)


class OrderBook(models.Model):
    """Market order book snapshots"""
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    symbol = models.ForeignKey(Symbol, on_delete=models.CASCADE, related_name='orderbooks')
    
    # Snapshot data
    timestamp = models.DateTimeField(db_index=True)
    snapshot_id = models.BigIntegerField()  # Exchange-specific snapshot ID
    
    # Aggregated data
    total_bid_volume = models.DecimalField(max_digits=20, decimal_places=2)
    total_ask_volume = models.DecimalField(max_digits=20, decimal_places=2)
    vwap = models.DecimalField(max_digits=20, decimal_places=8, blank=True, null=True)
    
    # Source
    feed = models.ForeignKey(MarketDataFeed, on_delete=models.SET_NULL, null=True, blank=True)
    
    class Meta:
        indexes = [
            models.Index(fields=['symbol', 'timestamp']),
            models.Index(fields=['timestamp']),
        ]
        unique_together = ['symbol', 'snapshot_id']
        ordering = ['-timestamp']
    
    def __str__(self):
        return f"{self.symbol.symbol} OrderBook - {self.timestamp}"


class OrderBookLevel(models.Model):
    """Individual price levels in order book"""
    
    SIDE_CHOICES = (
        ('BID', 'Bid'),
        ('ASK', 'Ask'),
    )
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    orderbook = models.ForeignKey(OrderBook, on_delete=models.CASCADE, related_name='levels')
    side = models.CharField(max_length=3, choices=SIDE_CHOICES)
    
    # Price level data
    price = models.DecimalField(max_digits=20, decimal_places=8)
    volume = models.DecimalField(max_digits=20, decimal_places=2)
    orders = models.IntegerField(default=1)  # Number of orders at this level
    
    class Meta:
        indexes = [
            models.Index(fields=['orderbook', 'side']),
            models.Index(fields=['orderbook', 'side', 'price']),
        ]
        ordering = ['side', '-price'] if side == 'BID' else ['side', 'price']
    
    def __str__(self):
        return f"{self.side} {self.price} x {self.volume}"
```

```python
# apps/market_data/tasks.py
from celery import shared_task
from django.utils import timezone
from datetime import timedelta
import asyncio
import websockets
import json
import logging
from decimal import Decimal

from .models import Symbol, MarketDataFeed, Candlestick, TickData, OrderBook
from .utils.data_fetchers import OandaFetcher, BinanceFetcher, PolygonFetcher

logger = logging.getLogger(__name__)

@shared_task(bind=True, max_retries=3)
def fetch_historical_data(self, symbol_id, timeframe, start_date, end_date):
    """Fetch historical candlestick data"""
    try:
        symbol = Symbol.objects.get(id=symbol_id)
        feed = MarketDataFeed.objects.filter(
            provider=symbol.exchange,
            is_active=True
        ).first()
        
        if not feed:
            logger.error(f"No active feed found for {symbol.exchange}")
            return
        
        # Select appropriate fetcher
        if feed.provider == 'OANDA':
            fetcher = OandaFetcher(feed.api_key)
        elif feed.provider == 'BINANCE':
            fetcher = BinanceFetcher(feed.api_key, feed.api_secret)
        else:
            logger.error(f"Unsupported provider: {feed.provider}")
            return
        
        # Fetch data
        candles = fetcher.fetch_historical_candles(
            symbol.symbol,
            timeframe,
            start_date,
            end_date
        )
        
        # Save candles
        saved_count = 0
        for candle_data in candles:
            candle, created = Candlestick.objects.update_or_create(
                symbol=symbol,
                timeframe=timeframe,
                timestamp=candle_data['timestamp'],
                defaults={
                    'open': Decimal(candle_data['open']),
                    'high': Decimal(candle_data['high']),
                    'low': Decimal(candle_data['low']),
                    'close': Decimal(candle_data['close']),
                    'volume': Decimal(candle_data['volume']),
                    'feed': feed,
                }
            )
            if created:
                saved_count += 1
        
        logger.info(f"Saved {saved_count} candles for {symbol.symbol} {timeframe}")
        return saved_count
        
    except Exception as e:
        logger.error(f"Error fetching historical data: {str(e)}")
        self.retry(exc=e, countdown=60)


@shared_task
def stream_realtime_data(feed_id, symbols):
    """Stream real-time market data from feed"""
    feed = MarketDataFeed.objects.get(id=feed_id)
    
    if feed.protocol == 'WEBSOCKET':
        # WebSocket streaming
        asyncio.run(websocket_stream(feed, symbols))
    else:
        # REST polling
        poll_realtime_data.delay(feed_id, symbols)


async def websocket_stream(feed, symbols):
    """WebSocket stream handler"""
    try:
        async with websockets.connect(feed.websocket_url) as websocket:
            # Subscribe to symbols
            subscribe_msg = {
                'action': 'subscribe',
                'symbols': symbols
            }
            await websocket.send(json.dumps(subscribe_msg))
            
            # Process incoming messages
            async for message in websocket:
                data = json.loads(message)
                await process_realtime_data.delay(feed.id, data)
                
    except Exception as e:
        logger.error(f"WebSocket error: {str(e)}")
        # Reconnect after delay
        asyncio.sleep(5)
        await websocket_stream(feed, symbols)


@shared_task
def process_realtime_data(feed_id, data):
    """Process incoming real-time data"""
    feed = MarketDataFeed.objects.get(id=feed_id)
    
    if 'candle' in data:
        process_candle_data(feed, data)
    elif 'tick' in data:
        process_tick_data(feed, data)
    elif 'orderbook' in data:
        process_orderbook_data(feed, data)


def process_candle_data(feed, data):
    """Process candle data"""
    candle_data = data['candle']
    
    try:
        symbol = Symbol.objects.get(symbol=candle_data['instrument'])
        
        candle, created = Candlestick.objects.update_or_create(
            symbol=symbol,
            timeframe=candle_data['granularity'],
            timestamp=candle_data['time'],
            defaults={
                'open': Decimal(candle_data['open']),
                'high': Decimal(candle_data['high']),
                'low': Decimal(candle_data['low']),
                'close': Decimal(candle_data['close']),
                'volume': Decimal(candle_data['volume']),
                'feed': feed,
                'is_complete': candle_data['complete']
            }
        )
        
        # Trigger candle completion events
        if candle_data['complete']:
            on_candle_complete.delay(candle.id)
            
    except Symbol.DoesNotExist:
        logger.error(f"Symbol not found: {candle_data['instrument']}")
    except Exception as e:
        logger.error(f"Error processing candle: {str(e)}")


@shared_task
def on_candle_complete(candle_id):
    """Handle candle completion events"""
    from apps.analysis.tasks import analyze_candle
    from apps.trading.tasks import check_trade_triggers
    
    candle = Candlestick.objects.get(id=candle_id)
    
    # Trigger analysis
    analyze_candle.delay(candle_id)
    
    # Check trade triggers
    check_trade_triggers.delay(candle.symbol_id, candle.timeframe)


@shared_task
def cleanup_old_data(days_to_keep=30):
    """Clean up old market data"""
    cutoff_date = timezone.now() - timedelta(days=days_to_keep)
    
    # Clean up old tick data
    tick_count = TickData.objects.filter(timestamp__lt=cutoff_date).delete()[0]
    
    # Clean up old orderbook snapshots (keep only hourly)
    ob_cutoff = timezone.now() - timedelta(hours=24)
    OrderBook.objects.filter(
        timestamp__lt=ob_cutoff
    ).exclude(
        timestamp__minute=0,  # Keep hourly snapshots
        timestamp__second=0
    ).delete()
    
    logger.info(f"Cleaned up {tick_count} old ticks")
```

### **2.3 Analysis App (`apps/analysis/`)**

```python
# apps/analysis/models.py
from django.db import models
import uuid
from decimal import Decimal

class MarketStructure(models.Model):
    """Market structure analysis results"""
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    symbol = models.ForeignKey('market_data.Symbol', on_delete=models.CASCADE)
    timeframe = models.CharField(max_length=5)  # M1, H1, D1, etc.
    
    # Structure elements
    higher_highs = models.JSONField(default=list)  # List of higher high points
    lower_lows = models.JSONField(default=list)   # List of lower low points
    support_levels = models.JSONField(default=list)  # Support zones
    resistance_levels = models.JSONField(default=list)  # Resistance zones
    
    # Fractals
    bullish_fractals = models.JSONField(default=list)
    bearish_fractals = models.JSONField(default=list)
    
    # Market state
    trend_direction = models.CharField(max_length=10)  # BULLISH, BEARISH, RANGING
    trend_strength = models.DecimalField(max_digits=5, decimal_places=2)  # 0-100
    
    # Analysis metadata
    analyzed_at = models.DateTimeField(auto_now_add=True)
    valid_until = models.DateTimeField()
    confidence_score = models.DecimalField(max_digits=5, decimal_places=2)  # 0-100
    
    class Meta:
        indexes = [
            models.Index(fields=['symbol', 'timeframe', 'analyzed_at']),
            models.Index(fields=['analyzed_at']),
        ]
        unique_together = ['symbol', 'timeframe', 'analyzed_at']
    
    def __str__(self):
        return f"{self.symbol.symbol} {self.timeframe} Structure"


class LiquidityZone(models.Model):
    """Identified liquidity zones"""
    
    ZONE_TYPES = (
        ('STOP_CLUSTER', 'Stop Loss Cluster'),
        ('EQUAL_HIGH', 'Equal High'),
        ('EQUAL_LOW', 'Equal Low'),
        ('FAIR_VALUE_GAP', 'Fair Value Gap'),
        ('ORDER_BLOCK', 'Order Block'),
        ('LIQUIDITY_VOID', 'Liquidity Void'),
        ('SWEEP_TARGET', 'Sweep Target'),
    )
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    symbol = models.ForeignKey('market_data.Symbol', on_delete=models.CASCADE)
    zone_type = models.CharField(max_length=20, choices=ZONE_TYPES)
    
    # Price range
    price_high = models.DecimalField(max_digits=20, decimal_places=8)
    price_low = models.DecimalField(max_digits=20, decimal_places=8)
    
    # Zone properties
    strength = models.DecimalField(max_digits=5, decimal_places=2)  # 0-100
    volume_profile = models.JSONField(default=dict)  # Volume at price levels
    time_created = models.DateTimeField()  # When zone was formed
    times_tested = models.IntegerField(default=0)  # How many times price tested zone
    
    # Status
    is_active = models.BooleanField(default=True)
    is_mitigated = models.BooleanField(default=False)
    mitigated_at = models.DateTimeField(null=True, blank=True)
    
    # Metadata
    detected_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        indexes = [
            models.Index(fields=['symbol', 'zone_type', 'is_active']),
            models.Index(fields=['symbol', 'price_low', 'price_high']),
        ]
    
    def __str__(self):
        return f"{self.symbol.symbol} {self.zone_type} ({self.price_low}-{self.price_high})"
    
    @property
    def midpoint(self):
        """Calculate zone midpoint"""
        return (self.price_high + self.price_low) / 2
    
    @property
    def width(self):
        """Calculate zone width"""
        return self.price_high - self.price_low


class ChartAnalysis(models.Model):
    """AI-powered chart analysis results"""
    
    ANALYSIS_TYPES = (
        ('STRUCTURE', 'Market Structure'),
        ('PATTERN', 'Pattern Recognition'),
        ('LIQUIDITY', 'Liquidity Analysis'),
        ('SUPPORT_RESISTANCE', 'Support & Resistance'),
        ('COMPREHENSIVE', 'Comprehensive Analysis'),
    )
    
    STATUS_CHOICES = (
        ('PENDING', 'Pending'),
        ('PROCESSING', 'Processing'),
        ('COMPLETED', 'Completed'),
        ('FAILED', 'Failed'),
    )
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey('users.User', on_delete=models.CASCADE)
    
    # Analysis request
    analysis_type = models.CharField(max_length=20, choices=ANALYSIS_TYPES)
    chart_image = models.ImageField(upload_to='chart_analysis/', null=True, blank=True)
    symbol = models.ForeignKey('market_data.Symbol', on_delete=models.SET_NULL, null=True, blank=True)
    timeframe = models.CharField(max_length=5, blank=True)
    
    # AI model used
    ai_model = models.CharField(max_length=50)  # claude-3.5-sonnet, gpt-4o, etc.
    model_config = models.JSONField(default=dict)  # Model-specific configuration
    
    # Analysis results
    raw_response = models.JSONField(default=dict)  # Raw AI response
    structured_results = models.JSONField(default=dict)  # Parsed structured data
    annotations = models.JSONField(default=list)  # Chart annotations
    probability_scores = models.JSONField(default=dict)  # Various probability scores
    
    # Trade setup (if applicable)
    trade_setup = models.JSONField(default=dict, blank=True)
    k_score = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    
    # Status
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    error_message = models.TextField(blank=True)
    
    # Performance metrics
    processing_time_ms = models.IntegerField(null=True, blank=True)
    token_count = models.IntegerField(null=True, blank=True)
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        indexes = [
            models.Index(fields=['user', 'status', 'created_at']),
            models.Index(fields=['symbol', 'timeframe']),
            models.Index(fields=['k_score']),
        ]
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Chart Analysis {self.id} - {self.analysis_type}"


class PatternRecognition(models.Model):
    """Recognized chart patterns"""
    
    PATTERN_TYPES = (
        ('HEAD_SHOULDERS', 'Head and Shoulders'),
        ('INVERSE_HEAD_SHOULDERS', 'Inverse Head and Shoulders'),
        ('DOUBLE_TOP', 'Double Top'),
        ('DOUBLE_BOTTOM', 'Double Bottom'),
        ('TRIANGLE', 'Triangle'),
        ('WEDGE', 'Wedge'),
        ('FLAG', 'Flag'),
        ('PENNANT', 'Pennant'),
        ('CUP_HANDLE', 'Cup and Handle'),
    )
    
    PATTERN_CLASS = (
        ('REVERSAL', 'Reversal'),
        ('CONTINUATION', 'Continuation'),
        ('BILATERAL', 'Bilateral'),
    )
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    symbol = models.ForeignKey('market_data.Symbol', on_delete=models.CASCADE)
    timeframe = models.CharField(max_length=5)
    
    # Pattern identification
    pattern_type = models.CharField(max_length=30, choices=PATTERN_TYPES)
    pattern_class = models.CharField(max_length=15, choices=PATTERN_CLASS)
    
    # Pattern geometry
    points = models.JSONField(default=list)  # Pattern points [x1,y1, x2,y2, ...]
    breakout_direction = models.CharField(max_length=10, blank=True)  # BULLISH, BEARISH
    breakout_price = models.DecimalField(max_digits=20, decimal_places=8, null=True, blank=True)
    
    # Pattern metrics
    pattern_height = models.DecimalField(max_digits=20, decimal_places=8)
    pattern_width = models.IntegerField()  # Number of candles
    volume_profile = models.JSONField(default=dict)
    
    # Probability and confidence
    detection_confidence = models.DecimalField(max_digits=5, decimal_places=2)  # 0-100
    success_probability = models.DecimalField(max_digits=5, decimal_places=2)  # 0-100
    risk_reward_ratio = models.DecimalField(max_digits=5, decimal_places=2)
    
    # Status
    is_active = models.BooleanField(default=True)
    is_completed = models.BooleanField(default=False)
    completed_at = models.DateTimeField(null=True, blank=True)
    
    # Metadata
    detected_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        indexes = [
            models.Index(fields=['symbol', 'timeframe', 'pattern_type', 'is_active']),
            models.Index(fields=['detected_at']),
        ]
    
    def __str__(self):
        return f"{self.symbol.symbol} {self.pattern_type} - {self.timeframe}"


class KScore(models.Model):
    """Konduit Probability Score calculation"""
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    symbol = models.ForeignKey('market_data.Symbol', on_delete=models.CASCADE)
    timeframe = models.CharField(max_length=5)
    
    # Score components (0-100)
    zone_freshness = models.DecimalField(max_digits=5, decimal_places=2)
    timeframe_confluence = models.DecimalField(max_digits=5, decimal_places=2)
    session_alignment = models.DecimalField(max_digits=5, decimal_places=2)
    liquidity_proximity = models.DecimalField(max_digits=5, decimal_places=2)
    news_impact_distance = models.DecimalField(max_digits=5, decimal_places=2)
    volume_confirmation = models.DecimalField(max_digits=5, decimal_places=2)
    order_flow_alignment = models.DecimalField(max_digits=5, decimal_places=2)
    pattern_quality = models.DecimalField(max_digits=5, decimal_places=2)
    risk_reward_ratio = models.DecimalField(max_digits=5, decimal_places=2)
    correlation_impact = models.DecimalField(max_digits=5, decimal_places=2)
    market_regime = models.DecimalField(max_digits=5, decimal_places=2)
    historical_performance = models.DecimalField(max_digits=5, decimal_places=2)
    sentiment_alignment = models.DecimalField(max_digits=5, decimal_places=2)
    volatility_regime = models.DecimalField(max_digits=5, decimal_places=2)
    
    # Composite score
    k_score = models.DecimalField(max_digits=5, decimal_places=2)  # 0-100
    
    # Classification
    score_class = models.CharField(max_length=20)  # LOW, MEDIUM, HIGH, VERY_HIGH
    
    # Metadata
    calculated_at = models.DateTimeField(auto_now_add=True)
    valid_until = models.DateTimeField()
    
    class Meta:
        indexes = [
            models.Index(fields=['symbol', 'timeframe', 'calculated_at']),
            models.Index(fields=['k_score']),
        ]
        ordering = ['-calculated_at']
    
    def __str__(self):
        return f"{self.symbol.symbol} K-Score: {self.k_score}"
    
    def save(self, *args, **kwargs):
        # Calculate composite score
        weights = {
            'zone_freshness': 0.15,
            'timeframe_confluence': 0.12,
            'session_alignment': 0.10,
            'liquidity_proximity': 0.10,
            'news_impact_distance': 0.08,
            'volume_confirmation': 0.08,
            'order_flow_alignment': 0.08,
            'pattern_quality': 0.07,
            'risk_reward_ratio': 0.07,
            'correlation_impact': 0.05,
            'market_regime': 0.05,
            'historical_performance': 0.03,
            'sentiment_alignment': 0.02,
            'volatility_regime': 0.02,
        }
        
        # Calculate weighted sum
        weighted_sum = sum(
            getattr(self, factor) * weight
            for factor, weight in weights.items()
        )
        
        self.k_score = weighted_sum
        
        # Classify score
        if self.k_score >= 80:
            self.score_class = 'VERY_HIGH'
        elif self.k_score >= 65:
            self.score_class = 'HIGH'
        elif self.k_score >= 40:
            self.score_class = 'MEDIUM'
        else:
            self.score_class = 'LOW'
        
        # Set expiration (24 hours)
        from django.utils import timezone
        from datetime import timedelta
        self.valid_until = timezone.now() + timedelta(hours=24)
        
        super().save(*args, **kwargs)
```

```python
# apps/analysis/ai_services.py
import anthropic
import openai
from django.conf import settings
from django.core.cache import cache
import base64
import json
from typing import Dict, Any, Optional
import logging

logger = logging.getLogger(__name__)

class ClaudeService:
    """Service for interacting with Claude AI"""
    
    def __init__(self):
        self.client = anthropic.Anthropic(api_key=settings.ANTHROPIC_API_KEY)
        self.model = "claude-3-5-sonnet-20241022"
    
    def analyze_chart_image(self, image_path: str, analysis_type: str = "comprehensive") -> Dict[str, Any]:
        """
        Analyze chart image using Claude Vision
        
        Args:
            image_path: Path to chart image
            analysis_type: Type of analysis to perform
            
        Returns:
            Dict containing analysis results
        """
        try:
            # Read and encode image
            with open(image_path, "rb") as image_file:
                image_data = base64.b64encode(image_file.read()).decode("utf-8")
            
            # Prepare prompt based on analysis type
            prompts = {
                "structure": self._get_structure_prompt(),
                "liquidity": self._get_liquidity_prompt(),
                "support_resistance": self._get_support_resistance_prompt(),
                "comprehensive": self._get_comprehensive_prompt(),
            }
            
            prompt = prompts.get(analysis_type, self._get_comprehensive_prompt())
            
            # Call Claude API
            response = self.client.messages.create(
                model=self.model,
                max_tokens=4000,
                temperature=0.1,
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "image",
                                "source": {
                                    "type": "base64",
                                    "media_type": "image/png",
                                    "data": image_data
                                }
                            },
                            {
                                "type": "text",
                                "text": prompt
                            }
                        ]
                    }
                ]
            )
            
            # Parse response
            analysis = self._parse_analysis_response(response.content[0].text, analysis_type)
            
            return {
                "success": True,
                "analysis": analysis,
                "raw_response": response.content[0].text,
                "model": self.model,
                "tokens_used": response.usage.total_tokens
            }
            
        except Exception as e:
            logger.error(f"Error analyzing chart with Claude: {str(e)}")
            return {
                "success": False,
                "error": str(e)
            }
    
    def _get_comprehensive_prompt(self) -> str:
        """Get comprehensive analysis prompt"""
        return """
        You are an expert institutional trader analyzing a price chart. Provide a comprehensive analysis including:

        1. MARKET STRUCTURE:
        - Identify higher highs (HH) and higher lows (HL) for uptrends
        - Identify lower highs (LH) and lower lows (LL) for downtrends
        - Mark Break of Structure (BOS) and Change of Character (CHoCH) points
        - Determine current trend direction and strength (0-100%)

        2. SUPPORT & RESISTANCE:
        - Identify key support and resistance levels with strength scores (0-100%)
        - Mark equal highs and equal lows
        - Identify order blocks (bullish/bearish)

        3. LIQUIDITY ANALYSIS:
        - Identify likely stop loss clusters
        - Mark Fair Value Gaps (FVGs)
        - Identify liquidity voids
        - Project sweep targets

        4. PATTERN RECOGNITION:
        - Identify any chart patterns (head & shoulders, triangles, etc.)
        - Mark supply and demand zones

        5. TRADE SETUP (if present):
        - Entry zone
        - Stop loss level
        - Take profit targets
        - Risk-reward ratio
        - Probability score (0-100%)

        Format your response as JSON with this structure:
        {
            "market_structure": {
                "trend": "BULLISH/BEARISH/RANGING",
                "strength": 75,
                "hh_points": [],
                "ll_points": [],
                "bos_points": [],
                "choch_points": []
            },
            "support_resistance": {
                "support_levels": [{"price": 1.2345, "strength": 85}],
                "resistance_levels": [{"price": 1.2456, "strength": 90}],
                "order_blocks": [],
                "equal_highs": [],
                "equal_lows": []
            },
            "liquidity": {
                "stop_clusters": [],
                "fair_value_gaps": [],
                "liquidity_voids": [],
                "sweep_targets": []
            },
            "patterns": [],
            "trade_setup": {
                "direction": "LONG/SHORT",
                "entry_zone": {"high": 1.2350, "low": 1.2330},
                "stop_loss": 1.2300,
                "take_profits": [1.2400, 1.2450, 1.2500],
                "risk_reward": 2.5,
                "probability": 75
            },
            "summary": "Brief summary of analysis"
        }
        """


class OpenAIService:
    """Service for interacting with OpenAI models"""
    
    def __init__(self):
        self.client = openai.OpenAI(api_key=settings.OPENAI_API_KEY)
        self.model = "gpt-4o"
    
    def generate_market_narrative(self, market_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate market narrative and insights
        
        Args:
            market_data: Dictionary containing market data
            
        Returns:
            Dict containing narrative and insights
        """
        try:
            prompt = f"""
            Based on the following market data, provide a comprehensive market narrative:
            
            Symbol: {market_data.get('symbol')}
            Current Price: {market_data.get('price')}
            Daily Change: {market_data.get('change')}%
            Volume: {market_data.get('volume')}
            Key Levels: {market_data.get('key_levels')}
            
            Please analyze:
            1. Current market context and sentiment
            2. Key technical developments
            3. Institutional positioning clues
            4. Potential scenarios and probabilities
            5. Key risk factors
            
            Provide your response in JSON format:
            {{
                "sentiment": "BULLISH/BEARISH/NEUTRAL",
                "confidence": 0-100,
                "narrative": "Comprehensive market narrative",
                "key_drivers": ["driver1", "driver2"],
                "scenarios": [
                    {{
                        "scenario": "Bullish breakout",
                        "probability": 60,
                        "triggers": ["trigger1", "trigger2"],
                        "targets": [1.2500, 1.2600]
                    }}
                ],
                "risks": ["risk1", "risk2"],
                "watchlist": ["key_level", "event"]
            }}
            """
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are an expert market analyst."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                max_tokens=1500
            )
            
            # Parse JSON response
            import json
            result = json.loads(response.choices[0].message.content)
            
            return {
                "success": True,
                "result": result,
                "tokens_used": response.usage.total_tokens
            }
            
        except Exception as e:
            logger.error(f"Error generating market narrative: {str(e)}")
            return {
                "success": False,
                "error": str(e)
            }


class LocalAIService:
    """Service for local AI model inference"""
    
    def __init__(self):
        # Initialize local models (HuggingFace, etc.)
        try:
            from transformers import pipeline
            self.sentiment_pipeline = pipeline(
                "sentiment-analysis",
                model="ProsusAI/finbert"
            )
        except ImportError:
            self.sentiment_pipeline = None
        
        # Cache for model responses
        self.cache = cache
    
    def analyze_sentiment(self, text: str) -> Dict[str, Any]:
        """
        Analyze financial sentiment from text
        
        Args:
            text: Text to analyze
            
        Returns:
            Dict with sentiment analysis
        """
        if not self.sentiment_pipeline:
            return {"error": "Sentiment model not available"}
        
        cache_key = f"sentiment_{hash(text)}"
        cached_result = self.cache.get(cache_key)
        
        if cached_result:
            return cached_result
        
        try:
            result = self.sentiment_pipeline(text)
            sentiment = {
                "label": result[0]['label'],
                "score": result[0]['score'],
                "processed_text": text[:500]  # Store truncated text
            }
            
            # Cache for 1 hour
            self.cache.set(cache_key, sentiment, 3600)
            
            return sentiment
            
        except Exception as e:
            logger.error(f"Error analyzing sentiment: {str(e)}")
            return {"error": str(e)}
```

### **2.4 Trading App (`apps/trading/`)**

```python
# apps/trading/models.py
from django.db import models
import uuid
from decimal import Decimal
from django.core.validators import MinValueValidator, MaxValueValidator

class TradeSetup(models.Model):
    """Identified trade setup"""
    
    DIRECTION_CHOICES = (
        ('LONG', 'Long'),
        ('SHORT', 'Short'),
    )
    
    STATUS_CHOICES = (
        ('IDENTIFIED', 'Identified'),
        ('ACTIVE', 'Active'),
        ('TRIGGERED', 'Triggered'),
        ('CANCELLED', 'Cancelled'),
        ('EXPIRED', 'Expired'),
    )
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey('users.User', on_delete=models.CASCADE, related_name='trade_setups')
    symbol = models.ForeignKey('market_data.Symbol', on_delete=models.CASCADE)
    timeframe = models.CharField(max_length=5)
    
    # Trade parameters
    direction = models.CharField(max_length=5, choices=DIRECTION_CHOICES)
    entry_price = models.DecimalField(max_digits=20, decimal_places=8, null=True, blank=True)
    entry_zone_high = models.DecimalField(max_digits=20, decimal_places=8)
    entry_zone_low = models.DecimalField(max_digits=20, decimal_places=8)
    stop_loss = models.DecimalField(max_digits=20, decimal_places=8)
    take_profit_1 = models.DecimalField(max_digits=20, decimal_places=8)
    take_profit_2 = models.DecimalField(max_digits=20, decimal_places=8, null=True, blank=True)
    take_profit_3 = models.DecimalField(max_digits=20, decimal_places=8, null=True, blank=True)
    
    # Risk management
    risk_percent = models.DecimalField(max_digits=5, decimal_places=2, validators=[MinValueValidator(0.01), MaxValueValidator(10)])
    position_size = models.DecimalField(max_digits=20, decimal_places=8, null=True, blank=True)
    dollar_risk = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    risk_reward_ratio = models.DecimalField(max_digits=5, decimal_places=2)
    
    # Probability scores
    k_score = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    confidence_score = models.DecimalField(max_digits=5, decimal_places=2)
    
    # Confluence factors
    confluence_factors = models.JSONField(default=list)
    
    # Status
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='IDENTIFIED')
    
    # Triggers
    trigger_condition = models.JSONField(default=dict)  # Conditions for auto-trigger
    triggered_at = models.DateTimeField(null=True, blank=True)
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    expires_at = models.DateTimeField()
    
    class Meta:
        indexes = [
            models.Index(fields=['user', 'status', 'created_at']),
            models.Index(fields=['symbol', 'timeframe', 'direction']),
            models.Index(fields=['k_score']),
        ]
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.symbol.symbol} {self.direction} Setup - {self.status}"
    
    @property
    def entry_zone_midpoint(self):
        """Calculate entry zone midpoint"""
        return (self.entry_zone_high + self.entry_zone_low) / Decimal('2')
    
    @property
    def stop_distance(self):
        """Calculate stop distance in pips"""
        if self.entry_price and self.stop_loss:
            return abs(self.entry_price - self.stop_loss) / self.symbol.pip_value
        return Decimal('0')
    
    def calculate_position_size(self, account_balance):
        """Calculate position size based on risk parameters"""
        if not self.entry_price or not self.stop_loss:
            return Decimal('0')
        
        stop_distance = abs(self.entry_price - self.stop_loss)
        if stop_distance == 0:
            return Decimal('0')
        
        # Calculate dollar risk
        self.dollar_risk = account_balance * (self.risk_percent / Decimal('100'))
        
        # Calculate position size
        # Position Size = Dollar Risk / (Stop Distance × Pip Value × Pip Position)
        self.position_size = self.dollar_risk / (
            stop_distance * self.symbol.pip_value * Decimal(str(10 ** self.symbol.pip_position))
        )
        
        return self.position_size


class TradeOrder(models.Model):
    """Trade execution orders"""
    
    ORDER_TYPES = (
        ('MARKET', 'Market'),
        ('LIMIT', 'Limit'),
        ('STOP', 'Stop'),
        ('STOP_LIMIT', 'Stop Limit'),
        ('TRAILING_STOP', 'Trailing Stop'),
    )
    
    SIDE_CHOICES = (
        ('BUY', 'Buy'),
        ('SELL', 'Sell'),
    )
    
    STATUS_CHOICES = (
        ('PENDING', 'Pending'),
        ('SUBMITTED', 'Submitted'),
        ('FILLED', 'Filled'),
        ('PARTIALLY_FILLED', 'Partially Filled'),
        ('CANCELLED', 'Cancelled'),
        ('REJECTED', 'Rejected'),
        ('EXPIRED', 'Expired'),
    )
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey('users.User', on_delete=models.CASCADE, related_name='orders')
    broker_connection = models.ForeignKey('users.BrokerConnection', on_delete=models.PROTECT)
    trade_setup = models.ForeignKey(TradeSetup, on_delete=models.SET_NULL, null=True, blank=True, related_name='orders')
    
    # Order details
    symbol = models.ForeignKey('market_data.Symbol', on_delete=models.PROTECT)
    order_type = models.CharField(max_length=20, choices=ORDER_TYPES)
    side = models.CharField(max_length=5, choices=SIDE_CHOICES)
    
    # Execution parameters
    quantity = models.DecimalField(max_digits=20, decimal_places=8)
    price = models.DecimalField(max_digits=20, decimal_places=8, null=True, blank=True)  # For limit orders
    stop_price = models.DecimalField(max_digits=20, decimal_places=8, null=True, blank=True)  # For stop orders
    limit_price = models.DecimalField(max_digits=20, decimal_places=8, null=True, blank=True)  # For stop-limit
    
    # Time in force
    time_in_force = models.CharField(max_length=20, default='GTC')  # GTC, IOC, FOK, etc.
    expire_time = models.DateTimeField(null=True, blank=True)
    
    # Execution results
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    filled_quantity = models.DecimalField(max_digits=20, decimal_places=8, default=0)
    average_price = models.DecimalField(max_digits=20, decimal_places=8, null=True, blank=True)
    commission = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    slippage = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    
    # Broker references
    broker_order_id = models.CharField(max_length=100, blank=True)
    broker_client_id = models.CharField(max_length=100, blank=True)
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    submitted_at = models.DateTimeField(null=True, blank=True)
    filled_at = models.DateTimeField(null=True, blank=True)
    cancelled_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        indexes = [
            models.Index(fields=['user', 'status', 'created_at']),
            models.Index(fields=['broker_connection', 'broker_order_id']),
            models.Index(fields=['symbol', 'created_at']),
        ]
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.side} {self.order_type} {self.symbol.symbol} - {self.status}"
    
    @property
    def is_open(self):
        """Check if order is still open"""
        return self.status in ['PENDING', 'SUBMITTED', 'PARTIALLY_FILLED']
    
    @property
    def is_filled(self):
        """Check if order is completely filled"""
        return self.status == 'FILLED'
    
    @property
    def remaining_quantity(self):
        """Calculate remaining quantity to fill"""
        return max(self.quantity - self.filled_quantity, 0)
    
    def calculate_slippage(self, execution_price):
        """Calculate slippage from intended price"""
        if self.price and execution_price:
            self.slippage = abs(execution_price - self.price)
            return self.slippage
        return Decimal('0')


class Position(models.Model):
    """Open trading positions"""
    
    STATUS_CHOICES = (
        ('OPEN', 'Open'),
        ('CLOSED', 'Closed'),
        ('LIQUIDATED', 'Liquidated'),
    )
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey('users.User', on_delete=models.CASCADE, related_name='positions')
    broker_connection = models.ForeignKey('users.BrokerConnection', on_delete=models.PROTECT)
    symbol = models.ForeignKey('market_data.Symbol', on_delete=models.PROTECT)
    
    # Position details
    side = models.CharField(max_length=5, choices=TradeOrder.SIDE_CHOICES)
    quantity = models.DecimalField(max_digits=20, decimal_places=8)
    entry_price = models.DecimalField(max_digits=20, decimal_places=8)
    current_price = models.DecimalField(max_digits=20, decimal_places=8, null=True, blank=True)
    
    # Risk management
    stop_loss = models.DecimalField(max_digits=20, decimal_places=8, null=True, blank=True)
    take_profit = models.DecimalField(max_digits=20, decimal_places=8, null=True, blank=True)
    trailing_stop = models.DecimalField(max_digits=20, decimal_places=8, null=True, blank=True)
    
    # P&L
    unrealized_pnl = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    realized_pnl = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    commission_paid = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    
    # Status
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='OPEN')
    
    # Metadata
    opened_at = models.DateTimeField(auto_now_add=True)
    closed_at = models.DateTimeField(null=True, blank=True)
    last_updated = models.DateTimeField(auto_now=True)
    
    class Meta:
        indexes = [
            models.Index(fields=['user', 'status']),
            models.Index(fields=['symbol', 'status']),
            models.Index(fields=['opened_at']),
        ]
        ordering = ['-opened_at']
    
    def __str__(self):
        return f"{self.side} {self.symbol.symbol} {self.quantity} @ {self.entry_price}"
    
    @property
    def is_long(self):
        return self.side == 'BUY'
    
    @property
    def is_short(self):
        return self.side == 'SELL'
    
    @property
    def market_value(self):
        """Calculate current market value"""
        if self.current_price:
            return self.quantity * self.current_price
        return Decimal('0')
    
    @property
    def cost_basis(self):
        """Calculate cost basis"""
        return self.quantity * self.entry_price
    
    @property
    def pnl_percent(self):
        """Calculate P&L percentage"""
        if self.cost_basis > 0:
            return (self.unrealized_pnl / self.cost_basis) * Decimal('100')
        return Decimal('0')
    
    @property
    def risk_amount(self):
        """Calculate risk amount (distance to stop loss)"""
        if self.stop_loss:
            if self.is_long:
                return self.entry_price - self.stop_loss
            else:
                return self.stop_loss - self.entry_price
        return Decimal('0')
    
    def update_pnl(self, current_price):
        """Update unrealized P&L based on current price"""
        self.current_price = current_price
        
        if self.is_long:
            self.unrealized_pnl = (current_price - self.entry_price) * self.quantity
        else:
            self.unrealized_pnl = (self.entry_price - current_price) * self.quantity
        
        # Adjust for commission
        self.unrealized_pnl -= self.commission_paid
        
        return self.unrealized_pnl


class TradeJournal(models.Model):
    """Trade journal for performance tracking"""
    
    OUTCOME_CHOICES = (
        ('WIN', 'Win'),
        ('LOSS', 'Loss'),
        ('BREAKEVEN', 'Breakeven'),
    )
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey('users.User', on_delete=models.CASCADE, related_name='trade_journals')
    position = models.OneToOneField(Position, on_delete=models.CASCADE, related_name='journal')
    
    # Trade details
    setup_quality = models.DecimalField(max_digits=5, decimal_places=2)  # 0-100
    entry_quality = models.DecimalField(max_digits=5, decimal_places=2)  # 0-100
    exit_quality = models.DecimalField(max_digits=5, decimal_places=2)  # 0-100
    
    # Psychology
    emotional_state = models.JSONField(default=dict)  # During trade
    mistakes_made = models.JSONField(default=list)
    lessons_learned = models.JSONField(default=list)
    
    # Statistics
    max_favorable_excursion = models.DecimalField(max_digits=12, decimal_places=2)
    max_adverse_excursion = models.DecimalField(max_digits=12, decimal_places=2)
    time_in_trade = models.DurationField()
    
    # Outcome
    outcome = models.CharField(max_length=20, choices=OUTCOME_CHOICES)
    pnl_percentage = models.DecimalField(max_digits=10, decimal_places=2)
    
    # Screenshots/attachments
    chart_image = models.ImageField(upload_to='trade_journals/', blank=True, null=True)
    notes = models.TextField(blank=True)
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        indexes = [
            models.Index(fields=['user', 'outcome', 'created_at']),
            models.Index(fields=['created_at']),
        ]
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.position.symbol.symbol} Journal - {self.outcome}"
```

---

## **3. API IMPLEMENTATION**

### **3.1 API App Structure**

```python
# apps/api/views.py
from rest_framework import viewsets, mixins, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
import logging

from apps.market_data.models import Symbol, Candlestick
from apps.analysis.models import ChartAnalysis, KScore
from apps.trading.models import TradeSetup, TradeOrder, Position
from .serializers import (
    SymbolSerializer, CandlestickSerializer,
    ChartAnalysisSerializer, KScoreSerializer,
    TradeSetupSerializer, TradeOrderSerializer, PositionSerializer
)
from .filters import CandlestickFilter, TradeSetupFilter
from .permissions import IsOwner, HasAPIAccess
from .throttles import MarketDataThrottle, TradingThrottle

logger = logging.getLogger(__name__)

class SymbolViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for trading symbols"""
    
    queryset = Symbol.objects.filter(is_active=True)
    serializer_class = SymbolSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['asset_class', 'exchange', 'is_tradable']
    
    @action(detail=True, methods=['get'])
    def candles(self, request, pk=None):
        """Get candlesticks for symbol"""
        symbol = self.get_object()
        
        timeframe = request.query_params.get('timeframe', 'H1')
        limit = int(request.query_params.get('limit', 100))
        
        candles = Candlestick.objects.filter(
            symbol=symbol,
            timeframe=timeframe,
            is_complete=True
        ).order_by('-timestamp')[:limit]
        
        serializer = CandlestickSerializer(candles, many=True)
        return Response(serializer.data)


class CandlestickViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for candlestick data"""
    
    queryset = Candlestick.objects.all()
    serializer_class = CandlestickSerializer
    permission_classes = [IsAuthenticated, HasAPIAccess]
    throttle_classes = [MarketDataThrottle]
    filter_backends = [DjangoFilterBackend]
    filterset_class = CandlestickFilter
    
    def get_queryset(self):
        """Filter by user's permissions"""
        queryset = super().get_queryset()
        
        # Apply symbol filtering if provided
        symbol_id = self.request.query_params.get('symbol')
        if symbol_id:
            queryset = queryset.filter(symbol_id=symbol_id)
        
        return queryset


class ChartAnalysisViewSet(viewsets.ModelViewSet):
    """API endpoint for chart analysis"""
    
    queryset = ChartAnalysis.objects.all()
    serializer_class = ChartAnalysisSerializer
    permission_classes = [IsAuthenticated, IsOwner]
    
    def get_queryset(self):
        return ChartAnalysis.objects.filter(user=self.request.user)
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
        
        # Trigger async analysis
        from apps.analysis.tasks import process_chart_analysis
        process_chart_analysis.delay(serializer.instance.id)
    
    @action(detail=True, methods=['post'])
    def retry(self, request, pk=None):
        """Retry failed analysis"""
        analysis = self.get_object()
        
        if analysis.status != 'FAILED':
            return Response(
                {'error': 'Analysis is not in failed state'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        analysis.status = 'PENDING'
        analysis.save()
        
        from apps.analysis.tasks import process_chart_analysis
        process_chart_analysis.delay(analysis.id)
        
        return Response({'message': 'Analysis retry initiated'})


class TradeSetupViewSet(viewsets.ModelViewSet):
    """API endpoint for trade setups"""
    
    queryset = TradeSetup.objects.all()
    serializer_class = TradeSetupSerializer
    permission_classes = [IsAuthenticated, IsOwner]
    filter_backends = [DjangoFilterBackend]
    filterset_class = TradeSetupFilter
    
    def get_queryset(self):
        return TradeSetup.objects.filter(user=self.request.user)
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
        
        # Calculate position size if account balance provided
        account_balance = self.request.data.get('account_balance')
        if account_balance:
            serializer.instance.calculate_position_size(Decimal(account_balance))
            serializer.instance.save()
    
    @action(detail=True, methods=['post'])
    def execute(self, request, pk=None):
        """Execute trade setup"""
        trade_setup = self.get_object()
        
        if trade_setup.status != 'ACTIVE':
            return Response(
                {'error': 'Trade setup is not active'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Check if user has available trades
        if trade_setup.user.remaining_daily_trades <= 0:
            return Response(
                {'error': 'Daily trade limit reached'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Trigger execution
        from apps.trading.tasks import execute_trade_setup
        execute_trade_setup.delay(trade_setup.id)
        
        return Response({'message': 'Trade execution initiated'})


class TradeOrderViewSet(viewsets.ModelViewSet):
    """API endpoint for trade orders"""
    
    queryset = TradeOrder.objects.all()
    serializer_class = TradeOrderSerializer
    permission_classes = [IsAuthenticated, IsOwner]
    throttle_classes = [TradingThrottle]
    
    def get_queryset(self):
        return TradeOrder.objects.filter(user=self.request.user)
    
    @action(detail=True, methods=['post'])
    def cancel(self, request, pk=None):
        """Cancel pending order"""
        order = self.get_object()
        
        if not order.is_open:
            return Response(
                {'error': 'Order is not open for cancellation'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Trigger cancellation
        from apps.trading.tasks import cancel_order
        cancel_order.delay(order.id)
        
        return Response({'message': 'Order cancellation initiated'})


class PositionViewSet(viewsets.ModelViewSet):
    """API endpoint for trading positions"""
    
    queryset = Position.objects.all()
    serializer_class = PositionSerializer
    permission_classes = [IsAuthenticated, IsOwner]
    
    def get_queryset(self):
        return Position.objects.filter(user=self.request.user)
    
    @action(detail=False, methods=['get'])
    def open(self, request):
        """Get open positions"""
        open_positions = self.get_queryset().filter(status='OPEN')
        serializer = self.get_serializer(open_positions, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def close(self, request, pk=None):
        """Close position"""
        position = self.get_object()
        
        if position.status != 'OPEN':
            return Response(
                {'error': 'Position is not open'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Trigger position close
        from apps.trading.tasks import close_position
        close_position.delay(position.id)
        
        return Response({'message': 'Position close initiated'})


class KScoreViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for K-Scores"""
    
    queryset = KScore.objects.all()
    serializer_class = KScoreSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        queryset = super().get_queryset()
        
        # Filter by symbol if provided
        symbol_id = self.request.query_params.get('symbol')
        if symbol_id:
            queryset = queryset.filter(symbol_id=symbol_id)
        
        # Only return recent scores
        queryset = queryset.order_by('-calculated_at')[:100]
        
        return queryset
    
    @action(detail=False, methods=['get'])
    def latest(self, request):
        """Get latest K-Score for each symbol"""
        from django.db.models import Max
        
        # Get latest K-Score for each symbol
        latest_scores = KScore.objects.filter(
            symbol__is_tradable=True
        ).values('symbol').annotate(
            latest_calculated=Max('calculated_at')
        )
        
        # Get the actual score objects
        scores = []
        for item in latest_scores:
            score = KScore.objects.filter(
                symbol_id=item['symbol'],
                calculated_at=item['latest_calculated']
            ).first()
            if score:
                scores.append(score)
        
        serializer = self.get_serializer(scores, many=True)
        return Response(serializer.data)
```

---

## **4. CELERY TASKS & BACKGROUND PROCESSING**

### **4.1 Celery Configuration**

```python
# config/celery.py
import os
from celery import Celery
from django.conf import settings

# Set the default Django settings module
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings.base')

app = Celery('konduit_pro')

# Using a string here means the worker doesn't have to serialize
# the configuration object to child processes.
app.config_from_object('django.conf:settings', namespace='CELERY')

# Load task modules from all registered Django apps
app.autodiscover_tasks(lambda: settings.INSTALLED_APPS)

# Configure beat schedule
app.conf.beat_schedule = {
    # Market data tasks
    'update-market-data': {
        'task': 'apps.market_data.tasks.update_all_market_data',
        'schedule': 60.0,  # Every minute
    },
    'cleanup-old-data': {
        'task': 'apps.market_data.tasks.cleanup_old_data',
        'schedule': 3600.0,  # Every hour
    },
    
    # Analysis tasks
    'calculate-k-scores': {
        'task': 'apps.analysis.tasks.calculate_all_k_scores',
        'schedule': 300.0,  # Every 5 minutes
    },
    'update-market-structure': {
        'task': 'apps.analysis.tasks.update_market_structure',
        'schedule': 900.0,  # Every 15 minutes
    },
    
    # Trading tasks
    'monitor-positions': {
        'task': 'apps.trading.tasks.monitor_all_positions',
        'schedule': 30.0,  # Every 30 seconds
    },
    'check-trade-triggers': {
        'task': 'apps.trading.tasks.check_all_trade_triggers',
        'schedule': 60.0,  # Every minute
    },
    
    # System tasks
    'health-check': {
        'task': 'apps.monitoring.tasks.system_health_check',
        'schedule': 300.0,  # Every 5 minutes
    },
    'backup-database': {
        'task': 'apps.backup.tasks.backup_database',
        'schedule': 86400.0,  # Daily
    },
}

app.conf.timezone = 'UTC'
```

---

## **5. DEPLOYMENT CONFIGURATION**

### **5.1 Docker Configuration**

```dockerfile
# docker/Dockerfile
FROM python:3.11-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV DJANGO_SETTINGS_MODULE=config.settings.production

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    libpq-dev \
    netcat-traditional \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Create and set working directory
WORKDIR /app

# Install Python dependencies
COPY requirements/production.txt .
RUN pip install --no-cache-dir -r production.txt

# Copy project
COPY . .

# Collect static files
RUN python manage.py collectstatic --noinput

# Create non-root user
RUN useradd -m -u 1000 django && chown -R django:django /app
USER django

# Run gunicorn
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "4", "--threads", "2", "config.wsgi:application"]
```

```yaml
# docker-compose.yml
version: '3.8'

services:
  # Django Application
  web:
    build:
      context: .
      dockerfile: docker/Dockerfile
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql://konduit:password@db:5432/konduit_pro
      - REDIS_URL=redis://redis:6379/0
      - DJANGO_SECRET_KEY=${DJANGO_SECRET_KEY}
      - DJANGO_DEBUG=False
    depends_on:
      - db
      - redis
    volumes:
      - static_volume:/app/static
      - media_volume:/app/media
    networks:
      - konduit_network
    restart: unless-stopped

  # Celery Worker
  celery_worker:
    build:
      context: .
      dockerfile: docker/Dockerfile
    command: celery -A config worker --loglevel=info
    environment:
      - DATABASE_URL=postgresql://konduit:password@db:5432/konduit_pro
      - REDIS_URL=redis://redis:6379/0
      - DJANGO_SECRET_KEY=${DJANGO_SECRET_KEY}
    depends_on:
      - db
      - redis
    volumes:
      - static_volume:/app/static
      - media_volume:/app/media
    networks:
      - konduit_network
    restart: unless-stopped

  # Celery Beat
  celery_beat:
    build:
      context: .
      dockerfile: docker/Dockerfile
    command: celery -A config beat --loglevel=info --scheduler django_celery_beat.schedulers:DatabaseScheduler
    environment:
      - DATABASE_URL=postgresql://konduit:password@db:5432/konduit_pro
      - REDIS_URL=redis://redis:6379/0
      - DJANGO_SECRET_KEY=${DJANGO_SECRET_KEY}
    depends_on:
      - db
      - redis
    networks:
      - konduit_network
    restart: unless-stopped

  # PostgreSQL Database
  db:
    image: postgres:15-alpine
    environment:
      - POSTGRES_DB=konduit_pro
      - POSTGRES_USER=konduit
      - POSTGRES_PASSWORD=password
    volumes:
      - postgres_data:/var/lib/postgresql/data
    networks:
      - konduit_network
    restart: unless-stopped

  # Redis Cache
  redis:
    image: redis:7-alpine
    command: redis-server --appendonly yes
    volumes:
      - redis_data:/data
    networks:
      - konduit_network
    restart: unless-stopped

  # TimescaleDB for time-series data
  timescaledb:
    image: timescale/timescaledb:latest-pg15
    environment:
      - POSTGRES_DB=konduit_timeseries
      - POSTGRES_USER=konduit
      - POSTGRES_PASSWORD=password
    volumes:
      - timescaledb_data:/var/lib/postgresql/data
    networks:
      - konduit_network
    restart: unless-stopped

  # Nginx
  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./docker/nginx/nginx.conf:/etc/nginx/nginx.conf
      - ./docker/nginx/ssl:/etc/nginx/ssl
      - static_volume:/app/static
      - media_volume:/app/media
    depends_on:
      - web
    networks:
      - konduit_network
    restart: unless-stopped

volumes:
  postgres_data:
  redis_data:
  timescaledb_data:
  static_volume:
  media_volume:

networks:
  konduit_network:
    driver: bridge
```

---

## **6. AGENT IMPLEMENTATION GUIDELINES**

### **6.1 Development Workflow for AI Agent**

```yaml
# .github/workflows/agent_development.yml
name: AI Agent Development Workflow

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]

jobs:
  code-generation:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.11'
    
    - name: Install dependencies
      run: |
        pip install -r requirements/development.txt
    
    - name: Run Django checks
      run: |
        python manage.py check
        python manage.py makemigrations --check --dry-run
    
    - name: Run tests
      run: |
        python manage.py test
    
    - name: Generate documentation
      run: |
        python -m pydoc -w apps/
    
    - name: Security scan
      run: |
        pip install bandit safety
        bandit -r apps/ -f json -o bandit-report.json
        safety check

  django-app-generation:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v3
    
    - name: Generate new Django app
      run: |
        # Template for new app generation
        ./scripts/generate_app.sh ${{ github.event.inputs.app_name }}
    
    - name: Validate app structure
      run: |
        ./scripts/validate_app_structure.sh

  database-migrations:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v3
    
    - name: Generate migrations
      run: |
        python manage.py makemigrations
        python manage.py makemigrations --name $(date +%Y%m%d_%H%M%S)
    
    - name: Test migrations
      run: |
        python manage.py migrate --check
```

### **6.2 Agent Prompt Templates**

```python
# agent_prompts.py
"""
Prompt templates for AI agent to generate Django code
"""

DJANGO_MODEL_PROMPT = """
You are an expert Django developer. Based on the following requirements, generate a Django model:

REQUIREMENTS:
{requirements}

GUIDELINES:
1. Use UUID as primary key
2. Add appropriate field types and validators
3. Include indexes for common queries
4. Add proper related_name for ForeignKey fields
5. Include helpful properties and methods
6. Add comprehensive Meta class with ordering and indexes
7. Include __str__ method for admin display
8. Consider performance implications of field choices
9. Add appropriate default values
10. Include JSONField for flexible data storage where appropriate

Generate the complete models.py code for this model.
"""

DJANGO_VIEW_PROMPT = """
You are an expert Django developer. Generate a ViewSet for the following model:

MODEL: {model_name}
DESCRIPTION: {model_description}
FIELDS: {model_fields}

REQUIREMENTS:
- Use Django REST Framework ViewSet
- Include appropriate permissions
- Add common actions (list, create, retrieve, update, delete)
- Include custom actions as needed
- Implement proper filtering and pagination
- Add appropriate serializers
- Include error handling and logging
- Add rate limiting for sensitive endpoints
- Include authentication checks

Generate the complete views.py code for this ViewSet.
"""

DJANGO_SERIALIZER_PROMPT = """
You are an expert Django developer. Generate a serializer for the following model:

MODEL: {model_name}
FIELDS: {model_fields}

REQUIREMENTS:
- Use ModelSerializer
- Include all relevant fields
- Add appropriate validators
- Include read-only fields where appropriate
- Add custom validation methods
- Include nested serializers for related models
- Add to_representation and to_internal_value methods if needed
- Include field-level permissions

Generate the complete serializers.py code for this serializer.
"""

DJANGO_MIGRATION_PROMPT = """
You are an expert Django developer. Generate a migration for the following changes:

CHANGES: {changes}
CURRENT_MODELS: {current_models}

REQUIREMENTS:
- Create a new migration file
- Include all necessary operations
- Handle data migrations if needed
- Include reverse operations
- Add appropriate dependencies
- Consider performance of index creation
- Handle default values appropriately

Generate the complete migration code.
"""

DJANGO_TEST_PROMPT = """
You are an expert Django developer. Generate tests for the following component:

COMPONENT: {component_type}
NAME: {component_name}
DESCRIPTION: {component_description}

REQUIREMENTS:
- Create unit tests
- Include integration tests
- Test edge cases
- Mock external dependencies
- Test performance requirements
- Include fixtures if needed
- Test error conditions
- Verify security requirements

Generate the complete test file.
"""
```

---

## **7. DETAILED EPIC & STORY BREAKDOWN**

 This section breaks down the implementation into 6 major Epics with specific user stories, replacing the high-level checklist.

### **7.1 Epic 1: Core Infrastructure & Authentication (Sprint 1-2)**

 **Goal:** Establish foundational Django structure and user management.

- **Story 1.1: Django Project Setup**
  - *AC:* Multi-env settings, Docker config, PostgreSQL/Redis connections, Health checks.
- **Story 1.2: Custom User Model**
  - *AC:* Tiered access (FREE/PRO/INST/ENT), Profile fields, Migration history.
- **Story 1.3: JWT Authentication**
  - *AC:* Login/Register endpoints, Token refresh, Blacklisting, Session tracking.
- **Story 1.4: Multi-Factor Authentication**
  - *AC:* TOTP setup/verify endpoints, Backup codes, Enforcement logic.
- **Story 1.5: Broker Connection System**
  - *AC:* Encrypted credentials storage, Connection testing, OANDA/Binance adapters.
- **Story 1.6: API Key Management**
  - *AC:* Generate/Revoke keys, Scope permissions (READ/TRADE), Rate limiting linkage.
- **Story 1.7: Security Middleware**
  - *AC:* Security headers, IP-based rate limiting, Request logging.

### **7.2 Epic 2: Market Data System (Sprint 3-4)**

 **Goal:** High-performance data ingestion and streaming.

- **Story 2.1: Symbol Management**
  - *AC:* Instrument definitions (Forex/Crypto/Stocks), Trading specs (lot size, tick).
- **Story 2.2: Candlestick Storage (TimescaleDB)**
  - *AC:* Hypertable setup, Auto-partitioning, Compression policies.
- **Story 2.3: Data Feed Integration**
  - *AC:* Connectors for OANDA/Binance/Polygon, Fallback logic.
- **Story 2.4: Real-Time Ingestion**
  - *AC:* Celery tasks for REST polling, WebSocket consumers for streaming.
- **Story 2.5: Market Data APIs**
  - *AC:* OHLCV history endpoint, Latest price endpoint, caching headers.
- **Story 2.6: WebSocket Streaming**
  - *AC:* Pub/Sub channels, Subscription management, Heartbeat logic.

### **7.3 Epic 3: AI Analysis Engine (Sprint 5-6)**

 **Goal:** Automated technical analysis and pattern recognition.

- **Story 3.1: Market Structure Model**
  - *AC:* Swing point detection, Trend classification, Structure storage.
- **Story 3.2: AI Context Integration**
  - *AC:* Claude/GPT prompt templates, Response parsing, Cost tracking.
- **Story 3.3: K-Score Engine**
  - *AC:* Multi-factor scoring algorithm, Logic implementation, Backtest verification.
- **Story 3.4: Liquidity Zone Detection**
  - *AC:* FVG/Order Block algorithms, Zone invalidation logic.
- **Story 3.5: Chart Pattern Recognition**
  - *AC:* Algorithmic detection of H&S/Triangles, Confidence scoring.
- **Story 3.6: Technical Indicators**
  - *AC:* Standard library (RSI/MACD/SMA), Calculation caching.

### **7.4 Epic 4: Trading Execution System (Sprint 7-8)**

 **Goal:** Robust order management and risk control.

- **Story 4.1: Trade Setup Model**
  - *AC:* Pre-trade planning, R:R calculation, Setup expiration.
- **Story 4.2: Order Execution**
  - *AC:* Router to broker adapters, Order types (MKT/LMT/STP), State machine.
- **Story 4.3: Position Tracking**
  - *AC:* Real-time PnL updates, Position reconciliation, Sync tasks.
- **Story 4.4: Risk Management Engine**
  - *AC:* Pre-trade validation rules (Max risk %, Daily loss), Override capability.
- **Story 4.5: Trade Journal**
  - *AC:* Auto-logging of closed trades, Tagging, Performance stats.

### **7.5 Epic 5: API & Dashboard (Sprint 9-10)**

 **Goal:** User-facing interfaces and documentation.

- **Story 5.1: API Documentation**
  - *AC:* Swagger/ReDoc hosted, Auth examples, Error codes.
- **Story 5.2: Admin Dashboard**
  - *AC:* User management, System health monitoring, Manual overrides.
- **Story 5.3: User Dashboard (React)**
  - *AC:* Auth integration, Layout, Responsive design.
- **Story 5.4: Interactive Charts**
  - *AC:* TradingView library integration, Overlaying AI zones.
- **Story 5.5: Trade Execution UI**
  - *AC:* Order form, Risk preview, Confirmation modal.
- **Story 5.6: Notification System**
  - *AC:* Alert preference centers, Email/Push delivery pipelines.

### **7.6 Epic 6: Deployment & Scale (Sprint 11-12)**

 **Goal:** Production hardening and launch.

- **Story 6.1: Docker Production**
  - *AC:* Multi-stage builds, non-root users, size optimization.
- **Story 6.2: SSL & Security**
  - *AC:* Nginx TLS config, WAF rules, Secrets management.
- **Story 6.3: Database Ops**
  - *AC:* Replication setup, PITR Backups, Maintenance windows.
- **Story 6.4: Observability**
  - *AC:* ELK stack, Prometheus metrics, Sentry integration.
- **Story 6.5: CI/CD Pipeline**
  - *AC:* Automated testing, Linting, Security scans, Deploy gates.
- **Story 6.6: Performance Tuning**
  - *AC:* Query optimization, Caching strategy tuning, Load testing.

 ---

## **8. PERFORMANCE OPTIMIZATION**

### **8.1 Database Optimization**

```python
# Database optimizations for high-frequency trading data

# 1. Use database partitioning for time-series data
class PartitionedCandlestick(models.Model):
    class Meta:
        db_table = 'candlesticks'
        indexes = [
            models.Index(fields=['symbol', 'timeframe', 'timestamp']),
        ]
    
    @classmethod
    def create_partition(cls, year, month):
        """Create monthly partitions for performance"""
        from django.db import connection
        
        partition_name = f'candlesticks_{year}_{month:02d}'
        
        with connection.cursor() as cursor:
            cursor.execute(f"""
                CREATE TABLE IF NOT EXISTS {partition_name}
                PARTITION OF candlesticks
                FOR VALUES FROM ('{year}-{month:02d}-01') 
                TO ('{year}-{month:02d}-01'::date + INTERVAL '1 month')
            """)

# 2. Use materialized views for frequent queries
class MaterializedViews:
    """Manage materialized views for performance"""
    
    @staticmethod
    def refresh_daily_summary():
        """Refresh daily summary materialized view"""
        from django.db import connection
        
        with connection.cursor() as cursor:
            cursor.execute("""
                REFRESH MATERIALIZED VIEW CONCURRENTLY daily_market_summary;
            """)
    
    @staticmethod
    def create_ohlc_summary():
        """Create OHLC summary view"""
        from django.db import connection
        
        with connection.cursor() as cursor:
            cursor.execute("""
                CREATE MATERIALIZED VIEW IF NOT EXISTS ohlc_summary AS
                SELECT 
                    symbol_id,
                    timeframe,
                    DATE(timestamp) as date,
                    FIRST_VALUE(open) OVER w as open,
                    MAX(high) OVER w as high,
                    MIN(low) OVER w as low,
                    LAST_VALUE(close) OVER w as close,
                    SUM(volume) OVER w as volume
                FROM market_data_candlestick
                WINDOW w AS (
                    PARTITION BY symbol_id, timeframe, DATE(timestamp)
                    ORDER BY timestamp
                    ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING
                )
                GROUP BY symbol_id, timeframe, DATE(timestamp), timestamp, open, high, low, close, volume;
                
                CREATE INDEX ON ohlc_summary (symbol_id, timeframe, date);
            """)
```

### **8.2 Cache Strategy**

```python
# caching.py
from django.core.cache import caches
from django.core.cache.backends.redis import RedisCache
import json
from functools import wraps

market_cache = caches['market_data']

def cache_market_data(timeout=300):
    """Decorator for caching market data queries"""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            # Generate cache key from function name and arguments
            cache_key = f"{func.__name__}:{hash(str(args) + str(kwargs))}"
            
            # Try to get from cache
            cached_data = market_cache.get(cache_key)
            if cached_data is not None:
                return json.loads(cached_data)
            
            # Execute function and cache result
            result = func(*args, **kwargs)
            market_cache.set(cache_key, json.dumps(result), timeout)
            
            return result
        return wrapper
    return decorator

class MarketDataCache:
    """Cache manager for market data"""
    
    @staticmethod
    def get_candles(symbol, timeframe, limit=100):
        cache_key = f"candles:{symbol}:{timeframe}:{limit}"
        return market_cache.get(cache_key)
    
    @staticmethod
    def set_candles(symbol, timeframe, limit, data, timeout=60):
        cache_key = f"candles:{symbol}:{timeframe}:{limit}"
        market_cache.set(cache_key, data, timeout)
    
    @staticmethod
    def invalidate_symbol(symbol):
        """Invalidate all cache entries for a symbol"""
        pattern = f"*:{symbol}:*"
        market_cache.delete_pattern(pattern)
```

---

## **9. SECURITY IMPLEMENTATION**

### **9.1 Security Middleware**

```python
# core/middleware/security.py
import logging
from django.utils.deprecation import MiddlewareMixin
from django.conf import settings
import time

logger = logging.getLogger(__name__)

class SecurityHeadersMiddleware(MiddlewareMixin):
    """Add security headers to all responses"""
    
    def process_response(self, request, response):
        # Security headers
        response['X-Content-Type-Options'] = 'nosniff'
        response['X-Frame-Options'] = 'DENY'
        response['X-XSS-Protection'] = '1; mode=block'
        response['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains'
        response['Content-Security-Policy'] = "default-src 'self'"
        response['Referrer-Policy'] = 'strict-origin-when-cross-origin'
        
        return response

class APIRateLimitMiddleware(MiddlewareMixin):
    """Rate limiting for API endpoints"""
    
    def process_request(self, request):
        if not request.path.startswith('/api/'):
            return
        
        from django.core.cache import cache
        
        # Get client identifier
        client_ip = self.get_client_ip(request)
        user_id = request.user.id if request.user.is_authenticated else None
        
        if user_id:
            cache_key = f"ratelimit:user:{user_id}"
            limit = 1000  # Requests per minute for authenticated users
        else:
            cache_key = f"ratelimit:ip:{client_ip}"
            limit = 100  # Requests per minute for anonymous
        
        # Check rate limit
        request_count = cache.get(cache_key, 0)
        
        if request_count >= limit:
            logger.warning(f"Rate limit exceeded: {cache_key}")
            from django.http import HttpResponseForbidden
            return HttpResponseForbidden("Rate limit exceeded. Please try again later.")
        
        # Increment counter
        cache.set(cache_key, request_count + 1, 60)
        
        # Add headers
        request.rate_limit_remaining = limit - request_count - 1
    
    def get_client_ip(self, request):
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        return ip

class APIAuthenticationMiddleware(MiddlewareMixin):
    """Handle API key authentication"""
    
    def process_request(self, request):
        # Skip for non-API requests
        if not request.path.startswith('/api/'):
            return
        
        # Check for API key in headers
        api_key = request.headers.get('X-API-Key')
        
        if api_key:
            from apps.users.models import APIKey
            
            try:
                api_key_obj = APIKey.objects.get(key=api_key, is_active=True)
                
                # Check if key has expired
                if api_key_obj.expires_at and api_key_obj.expires_at < timezone.now():
                    from django.http import HttpResponseForbidden
                    return HttpResponseForbidden("API key has expired")
                
                # Attach user to request
                request.user = api_key_obj.user
                request.api_key = api_key_obj
                
                # Update last used
                api_key_obj.last_used = timezone.now()
                api_key_obj.save(update_fields=['last_used'])
                
            except APIKey.DoesNotExist:
                from django.http import HttpResponseForbidden
                return HttpResponseForbidden("Invalid API key")
```

---

## **10. QUALITY ASSURANCE & TESTING PLAN**

### **10.1 Testing Strategy (Pyramid)**

 1. **Unit Tests (70%)**:
     - Scope: Models, Serializers, Utility functions, Service logic.
     - Tool: `pytest`, `factory_boy`.
     - Target: >90% coverage for core business logic.

 2. **Integration Tests (20%)**:
     - Scope: API Endpoints, Celery tasks, Database queries.
     - Tool: `pytest-django`, `Docker`.
     - Mocking: External APIs (Brokers, AI) must be mocked using `vcrpy` or `requests-mock`.

 3. **End-to-End Tests (10%)**:
     - Scope: Critical user flows (Login -> Analyze -> Trade).
     - Tool: `Playwright` or `Selenium`.
     - Environment: Staging database replica.

### **10.2 Definition of Ready (DoR)**

 A user story is ready for development when:

- [ ] User story text is clear and unambiguous.
- [ ] Acceptance Criteria (AC) are defined and testable.
- [ ] UI/UX designs are attached (if applicable).
- [ ] Dependencies are identified and resolved.
- [ ] Estimated logic complexity is understood.

### **10.3 Definition of Done (DoD)**

 A user story is complete when:

- [ ] Code is written and adheres to PEP8/Style Guide.
- [ ] Unit and Integration tests are passing.
- [ ] Code coverage requirements are met.
- [ ] Documentation (Docstrings + Swagger) is updated.
- [ ] Peer code review is completed and approved.
- [ ] QA has verified the feature on Staging.

### **10.4 Quality Gates (CI Pipeline)**

 The pipeline will strictly enforce quality via:

- **Linting**: `black`, `isort`, `flake8` (Fail on error).
- **Security**: `bandit`, `safety` (Fail on high severity).
- **Testing**: `pytest` (Fail on any failure).
- **Coverage**: Fail if new code coverage < 85%.

 ---

## **CONCLUSION**

This Django implementation specification provides a comprehensive guide for building the Konduit Pro Trading Intelligence Platform. The architecture is designed to be:

1. **Modular**: Separated into focused Django apps
2. **Scalable**: Using Celery, Redis, and TimescaleDB
3. **Secure**: With comprehensive security measures
4. **Maintainable**: Following Django best practices
5. **Extensible**: Easy to add new features and integrations

### **Key Implementation Points:**

- Use UUIDs as primary keys for all models
- Implement comprehensive caching with Redis
- Use Celery for all background processing
- Implement WebSockets for real-time updates
- Use Django REST Framework for API endpoints
- Implement comprehensive monitoring and logging
- Follow security best practices throughout

### **Next Steps for Agent:**

1. Start with `apps/users/` models and authentication
2. Implement market data ingestion system
3. Build analysis engine with AI integration
4. Create trading execution system
5. Implement frontend dashboard
6. Set up deployment infrastructure

This specification provides everything needed for an AI agent to generate a professional, production-ready Django trading platform. Each component is modular and follows Django conventions, making it easy to develop, test, and maintain.
