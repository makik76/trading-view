"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView
from django.conf import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/', include('apps.users.urls')),
    path('api/v1/', include('apps.market_data.urls')),
    
    # Frontend Pages
    path('', TemplateView.as_view(template_name='home.html'), name='home'),
    path('charts/', TemplateView.as_view(template_name='charts.html'), name='charts'),
    path('markets/', TemplateView.as_view(template_name='markets.html'), name='markets'),
    path('dashboard/', TemplateView.as_view(template_name='dashboard.html'), name='dashboard'),
    path('screener/', TemplateView.as_view(template_name='home.html'), name='screener'),  # Placeholder
    path('login/', TemplateView.as_view(template_name='home.html'), name='login'),  # Placeholder
    path('register/', TemplateView.as_view(template_name='home.html'), name='register'),  # Placeholder
    path('pricing/', TemplateView.as_view(template_name='home.html'), name='pricing'),  # Placeholder
]

# Debug Toolbar URLs
if settings.DEBUG:
    import debug_toolbar
    urlpatterns = [
        path('__debug__/', include(debug_toolbar.urls)),
    ] + urlpatterns


