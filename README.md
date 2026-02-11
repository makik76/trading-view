# KONDUIT PRO

**AI-Powered Trading Intelligence Platform**

## 🚀 Getting Started

### Prerequisites

- Python 3.11+
- PostgreSQL 15+
- Redis 7+
- Node.js 18+ (for Frontend)

### 🛠️ Backend Setup

1. **Environment Setup**

    ```bash
    pip install -r requirements/local.txt
    ```

2. **Environment Variables**
    Copy `.env.example` to `.env` and configure:

    ```ini
    DEBUG=True
    SECRET_KEY=your-secret-key
    DATABASE_URL=postgres://user:pass@localhost:5432/konduit
    REDIS_URL=redis://localhost:6379/1
    ```

3. **Initialize Database**

    ```bash
    python manage.py migrate
    ```

4. **Run Server**

    ```bash
    python manage.py runserver
    ```

## 🏗️ Architecture

- **Backend framework**: Django 4.2 + DRF
- **Database**: PostgreSQL (Transactional) + TimescaleDB (Market Data)
- **Async Tasks**: Celery + Redis
- **Real-time**: Django Channels (WebSockets)

## 📁 Project Structure

- `apps/`: Modular Django applications (users, trading, market_data...)
- `config/`: Project settings (Split settings pattern)
- `docker/`: Docker configuration files
- `requirements/`: Python dependencies

## 🧪 Testing

Run the test suite:

```bash
pytest
```

Min coverage required: **85%**
