---
stepsCompleted: [1, 2, 3, 4, 5, 6]
inputDocuments:
  - "_bmad-output/planning-artifacts/project_brief.md"
  - "_bmad-output/planning-artifacts/SRS.md"
workflowType: 'architecture'
project_name: 'tradingview'
user_name: 'Dullu Computers'
date: '2026-01-29'
---

# Architecture Decision Document

_This document builds collaboratively through step-by-step discovery. Sections are appended as we work through each architectural decision together._

---

## Project Context Analysis

### Requirements Overview

**Functional Requirements:**

KONDUIT PRO is an AI-powered trading intelligence platform that combines real-time market data analysis with Smart Money Concepts (SMC) detection and automated trade execution. The platform serves four distinct user tiers (FREE, PRO, INSTITUTIONAL, ENTERPRISE) with differentiated capabilities:

**Core Capabilities:**

- Real-time market data ingestion and WebSocket streaming across multiple asset classes (Forex, Crypto, Stocks, Indices, Commodities)
- AI/ML-powered chart analysis using vision models to detect market structures (Order Blocks, Fair Value Gaps, Supply/Demand zones, Break of Structure events)
- K-Score calculation engine for trade quality assessment
- Multi-broker integration (MT5, cTrader, OANDA, Interactive Brokers, Binance, Coinbase, Deribit) with encrypted credential management
- Automated trade execution with risk management and position tracking
- Strategy backtesting engine with historical data replay and Monte Carlo simulations
- Advanced charting with multi-timeframe analysis and technical indicators
- Mobile applications (iOS/Android) for position monitoring and alerts
- Tiered rate limiting and feature access based on subscription level

**Architectural Components (9 Django Apps):**

- `users` - Authentication, authorization, MFA, user tiers, API keys
- `market_data` - Data ingestion, WebSocket streaming, symbol management
- `analysis` - AI/ML integration, market structure detection, K-Score calculations
- `trading` - Order management, position tracking, broker adapters
- `backtesting` - Strategy simulation, performance metrics
- `notifications` - Real-time alerts, email/SMS/push notifications
- `api` - REST API endpoints, rate limiting, API documentation
- `webhooks` - External service integrations, broker event handlers
- `dashboard` - User interface, charting, admin panels

**Non-Functional Requirements:**

**Performance:**

- API response time: <100ms at p95 percentile
- System uptime: 99.95% (approximately 4 hours downtime annually)
- Real-time WebSocket updates with <50ms latency
- Support for 10,000+ concurrent users during peak market hours
- Handle 100,000+ requests per minute during high-volatility events

**Security (Mission-Critical for Financial Platform):**

- Encrypted broker API credentials at rest (Fernet encryption)
- Multi-factor authentication (TOTP + SMS backup)
- JWT-based authentication with 15-minute access token expiry
- Session tracking with device fingerprinting and GeoIP analysis
- Rate limiting: 1,000 req/min (authenticated), 100 req/min (anonymous)
- API key management with granular permissions and rotation
- Comprehensive audit logging for all trade executions and financial operations
- OWASP compliance and regular penetration testing
- Web Application Firewall (WAF) and DDoS protection

**Scalability:**

- Horizontal scaling via Kubernetes with auto-scaling policies
- Multi-database architecture (PostgreSQL for transactional, InfluxDB for time-series)
- Redis cluster for distributed caching and WebSocket pub/sub
- Apache Kafka for event sourcing and trade execution workflows
- Stateless application design for seamless pod scaling
- CDN integration for static asset delivery

**Reliability:**

- Circuit breakers for broker API integrations with fallback strategies
- Blue-green deployments with canary releases (5% → 25% → 50% → 100%)
- Automated rollback on failure detection (<60 seconds)
- Database backups with point-in-time recovery
- Geo-redundancy considerations for ENTERPRISE tier
- Health checks and automated pod restarts
- Kill switch architecture to halt all trading in emergency scenarios

**Compliance & Audit:**

- Immutable audit trail for all trade decisions and user actions
- Financial data retention policies (7 years for trades)
- GDPR considerations for user data privacy
- Regulatory reporting capabilities for institutional clients

---

### Scale & Complexity

**Project Complexity:** **Enterprise-Level**

This is a sophisticated distributed system combining multiple complex domains:

- **Real-time data processing** at scale (market data streaming)
- **AI/ML integration** with dual LLM providers (Claude + GPT-4)
- **Financial transaction processing** with ACID guarantees
- **Multi-broker connectivity** with varying protocols and rate limits
- **Multi-tenancy** with resource isolation across user tiers
- **Mobile synchronization** across web and native platforms

**Complexity Indicators:**

- ✅ Real-time features: WebSocket connections, live market data, instant trade execution
- ✅ Multi-tenancy: 4 user tiers with differentiated capabilities and billing
- ✅ Regulatory compliance: Financial data handling, audit requirements
- ✅ High integration complexity: 7+ broker APIs, 2 AI providers, payment gateways
- ✅ Mission-critical operations: Real-money trade execution with zero-error tolerance
- ✅ High data volume: Multi-terabyte time-series database with 90-day retention

**Scale Assessment:**

- **Primary domain:** Full-stack fintech platform (Django backend, React frontend, Flutter mobile)
- **Target scale:** 10,000+ concurrent users, 100,000+ requests/minute during peak
- **Data volume:** Multi-terabyte time-series database with 90-day retention
- **Estimated architectural components:** 9 Django apps + 6 infrastructure services

**Development Timeline:** 12 months across 4 phases

- **Phase 1 (Months 1-3):** Foundation - Infrastructure, authentication, market data ingestion
- **Phase 2 (Months 4-6):** Core Features - Trading execution, AI integration, advanced charting
- **Phase 3 (Months 7-9):** Advanced Features - Mobile apps, backtesting, institutional tools
- **Phase 4 (Months 10-12):** Polish & Launch - Performance optimization, security audit, beta program

**Team Size:** 15 engineers

**Budget:** $5,000,000 total project cost

- **Monthly OpEx (at scale):** ~$25K-30K (infrastructure $8-12K, AI APIs $10-15K, services $2-3K)

---

### Technical Constraints & Dependencies

**Technology Stack Decisions:**

**Backend Stack:**

- **Language:** Python 3.11+
- **Framework:** Django 4.2+ (LTS) with Django REST Framework 3.14+
- **WebSockets:** Django Channels 4.x with Redis channel layer
- **Async Processing:** Celery 5.3+ with Redis broker
- **Message Queue:** Apache Kafka 3.x for trade event sourcing
- **API Gateway:** Kong or AWS API Gateway

**Database Stack:**

- **Primary:** PostgreSQL 15+ with TimescaleDB extension
- **Time-Series:** InfluxDB 2.x
- **Cache:** Redis 7+ (cluster mode)
- **Search:** Elasticsearch 8.x

**AI/ML Stack:**

- **Primary Vision:** Claude 3.5 Sonnet (chart analysis)
- **Secondary NLP:** GPT-4 Turbo (strategy explanations)
- **Local Models:** TensorFlow 2.x or PyTorch (pre-filtering)
- **Orchestration:** LangChain for prompt management

**Frontend Stack:**

- **Web:** React 18+ with TypeScript, TradingView Lightweight Charts
- **Mobile:** Flutter 3.x (iOS/Android parallel development)

**Infrastructure:**

- **Cloud:** AWS (EKS, RDS, ElastiCache, MSK, S3, CloudFront)
- **Containerization:** Docker + Kubernetes
- **Monitoring:** Prometheus, Grafana, ELK Stack, Sentry, Jaeger
- **Security:** AWS WAF, Cloudflare, AWS Secrets Manager

**External Dependencies:**

- 7 Broker APIs (MT5, cTrader, OANDA, IBKR, Binance, Coinbase, Deribit)
- 2 AI providers (Claude, GPT-4) - estimated $10K-15K/month
- Market data providers
- Twilio (SMS), payment gateway, Firebase (push notifications)

---

### Cross-Cutting Concerns Identified

#### 1. Authentication & Authorization

- Multi-factor authentication (TOTP + SMS)
- JWT with 15min access tokens and refresh tokens
- API key management for programmatic access
- Tier-based feature gating and rate limiting

#### 2. Real-Time Communication

- WebSocket connection management with auto-reconnection
- Redis Pub/Sub for multi-pod distribution
- Heartbeat mechanism (30s intervals)
- Sticky sessions for WebSocket pods

#### 3. Data Encryption & Security

- Broker credentials encrypted at rest (Fernet)
- AWS Secrets Manager for key management
- TLS 1.3 for data in transit
- Field-level encryption for sensitive data

#### 4. Caching Strategy

- Multi-layer caching (Redis + CDN)
- AI result caching with TTL (1min-1hr based on timeframe)
- Query result caching for analytics
- Cache invalidation on trade execution

#### 5. Async Processing & Task Queues

- Celery for background tasks
- Kafka for event-driven architecture
- Priority queues (critical: trades, normal: analysis, low: email)
- Dead letter queues for failed tasks

#### 6. API Rate Limiting & Throttling

- Token bucket algorithm in Redis
- Per-user, per-tier, per-endpoint limits
- Graceful degradation with cached results
- Burst allowance for legitimate spikes

#### 7. Monitoring & Observability

- Prometheus + Grafana for metrics
- ELK Stack for centralized logging
- Jaeger for distributed tracing
- Sentry for error tracking
- Custom alerts via PagerDuty

#### 8. Error Handling & Resilience

- Circuit breakers for external APIs
- Retry with exponential backoff
- Fallback strategies
- Transaction rollback on failures
- Kill switch for emergency trading halt

#### 9. Testing & Quality Assurance

- 90% test coverage for trading/analysis apps
- Contract testing for broker APIs
- Chaos engineering in staging
- Shadow mode testing with historical data
- Load testing (15K users = 150% capacity)

#### 10. Deployment & CI/CD

- Blue-green deployments
- Canary releases (5% → 25% → 50% → 100%)
- Automated rollback (<60 seconds)
- Database migrations separate from deployments
- Feature flags for gradual rollout

#### 11. Multi-Tenancy & Resource Isolation

- Tier-based resource quotas
- User data isolation (row-level security)
- Separate Celery queues per tier
- Cost tracking per user for AI usage

#### 12. Data Consistency & Integrity

- ACID transactions for trade execution
- Event sourcing via Kafka for audit reconstruction
- Idempotency keys for orders
- Optimistic locking for concurrent updates

#### 13. Compliance & Audit

- Immutable audit log for financial operations
- 7-year data retention for trades
- GDPR-compliant data handling
- Regulatory reporting exports
- Access logs for security forensics

---

**This analysis establishes the foundation for architectural decisions. The platform complexity requires enterprise-grade patterns across all layers, with particular emphasis on reliability, security, and performance given the real-money trading use case.**

---

## Project Foundation Evaluation

### Primary Technology Domain

**Full-stack fintech platform** with three distinct components:

- **Backend:** Django-based REST API + WebSocket platform
- **Web Frontend:** React with TypeScript (SPA)
- **Mobile:** Flutter (iOS/Android parallel development)

### Foundation Approach

Unlike typical greenfield projects using starter templates (create-next-app, create-vite, etc.), KONDUIT PRO requires a **custom Django project structure** due to unique fintech requirements not addressed by standard starters:

**Why Custom Foundation:**

1. **Multi-Database Architecture:** PostgreSQL + InfluxDB + Redis + Kafka integration
2. **Financial Compliance:** Audit logging, encryption, regulatory requirements
3. **Multi-Broker Integration:** 7 broker APIs with adapter pattern
4. **Dual AI Provider:** Claude vision API + GPT-4 NLP integration
5. **Real-Time Trading:** WebSocket + event sourcing for financial transactions
6. **Security Requirements:** MFA, encrypted credentials, rate limiting, kill switch

The SRS already defines a production-ready Django structure with 9 modular apps, comprehensive middleware, and infrastructure integration.

### Initialization Commands

**Backend (Django):**

```bash
# Create Django project with custom structure
django-admin startproject konduit_pro .
cd konduit_pro

# Create modular apps
python manage.py startapp users
python manage.py startapp market_data
python manage.py startapp analysis
python manage.py startapp trading
python manage.py startapp backtesting
python manage.py startapp notifications
python manage.py startapp api
python manage.py startapp webhooks
python manage.py startapp dashboard

# Install dependencies
pip install -r requirements.txt

# Initialize databases
python manage.py migrate
python manage.py createsuperuser
```

**Frontend (React + Vite):**

```bash
# Create React TypeScript project with Vite
npm create vite@latest konduit-web -- --template react-ts
cd konduit-web
npm install

# Install core dependencies
npm install @mui/material @emotion/react @emotion/styled
npm install lightweight-charts socket.io-client
npm install react-router-dom zustand axios
npm install @tanstack/react-query
```

**Mobile (Flutter):**

```bash
# Create Flutter project
flutter create konduit_mobile
cd konduit_mobile

# Add dependencies (edit pubspec.yaml)
flutter pub add riverpod fl_chart dio
flutter pub add web_socket_channel firebase_messaging
flutter pub add flutter_secure_storage local_auth
```

### Architectural Decisions Established by Foundation

#### Language & Runtime

- **Python 3.11+** for backend (async/await, performance improvements, type hints)
- **TypeScript 5.x** for React frontend (type safety for financial data, enhanced DX)
- **Dart 3.x** for Flutter mobile (null safety, pattern matching)

#### Project Organization

- **Django Apps as Bounded Contexts:** Each app represents a distinct domain (users, trading, market data)
- **Split Settings Pattern:** Separate configurations for development, production, testing
- **Separation of Concerns:** Core utilities, app-specific code, infrastructure layers
- **Shared Libraries:** Common serializers, validators, mixins, middleware

#### Database Architecture

- **Multi-Database Router:** Route queries to PostgreSQL (transactional) vs InfluxDB (time-series)
- **TimescaleDB Extension:** Optimize time-based queries in PostgreSQL
- **Database-Per-App Schema:** Isolate data by domain (apps.users, apps.trading, apps.market_data)
- **Connection Pooling:** PgBouncer for PostgreSQL, connection limits per service

#### API Layer

- **Django REST Framework:** ViewSets with serializers for CRUD operations
- **API Versioning:** `/api/v1/` namespace from day one for backward compatibility
- **OpenAPI Documentation:** drf-yasg for auto-generated API docs
- **Content Negotiation:** Support JSON (default) and MessagePack for performance

#### Real-Time Communication

- **Django Channels:** WebSocket support via ASGI
- **Redis Channel Layer:** Distribute messages across multiple WebSocket pods
- **Consumer-Based Routing:** Separate WebSocket consumers for market data, notifications, trades
- **Protocol Buffers:** Consider for high-frequency market data streaming

#### Async Processing

- **Celery with Multiple Queues:**
  - `critical`: Trade execution, order management (priority)
  - `normal`: AI analysis, backtesting, data ingestion
  - `low`: Email notifications, report generation
- **Dedicated Workers:** Separate Celery workers per queue type
- **Task Result Backend:** Store results in Django database with TTL
- **Beat Scheduler:** Periodic tasks (market data sync, cleanup jobs)

#### Security Patterns

- **Custom Authentication:** JWT access tokens (15min) + refresh tokens (7 days)
- **MFA Middleware:** TOTP verification for sensitive operations
- **Encrypted Model Fields:** Django-encrypted-fields for broker credentials
- **Rate Limiting:** Token bucket algorithm in Redis, per-user and per-tier
- **CORS Configuration:** Whitelist frontend domains, credentials support

#### Testing Infrastructure

- **pytest + pytest-django:** Unit and integration testing
- **Factory Boy:** Test data factories for models
- **Faker:** Generate realistic test data (trades, users, market data)
- **pytest-cov:** Code coverage reporting (90% target for trading/analysis apps)
- **Separate Test Database:** Isolated test DB with in-memory option for speed

#### Development Experience

- **Docker Compose:** Multi-service local environment
  - PostgreSQL, Redis, InfluxDB, Kafka, Celery workers, Django dev server
- **Hot Reloading:** Django auto-reload on file changes
- **Celery Auto-Reload:** celery with `--reload` flag in development
- **Environment Variables:** python-decouple for `.env` file management
- **Debug Toolbar:** django-debug-toolbar for query profiling

#### Build & Deployment

- **Multi-Stage Dockerfile:** Builder stage (compile deps) + runtime stage (minimal image)
- **Docker Compose:** Development orchestration
- **Kubernetes Manifests:** Production deployment (AWS EKS)
  - Deployments for API, WebSocket, Celery workers
  - Services, Ingress, ConfigMaps, Secrets
  - HPA (Horizontal Pod Autoscaler) for auto-scaling
- **Blue-Green Strategy:** Zero-downtime deployments with health checks

---

**Note:** Project initialization is the first implementation task. Setup includes:

1. Django project skeleton with split settings
2. All 9 apps with initial models and migrations
3. Docker Compose environment (PostgreSQL, Redis, InfluxDB, Kafka, Celery)
4. CI/CD pipeline foundation (GitHub Actions)
5. Test framework configuration
6. Documentation structure (README, API docs, deployment guide)

---

## Core Architectural Decisions

### Decision Framework

The comprehensive analysis in previous sections has established the majority of critical architectural decisions. This section documents the decision-making approach for remaining implementation-specific conventions.

### Decision Priority Analysis

**Critical Decisions (Already Made - Block Implementation Without These):**

- ✅ Technology stack (Django, PostgreSQL, InfluxDB, Redis, Kafka, React, Flutter)
- ✅ Multi-database architecture and routing strategy
- ✅ Authentication system (JWT + MFA)
- ✅ Real-time communication (Django Channels + WebSocket)
- ✅ Async processing (Celery with priority queues)
- ✅ AI/ML providers (Claude 3.5 Sonnet + GPT-4 Turbo)
- ✅ Infrastructure platform (AWS with EKS, RDS, ElastiCache, MSK)
- ✅ Security patterns (encryption, rate limiting, audit logging)
- ✅ Monitoring and observability (Prometheus, Grafana, ELK, Sentry, Jaeger)
- ✅ CI/CD strategy (GitHub Actions, blue-green deployments, canary releases)

**Important Decisions (Shape Architecture - Follow Best Practices):**

- 📋 API design standards → **Django REST Framework conventions**
- 📋 Database modeling patterns → **Django ORM best practices**
- 📋 WebSocket protocol design → **Channels consumer patterns**
- 📋 Testing standards → **pytest-django conventions**
- 📋 Code organization → **Django app-based modularity**

**Deferred Decisions (Post-MVP):**

- ⏸️ GraphQL API layer (REST-first approach, GraphQL if needed later)
- ⏸️ Microservices extraction (modular monolith first, extract when needed)
- ⏸️ Multi-region deployment (single region initially, expand based on demand)
- ⏸️ Advanced caching strategies (Redis initially, evaluate CDN edge caching for market data)

---

### Implementation Convention Guidelines

Rather than prescribing every implementation detail, development will follow established **Django and Django REST Framework best practices** as documented in official guides and community standards. This approach:

1. **Leverages proven patterns** from mature frameworks
2. **Reduces decision fatigue** for implementation teams
3. **Ensures consistency** through framework conventions
4. **Simplifies onboarding** (standard Django knowledge applies)
5. **Benefits from community** (extensive documentation and examples)

#### API Design Standards

**Approach:** Follow **Django REST Framework conventions**

- **Endpoint naming:** Plural resources (`/api/v1/users/`, `/api/v1/trades/`)
- **HTTP methods:** Standard REST semantics (GET, POST, PUT, PATCH, DELETE)
- **Versioning:** URL-based (`/api/v1/`, `/api/v2/`)
- **Pagination:** DRF `PageNumberPagination` (default 50 items)
- **Filtering:** django-filter for query parameters
- **Ordering:** `?ordering=created_at` parameter
- **Error responses:** DRF standard format with `detail` field
- **Status codes:** HTTP standards (200, 201, 400, 401, 403, 404, 500)

**Reference:** [Django REST Framework Best Practices](https://www.django-rest-framework.org/api-guide/)

#### Database Modeling Conventions

**Approach:** Follow **Django ORM best practices**

- **Model naming:** Singular, PascalCase (`User`, `Trade`, `MarketData`)
- **Field naming:** snake_case (`created_at`, `account_balance`)
- **Foreign keys:** Explicit `related_name` on all ForeignKey fields
- **Choices:** Use Django 3.0+ `TextChoices` or `IntegerChoices`
- **Timestamps:** `created_at`, `updated_at` on all models (use `auto_now_add`, `auto_now`)
- **UUIDs:** Use UUIDField for primary keys where needed (`id = models.UUIDField(primary_key=True, default=uuid.uuid4)`)
- **Indexes:** Add database indexes for frequently queried fields
- **Meta options:** Specify `ordering`, `verbose_name`, `verbose_name_plural`

**Reference:** [Django Model Best Practices](https://docs.djangoproject.com/en/stable/topics/db/models/)

#### WebSocket Protocol Design

**Approach:** Follow **Django Channels patterns**

- **Channel naming:** Hierarchical with periods (`market_data.eurusd`, `trades.user.{user_id}`)
- **Message format:** JSON with `type` field for routing (`{"type": "market.tick", "data": {...}}`)
- **Authentication:** Token in query string or first message (`?token=jwt_token`)
- **Consumer routing:** Separate consumers for different domains (`MarketDataConsumer`, `TradeConsumer`)
- **Reconnection:** Client implements exponential backoff (1s, 2s, 4s, 8s, max 30s)
- **Heartbeat:** Server sends ping every 30s, client responds with pong

**Reference:** [Django Channels Documentation](https://channels.readthedocs.io/)

#### AI/ML Integration Patterns

**Approach:** Service layer with caching

- **Prompt management:** Store templates in Python constants or database for versioning
- **Result caching:** Redis with TTL based on timeframe (1min chart = 1min cache, 1D chart = 1hr cache)
- **Error handling:** Circuit breaker pattern (pybreaker library) with fallback to cached results
- **Cost tracking:** Log all API calls with user_id, prompt_tokens, completion_tokens to database
- **Rate limiting:** Per-tier limits enforced at service layer before API call
- **Async processing:** Long-running analysis via Celery, real-time analysis direct API call

**Pattern Example:**

```python
class AIAnalysisService:
    def analyze_chart(self, chart_image, timeframe):
        cache_key = f"chart_analysis:{hash(chart_image)}:{timeframe}"
        cached = cache.get(cache_key)
        if cached:
            return cached
        
        result = self._call_claude_api(chart_image)
        cache.set(cache_key, result, ttl=self._get_ttl(timeframe))
        self._track_cost(result.usage)
        return result
```

#### Testing Standards

**Approach:** QA Engineering First (Test Pyramid)

 1. **Unit Testing (pytest-django + factory_boy)**
    - **Isolation:** Use `SimpleTestCase` for strict unit tests (no DB).
    - **Data Generation:** Usage of `Factory Boy` is mandatory for models.
    - **Coverage Barrier:** CI pipeline fails if coverage < 85%.

 2. **Integration Testing (Component Level)**
    - **API Contracts:** Validate schema compliance against OpenAPI specs.
    - **Database Transactions:** Use `TestCase` to rollback transactions after each test.
    - **Celery Tasks:** Run tasks synchronously in tests (`CELERY_TASK_ALWAYS_EAGER = True`).

 3. **External Dependencies (Mocking Strategy)**
    - **Broker APIs:** Use `vcrpy` to record real interactions once, then replay.
    - **AI/LLM Services:** Mock service calls with deterministic JSON to test parsers.

 **Test Execution Standard:**

 ```bash
 # Unit & Integration tests (Fast)
 pytest apps/
 
 # Coverage report (Required for CI)
 pytest --cov=apps --cov-report=html --cov-fail-under=85
 
 # Load tests (Staging only)
 locust -f tests/load/api_load_test.py
 ```

---

### Decision Impact Analysis

**Implementation Sequence:**

Following the Django application development lifecycle:

1. **Phase 1 - Foundation:**
   - Project initialization (Django skeleton, Docker Compose)
   - Database models (users, broker connections, API keys)
   - Authentication system (JWT, MFA)
   - Base API endpoints (user registration, login)

2. **Phase 2 - Core Features:**
   - Market data ingestion (WebSocket consumers, InfluxDB writers)
   - AI/ML integration (Claude vision API, caching layer)
   - Trading module (order management, broker adapters)
   - Real-time WebSocket feeds (market data streaming)

3. **Phase 3 - Advanced Features:**
   - Backtesting engine (strategy simulation)
   - Mobile API endpoints (optimized for Flutter)
   - Notification system (email, SMS, push)
   - Analytics and reporting

4. **Phase 4 - Polish:**
   - Performance optimization (query optimization, caching)
   - Security audit fixes
   - Load testing and auto-scaling tuning
   - Production deployment and monitoring

**Cross-Component Dependencies:**

- **Authentication** → Required by all protected API endpoints
- **Market Data** → Required by Analysis, Trading, Backtesting modules
- **AI/ML Service** → Depends on Market Data for chart generation
- **Trading Module** → Depends on Broker Adapters, Market Data, Risk Management
- **WebSocket** → Depends on Redis for channel layer, Market Data for streaming
- **Celery Workers** → Depend on all modules for async task processing

**Convention Adherence:**

All implementation teams and AI agents developing this platform MUST:

1. Follow Django coding style (PEP 8, Django style guide)
2. Use Django REST Framework patterns for all APIs
3. Implement comprehensive tests before marking features complete
4. Document all deviations from standard conventions with rationale
5. Use type hints (Python 3.11+ typing) for better IDE support and AI agent code generation
6. Reference official Django/DRF documentation when uncertain

---

**This decision framework establishes a "convention over configuration" approach, leveraging Django's mature ecosystem while maintaining flexibility for fintech-specific requirements. Implementation details will follow established patterns unless specific business logic requires deviation.**

---

## Implementation Patterns & Consistency Rules

### Purpose

This section defines implementation patterns and consistency rules to ensure multiple AI agents write compatible, consistent code that integrates seamlessly. While the Core Architectural Decisions established technology choices, this section focuses on **how** agents should implement to prevent conflicts.

### Critical Conflict Points for AI Agency

The following areas are where different AI agents could make incompatible choices without explicit guidance:

#### 1. Naming Conventions Across Contexts

**Conflict:** Django uses snake_case for Python, but JavaScript/TypeScript use camelCase

**Pattern:**

- **Python/Django:** snake_case for all variables, functions, fields (`user_id`, `get_user_data`, `created_at`)
- **JavaScript/TypeScript:** camelCase for variables/functions (`userId`, `getUserData`, `createdAt`)
- **Database fields:** snake_case always (`user_id`, `account_balance`)
- **API JSON:** snake_case for consistency with Django serializers (DRF default)
- **CSS/HTML:** kebab-case for classes (`user-card`, `trade-summary`)

**Example:**

```python
# Python/Django Model
class Trade(models.Model):
    user_id = models.ForeignKey(User, related_name='trades')
    created_at = models.DateTimeField(auto_now_add=True)

# DRF Serializer (snake_case JSON)
{
    "user_id": 123,
    "created_at": "2026-01-29T12:00:00Z"
}

// TypeScript Frontend (parse to camelCase)
interface Trade {
    userId: number;
    createdAt: string;
}
```

#### 2. File Organization & Import Paths

**Conflict:** Where to place utilities, services, helpers, validators

**Pattern:**

- **App-specific code:** Within each Django app (`apps/users/services.py`, `apps/trading/validators.py`)
- **Shared utilities:** `apps/core/utils/` (date utils, string helpers, math functions)
- **Shared services:** `apps/core/services/` (email service, SMS service, logging service)
- **Shared middleware:** `apps/core/middleware/` (authentication, rate limiting, logging)
- **Tests:** `apps/<app_name>/tests/` directory structure
- **Imports:** Use absolute imports for cross-app (`from apps.users.models import User`)

**Structure:**

```
apps/
├── core/
│   ├── utils/
│   │   ├── date_utils.py
│   │   ├── validators.py
│   │   └── formatters.py
│   ├── services/
│   │   ├── email_service.py
│   │   └── notification_service.py
│   └── middleware/
│       └── rate_limit.py
├── users/
│   ├── models.py
│   ├── views.py
│   ├── serializers.py
│   ├── services.py          # User-specific business logic
│   └── tests/
│       ├── test_models.py
│       └── test_views.py
```

#### 3. API Response Formatting

**Conflict:** Wrapper objects vs direct responses, error format variations

**Pattern:**

- **Success responses:** Direct data (DRF default), no wrapper
- **Paginated responses:** DRF PageNumberPagination format
- **Error responses:** DRF standard `{"detail": "error message"}` format
- **Validation errors:** DRF field-level error format
- **HTTP status codes:** Standard REST semantics (200, 201, 400, 401, 403, 404, 500)

**Examples:**

```json
// Success (list)
[
    {"id": 1, "symbol": "EURUSD"},
    {"id": 2, "symbol": "GBPUSD"}
]

// Success (single object)
{
    "id": 1,
    "symbol": "EURUSD",
    "bid": 1.0850
}

// Paginated
{
    "count": 100,
    "next": "http://api/v1/trades/?page=2",
    "previous": null,
    "results": [...]
}

// Error (general)
{
    "detail": "Authentication credentials were not provided."
}

// Error (validation)
{
    "email": ["This field is required."],
    "password": ["Password must be at least 8 characters."]
}
```

#### 4. Event/Signal Naming & Structure

**Conflict:** Different naming conventions for Django signals and Celery tasks

**Pattern:**

- **Django signals:** Use built-in signals where possible (`post_save`, `pre_delete`)
- **Custom signals:** Verb-noun format (`trade_executed`, `order_filled`, `user_verified`)
- **Celery tasks:** App prefix + action (`trading.execute_order`, `analysis.generate_report`)
- **WebSocket events:** Hierarchical with periods (`market_data.tick`, `trades.update`)

**Examples:**

```python
# Django signal
from django.dispatch import Signal
trade_executed = Signal()  # Use as: trade_executed.send(sender=Trade, instance=trade)

# Celery task
@shared_task(name='trading.execute_order')
def execute_order(order_id):
    pass

# WebSocket message
{
    "type": "market_data.tick",
    "data": {"symbol": "EURUSD", "bid": 1.0850}
}
```

#### 5. Import Organization

**Conflict:** Absolute vs relative imports, import ordering

**Pattern:**

- **Use absolute imports** for cross-app imports (`from apps.users.models import User`)
- **Use relative imports** for intra-app imports (`from .models import User` within users app)
- **Import order:** Standard library → Django → Third-party → Local apps
- **Use isort** for automatic import sorting with Django profile

**Example:**

```python
# Standard library
import uuid
from datetime import datetime

# Django
from django.db import models
from django.contrib.auth.models import AbstractUser

# Third-party
from rest_framework import serializers
from celery import shared_task

# Local apps (absolute)
from apps.core.utils.validators import validate_phone
from apps.trading.models import Order

# Intra-app (relative, if within users app)
from .models import User
```

---

### Enforcement Guidelines

**All AI Agents implementing this platform MUST:**

1. **Follow PEP 8 and Django coding style** - Use black formatter, flake8 linter
2. **Use explicit `related_name` on all ForeignKey/ManyToMany fields** - Prevents reverse relation conflicts
3. **Implement tests before marking features complete:**
   - 90% coverage for `trading` and `analysis` apps
   - 85% coverage for other apps
   - All tests passing before pull request
4. **Document deviations from conventions** - Inline comments explaining why
5. **Use type hints for all function signatures** - Python 3.11+ typing for IDE support
6. **Reference official documentation** - Django/DRF docs when uncertain

**Pattern Verification:**

**Pre-commit Hooks (Automatic):**

```bash
# .pre-commit-config.yaml
- black (code formatting)
- flake8 (linting)
- isort (import sorting)
- mypy (type checking)
```

**CI Pipeline Checks:**

```yaml
# GitHub Actions checks before merge
- Linting (flake8, mypy)
- Test coverage (pytest --cov, minimum thresholds)
- Security scan (bandit)
- Dependency audit (safety)
```

**Code Review Checklist:**

- [ ] Follows naming conventions (snake_case Python, camelCase JS)
- [ ] Imports properly organized (absolute/relative, isort)
- [ ] Tests included with adequate coverage
- [ ] API responses follow DRF standard format
- [ ] Type hints present on function signatures
- [ ] Documentation updated (docstrings, README)

---

### Good Examples vs Anti-Patterns

**✅ GOOD - Consistent naming:**

```python
# Model
class BrokerConnection(models.Model):
    user = models.ForeignKey(User, related_name='broker_connections')
    created_at = models.DateTimeField(auto_now_add=True)

# Serializer
class BrokerConnectionSerializer(serializers.ModelSerializer):
    class Meta:
        model = BrokerConnection
        fields = ['id', 'user', 'broker', 'created_at']

# API returns snake_case JSON
{
    "id": 1,
    "user": 123,
    "broker": "OANDA",
    "created_at": "2026-01-29T12:00:00Z"
}
```

**❌ BAD - Inconsistent naming:**

```python
# Model (BAD - missing related_name, using camelCase)
class BrokerConnection(models.Model):
    user = models.ForeignKey(User)  # No related_name!
    createdAt = models.DateTimeField()  # camelCase in Python!

# API returns mixed case (BAD)
{
    "id": 1,
    "userId": 123,  # camelCase
    "broker": "OANDA",
    "created_at": "2026-01-29T12:00:00Z"  # snake_case
}
```

**✅ GOOD - Proper imports:**

```python
# Standard library
from datetime import datetime
from typing import Optional

# Django
from django.db import models

# Third-party
from rest_framework import serializers

# Cross-app (absolute)
from apps.users.models import User

# Intra-app (relative)
from .services import TradeExecutionService
```

**❌ BAD - Inconsistent imports:**

```python
# Mixed absolute/relative without logic (BAD)
from apps.trading.models import Order
from .models import Trade  # Should be consistent
import apps.users.models  # Should use 'from ... import'

# Standard library not at top (BAD)
from rest_framework import serializers
import datetime  # Should be first
```

**✅ GOOD - Test organization:**

```
apps/trading/tests/
├── __init__.py
├── factories.py          # Factory Boy factories
├── test_models.py        # Model tests
├── test_views.py         # View/API tests
├── test_services.py      # Business logic tests
└── test_serializers.py   # Serializer tests
```

**❌ BAD - Test organization:**

```
apps/trading/
├── test.py              # Single file (BAD - hard to maintain)
└── test_everything.py   # All tests in one file (BAD)
```

---

### Pattern Updates & Exceptions

**When to Deviate:**

- Fintech-specific requirements not covered by Django conventions
- Performance optimizations requiring non-standard patterns
- Third-party integrations with different conventions (broker APIs)

**How to Document Deviation:**

```python
# DEVIATION: Using camelCase for broker API compatibility
# Broker X expects camelCase in webhook payloads
def format_broker_payload(trade):
    return {
        "orderId": trade.id,  # Deviation documented
        "accountId": trade.user.broker_account_id
    }
```

**Pattern Update Process:**

1. Identify pattern that needs updating
2. Document rationale in GitHub issue
3. Update architecture.md (this document)
4. Update pre-commit hooks / CI checks if needed
5. Communicate to all dev teams / AI agents

---

**These implementation patterns ensure consistency across all AI agents developing KONDUIT PRO, preventing integration conflicts and maintaining code quality standards.**

---

## Project Structure & Boundaries

### Complete Project Directory Structure

```
konduit_pro/
├── README.md
├── requirements/
│   ├── base.txt              # Core dependencies (Django, DRF, Channels, Celery)
│   ├── development.txt       # Dev tools (django-debug-toolbar, ipython)
│   ├── production.txt        # Production (gunicorn, sentry-sdk, boto3)
│   └── testing.txt           # Test tools (pytest, factory-boy, locust)
├── docker-compose.yml        # Local multi-service environment
├── Dockerfile                # Multi-stage production build
├── .env.example
├── .gitignore
├── .pre-commit-config.yaml   # black, flake8, isort, mypy
├── pytest.ini
├── mypy.ini
├── .github/
│   └── workflows/
│       ├── ci.yml            # Lint, test, coverage checks
│       ├── deploy-staging.yml
│       └── deploy-production.yml
├── manage.py
├── config/
│   ├── __init__.py
│   ├── asgi.py               # ASGI application for Channels
│   ├── wsgi.py               # WSGI application for Gunicorn
│   ├── celery.py             # Celery configuration and app
│   ├── urls.py               # Root URL configuration
│   ├── routing.py            # WebSocket routing configuration
│   └── settings/
│       ├── __init__.py
│       ├── base.py           # Shared settings (database, middleware, apps)
│       ├── development.py    # Local dev overrides (DEBUG=True, dev tools)
│       ├── production.py     # Production settings (security, performance)
│       └── testing.py        # Test configuration (in-memory DB, test runners)
├── apps/
│   ├── __init__.py
│   ├── core/                 # Shared utilities and cross-cutting concerns
│   │   ├── __init__.py
│   │   ├── models.py         # BaseModel (UUID PK, timestamps, soft delete)
│   │   ├── utils/
│   │   │   ├── __init__.py
│   │   │   ├── date_utils.py        # Timezone conversion, date formatting
│   │   │   ├── validators.py        # Custom validators (phone, API key)
│   │   │   ├── formatters.py        # Number, currency formatting
│   │   │   └── encryption.py        # Field-level encryption utilities
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   ├── email_service.py     # Email sending via SMTP
│   │   │   ├── sms_service.py       # SMS via Twilio
│   │   │   └── notification_service.py  # Unified notification dispatcher
│   │   ├── middleware/
│   │   │   ├── __init__.py
│   │   │   ├── authentication.py    # JWT verification middleware
│   │   │   ├── rate_limit.py        # Token bucket rate limiting
│   │   │   ├── logging.py           # Request/response logging
│   │   │   └── mfa.py               # MFA enforcement middleware
│   │   └── mixins/
│   │       ├── __init__.py
│   │       ├── timestamp_mixin.py   # created_at / updated_at
│   │       └── soft_delete_mixin.py # is_deleted / deleted_at
│   ├── users/
│   │   ├── __init__.py
│   │   ├── models.py         # User, BrokerConnection, UserSession, APIKey
│   │   ├── views.py          # ViewSets for user CRUD, login, MFA
│   │   ├── serializers.py    # User, BrokerConnection, APIKey serializers
│   │   ├── services.py       # MFA generation/verification, broker OAuth
│   │   ├── validators.py     # Email uniqueness, password strength
│   │   ├── urls.py
│   │   ├── admin.py
│   │   ├── signals.py        # post_save for default preferences
│   │   └── tests/
│   │       ├── __init__.py
│   │       ├── factories.py  # UserFactory, BrokerConnectionFactory
│   │       ├── test_models.py
│   │       ├── test_views.py
│   │       ├── test_services.py
│   │       └── test_auth.py
│   ├── market_data/
│   │   ├── __init__.py
│   │   ├── models.py         # MarketTick, OHLCV, OrderBook
│   │   ├── views.py          # Historical data endpoints
│   │   ├── serializers.py
│   │   ├── services.py       # Data ingestion, normalization, broker adapters
│   │   ├── consumers.py      # WebSocket consumers for real-time streaming
│   │   ├── tasks.py          # Celery tasks for data sync and cleanup
│   │   ├── database_routers.py  # Route time-series to InfluxDB
│   │   ├── urls.py
│   │   └── tests/
│   │       ├── __init__.py
│   │       ├── factories.py
│   │       ├── test_models.py
│   │       ├── test_consumers.py
│   │       └── test_ingestion.py
│   ├── analysis/
│   │   ├── __init__.py
│   │   ├── models.py         # ChartAnalysis, AIInsight, TechnicalIndicator
│   │   ├── views.py          # Analysis request endpoints
│   │   ├── serializers.py
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   ├── claude_service.py    # Claude vision API integration
│   │   │   ├── gpt4_service.py      # GPT-4 NLP integration
│   │   │   ├── cache_service.py     # AI result caching with TTL
│   │   │   └── indicator_service.py # Technical indicators (RSI, MACD)
│   │   ├── tasks.py          # Async AI analysis tasks (normal queue)
│   │   ├── urls.py
│   │   └── tests/
│   │       ├── __init__.py
│   │       ├── factories.py
│   │       ├── test_claude.py
│   │       ├── test_gpt4.py
│   │       └── test_caching.py
│   ├── trading/
│   │   ├── __init__.py
│   │   ├── models.py         # Order, Trade, Position, RiskCheck
│   │   ├── views.py          # Order management, position tracking
│   │   ├── serializers.py
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   ├── order_service.py     # Order creation, validation, execution
│   │   │   ├── risk_service.py      # Risk checks, limits enforcement
│   │   │   └── broker_adapters/
│   │   │       ├── __init__.py
│   │   │       ├── base_adapter.py  # Abstract base adapter
│   │   │       ├── oanda_adapter.py
│   │   │       ├── interactive_brokers_adapter.py
│   │   │       ├── alpaca_adapter.py
│   │   │       ├── fyers_adapter.py
│   │   │       ├── zerodha_adapter.py
│   │   │       └── upstox_adapter.py
│   │   ├── tasks.py          # Trade execution (critical queue)
│   │   ├── signals.py        # trade_executed, order_filled signals
│   │   ├── urls.py
│   │   └── tests/
│   │       ├── __init__.py
│   │       ├── factories.py
│   │       ├── test_models.py
│   │       ├── test_order_service.py
│   │       ├── test_risk_service.py
│   │       └── test_broker_adapters.py
│   ├── backtesting/
│   │   ├── __init__.py
│   │   ├── models.py         # Strategy, BacktestRun, BacktestResult
│   │   ├── views.py          # Strategy management, backtest execution
│   │   ├── serializers.py
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   ├── strategy_runner.py   # Strategy simulation engine
│   │   │   └── performance_calculator.py  # Sharpe, drawdown, win rate
│   │   ├── tasks.py          # Long-running backtest tasks (normal queue)
│   │   ├── urls.py
│   │   └── tests/
│   │       ├── __init__.py
│   │       ├── factories.py
│   │       ├── test_strategy_runner.py
│   │       └── test_performance.py
│   ├── notifications/
│   │   ├── __init__.py
│   │   ├── models.py         # Notification, NotificationPreference, Template
│   │   ├── views.py          # Notification history, preferences
│   │   ├── serializers.py
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   ├── email_notifications.py  # Email templating and sending
│   │   │   ├── sms_notifications.py    # SMS via Twilio
│   │   │   └── push_notifications.py   # Firebase Cloud Messaging
│   │   ├── tasks.py          # Notification delivery (low priority queue)
│   │   ├── urls.py
│   │   └── tests/
│   │       ├── __init__.py
│   │       ├── factories.py
│   │       └── test_notification_delivery.py
│   ├── api/
│   │   ├── __init__.py
│   │   ├── v1/
│   │   │   ├── __init__.py
│   │   │   ├── urls.py       # Aggregated API v1 endpoints
│   │   │   ├── views.py      # Cross-app aggregated ViewSets
│   │   │   └── serializers.py  # Composite serializers
│   │   └── v2/               # Future API version (placeholder)
│   │       └── __init__.py
│   ├── webhooks/
│   │   ├── __init__.py
│   │   ├── models.py         # WebhookEvent, WebhookLog
│   │   ├── views.py          # Broker webhook receivers (OANDA, Alpaca, etc.)
│   │   ├── handlers/
│   │   │   ├── __init__.py
│   │   │   ├── oanda_handler.py     # Parse OANDA webhooks
│   │   │   ├── alpaca_handler.py    # Parse Alpaca webhooks
│   │   │   └── base_handler.py      # Abstract webhook handler
│   │   ├── urls.py
│   │   └── tests/
│   │       ├── __init__.py
│   │       ├── factories.py
│   │       └── test_webhook_handlers.py
│   └── dashboard/
│       ├── __init__.py
│       ├── models.py         # DashboardMetric, UserDashboard, Widget
│       ├── views.py          # Dashboard data endpoints
│       ├── serializers.py
│       ├── services/
│       │   ├── __init__.py
│       │   └── analytics_service.py  # Portfolio analytics, P&L calculation
│       ├── urls.py
│       └── tests/
│           ├── __init__.py
│           ├── factories.py
│           └── test_analytics.py
├── infra/
│   ├── kubernetes/
│   │   ├── namespace.yaml
│   │   ├── api-deployment.yaml       # Django API deployment
│   │   ├── websocket-deployment.yaml # Django Channels deployment
│   │   ├── celery-worker-deployment.yaml  # Celery worker pods
│   │   ├── celery-beat-deployment.yaml    # Celery beat scheduler
│   │   ├── service.yaml
│   │   ├── ingress.yaml              # NGINX ingress controller
│   │   ├── hpa.yaml                  # Horizontal Pod Autoscaler
│   │   ├── configmap.yaml
│   │   └── secrets.yaml              # Sealed secrets
│   ├── terraform/
│   │   ├── main.tf
│   │   ├── variables.tf
│   │   ├── outputs.tf
│   │   ├── rds.tf                    # PostgreSQL RDS instance
│   │   ├── elasticache.tf            # Redis cluster
│   │   ├── msk.tf                    # Kafka (Amazon MSK)
│   │   ├── eks.tf                    # Kubernetes cluster (EKS)
│   │   ├── vpc.tf                    # VPC, subnets, security groups
│   │   └── iam.tf                    # IAM roles and policies
│   └── docker/
│       ├── nginx.conf                # NGINX reverse proxy config
│       └── gunicorn.conf.py          # Gunicorn WSGI config
├── docs/
│   ├── architecture.md               # This document
│   ├── api/
│   │   └── openapi.yaml              # Generated by drf-yasg
│   ├── deployment/
│   │   ├── deployment-guide.md
│   │   ├── runbook.md
│   │   └── rollback-procedure.md
│   └── development/
│       ├── setup-guide.md
│       └── coding-standards.md
├── scripts/
│   ├── setup_dev.sh                  # Local development environment setup
│   ├── run_tests.sh                  # Run all tests with coverage
│   ├── migrate.sh                    # Run database migrations
│   ├── deploy.sh                     # Deployment script
│   └── seed_data.py                  # Seed database with test data
└── tests/
    ├── load/
    │   ├── api_load_test.py          # Locust load test for REST API
    │   └── websocket_load_test.py    # Locust load test for WebSocket
    └── integration/
        ├── test_broker_integration.py     # Test broker API integrations
        ├── test_ai_integration.py         # Test Claude/GPT-4 integrations
        └── test_end_to_end_trading.py     # E2E trading flow test
```

### Architectural Boundaries

#### API Boundaries

**External API Endpoints:**

- `/api/v1/users/` - User registration, authentication, profile management
- `/api/v1/market-data/` - Historical market data, OHLCV, order books
- `/api/v1/analysis/` - AI chart analysis, technical indicators
- `/api/v1/trading/` - Order management, position tracking, trade history
- `/api/v1/backtesting/` - Strategy management, backtest execution, results
- `/api/v1/notifications/` - Notification preferences, history
- `/api/v1/dashboard/` - Portfolio analytics, dashboard widgets
- `/api/v1/webhooks/` - Broker webhook receivers

**WebSocket Endpoints:**

- `ws://api/ws/market-data/` - Real-time market data streaming
- `ws://api/ws/trades/` - Real-time trade updates and notifications
- `ws://api/ws/orders/` - Real-time order status updates

**Admin Interface:**

- `/admin/` - Django admin for internal operations

**Health & Monitoring:**

- `/health/` - Kubernetes liveness probe
- `/ready/` - Kubernetes readiness probe
- `/metrics/` - Prometheus metrics endpoint

#### Component Boundaries

**App Communication Patterns:**

- Apps communicate via **service layer**, not direct model imports
- Shared functionality resides in `apps/core/`
- API layer (`apps/api/`) aggregates functionality across apps
- Events emitted via **Django signals** and **Celery tasks**

**Service Boundaries:**

- **Broker Adapters:** Abstract `BaseBrokerAdapter` with concrete implementations per broker
- **AI Services:** Separate services for Claude (vision) vs GPT-4 (NLP) with unified caching
- **Notification Services:** Email, SMS, Push as independent, swappable services
- **Risk Service:** Centralized risk management across all trading apps

**Data Flow:**

```
HTTP Request → Middleware → ViewSet → Serializer → Service → Model → Database
WebSocket → Consumer → Service → Model → Database
Celery Task → Service → Model → Database
```

#### Data Boundaries

**PostgreSQL (Transactional Data):**

- User accounts, authentication, sessions
- Orders, trades, positions
- Broker connections (encrypted credentials)
- AI analysis results and caching metadata
- Notification preferences and history

**InfluxDB (Time-Series Data):**

- Market ticks (bid, ask, timestamp)
- OHLCV candles (1m, 5m, 15m, 1h, 1d)
- Order book snapshots
- Performance metrics (latency, throughput)

**Redis (Caching & Real-Time):**

- Session storage
- Rate limiting counters
- AI analysis result caching (TTL-based)
- Celery message broker
- Channels layer for WebSocket
- Market data recent snapshots

**Kafka (Event Streaming):**

- Trade execution events (for audit log)
- Order state changes
- Market data distribution to multiple consumers
- Real-time analytics pipeline

### Requirements to Structure Mapping

#### Functional Requirements to Django Apps

**User Management (FR-UM):**

- **App:** `apps/users/`
- **Models:** User, BrokerConnection, UserSession, APIKey
- **Services:** MFA, OAuth broker authentication
- **Tests:** `apps/users/tests/`

**Market Data (FR-MD):**

- **App:** `apps/market_data/`
- **Models:** MarketTick, OHLCV, OrderBook
- **Consumers:** WebSocket market data streaming
- **Database:** InfluxDB for time-series, PostgreSQL for metadata
- **Tests:** `apps/market_data/tests/`

**AI Analysis (FR-AI):**

- **App:** `apps/analysis/`
- **Models:** ChartAnalysis, AIInsight
- **Services:** Claude vision service, GPT-4 NLP service, caching service
- **Tests:** `apps/analysis/tests/`

**Trading (FR-TR):**

- **App:** `apps/trading/`
- **Models:** Order, Trade, Position, RiskCheck
- **Services:** Order service, risk service, broker adapters (7 brokers)
- **Tasks:** Critical queue for trade execution
- **Tests:** `apps/trading/tests/` (90% coverage target)

**Backtesting (FR-BT):**

- **App:** `apps/backtesting/`
- **Models:** Strategy, BacktestRun, BacktestResult
- **Services:** Strategy runner, performance calculator
- **Tests:** `apps/backtesting/tests/`

**Notifications (FR-NOT):**

- **App:** `apps/notifications/`
- **Models:** Notification, NotificationPreference
- **Services:** Email, SMS, Push notification services
- **Tasks:** Low priority queue for delivery
- **Tests:** `apps/notifications/tests/`

#### Cross-Cutting Concerns Mapping

**Authentication & Authorization:**

- **Middleware:** `apps/core/middleware/authentication.py`, `apps/core/middleware/mfa.py`
- **Models:** `apps/users/models.py` (User, APIKey)
- **Services:** `apps/users/services.py` (JWT, MFA verification)

**Real-Time Communication:**

- **Config:** `config/routing.py` (WebSocket URL routing)
- **Consumers:** `apps/market_data/consumers.py`, `apps/trading/consumers.py`
- **Channel Layer:** Redis-backed Channels layer

**Data Encryption:**

- **Utils:** `apps/core/utils/encryption.py`
- **Models:** Encrypted fields in `apps/users/models.py` (broker credentials)
- **Secrets:** AWS Secrets Manager integration

**Caching:**

- **Services:** `apps/analysis/services/cache_service.py`
- **Middleware:** Query result caching in views
- **Infrastructure:** Redis cluster with separate DBs per use case

**Async Processing:**

- **Config:** `config/celery.py`
- **Tasks:** `apps/*/tasks.py` across all apps
- **Queues:** Critical (trading), normal (analysis), low (notifications)

**Monitoring & Observability:**

- **Endpoints:** `/metrics/` (Prometheus), `/health/`, `/ready/`
- **Logging:** `apps/core/middleware/logging.py`
- **Errors:** Sentry SDK integration in `config/settings/base.py`

### Integration Points

**Internal Communication:**

- **HTTP API:** Django views/viewsets for synchronous requests
- **WebSocket:** Channels consumers for real-time bidirectional communication
- **Celery Tasks:** Asynchronous background processing and scheduled jobs
- **Django Signals:** Event-driven internal notifications (e.g., `post_save`)

**External Integrations:**

- **Broker APIs:** 7 broker adapters in `apps/trading/services/broker_adapters/`
- **AI Providers:** Claude API (vision), GPT-4 API (NLP) in `apps/analysis/services/`
- **Payment Gateway:** Stripe integration for subscriptions (future)
- **SMS Provider:** Twilio for SMS notifications
- **Email Provider:** SMTP for email notifications
- **Push Notifications:** Firebase Cloud Messaging

**Data Flow:**

```
User Request → API Gateway (AWS ALB)
  → Django API (ViewSet)
    → Service Layer (Business Logic)
      → Model Layer (ORM)
        → Database (PostgreSQL / InfluxDB)

Market Data Feed → WebSocket Consumer
  → Service Layer (Normalization)
    → InfluxDB Writer
    → Redis Cache (Latest tick)
    → Broadcast to connected clients (via Channels)

Order Execution → Celery Task (Critical Queue)
  → Broker Adapter
    → Broker API (REST/WebSocket)
      → Order Confirmation → Update Database
        → Emit Signal → Notify User (WebSocket)
```

---

**This project structure provides a complete, production-ready foundation for implementing KONDUIT PRO, with clear boundaries and integration points for all functional requirements.**

 ---

## Core Data Schemas

### 1. User & Access Control (apps.users)

 **User Model (AbstractUser Extension):**

 ```python
 class User(AbstractUser):
     id = models.UUIDField(primary_key=True, default=uuid.uuid4)
     tier = models.CharField(choices=TierChoices.choices, default=TierChoices.FREE)
     mfa_enabled = models.BooleanField(default=False)
     mfa_secret = models.CharField(max_length=32, blank=True)
     # Relations
     # profiles -> UserProfile
     # broker_connections -> BrokerConnection
 ```

### 2. Market Data (apps.market_data)

 **Candlestick Model (Partitioned):**

 ```python
 class Candlestick(models.Model):
     symbol = models.ForeignKey(Symbol, on_delete=models.CASCADE)
     timeframe = models.CharField(choices=TimeframeChoices.choices)
     timestamp = models.DateTimeField()
     open = models.DecimalField(max_digits=18, decimal_places=8)
     high = models.DecimalField(max_digits=18, decimal_places=8)
     low = models.DecimalField(max_digits=18, decimal_places=8)
     close = models.DecimalField(max_digits=18, decimal_places=8)
     volume = models.DecimalField(max_digits=18, decimal_places=8)
     
     class Meta:
         db_table = 'market_data_candlestick'
         ordering = ['-timestamp']
         indexes = [
             models.Index(fields=['symbol', 'timeframe', 'timestamp']),
         ]
 ```

 **Partitioning Strategy:**

- **Technique:** PostgreSQL Native Partitioning (`RANGE` based on `timestamp`).
- **Interval:** Monthly partitions (`market_data_candlestick_2024_01`).
- **Implementation:** Custom management command due to Django ORM limitations with native partitioning.
