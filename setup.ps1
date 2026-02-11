# setup.ps1

Write-Host "Initializing Django Project..."
django-admin startproject config .

Write-Host "Creating Apps Directory..."
New-Item -ItemType Directory -Force -Path "apps/users", "apps/market_data", "apps/analysis", "apps/trading", "apps/backtesting", "apps/notifications", "apps/api", "apps/webhooks", "apps/dashboard"

Write-Host "Scaffolding Apps..."
python manage.py startapp users apps/users
python manage.py startapp market_data apps/market_data
python manage.py startapp analysis apps/analysis
python manage.py startapp trading apps/trading
python manage.py startapp backtesting apps/backtesting
python manage.py startapp notifications apps/notifications
python manage.py startapp api apps/api
python manage.py startapp webhooks apps/webhooks
python manage.py startapp dashboard apps/dashboard

Write-Host "Setup Complete!"
