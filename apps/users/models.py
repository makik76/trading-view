from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.translation import gettext_lazy as _
import uuid

class User(AbstractUser):
    class Tier(models.TextChoices):
        FREE = 'FREE', _('Free')
        PRO = 'PRO', _('Pro')
        ELITE = 'ELITE', _('Elite')

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tier = models.CharField(
        max_length=20,
        choices=Tier.choices,
        default=Tier.FREE,
        help_text=_("User subscription tier")
    )
    tier_since = models.DateTimeField(null=True, blank=True)
    email_verified = models.BooleanField(default=False)

    class Meta:
        db_table = 'users'
        verbose_name = 'User'
        verbose_name_plural = 'Users'

    def __str__(self):
        return self.username

class UserProfile(models.Model):
    class RiskTolerance(models.TextChoices):
        LOW = 'LOW', _('Low')
        MEDIUM = 'MEDIUM', _('Medium')
        HIGH = 'HIGH', _('High')

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    phone_number = models.CharField(max_length=20, blank=True)
    telegram_id = models.CharField(max_length=50, blank=True)
    risk_tolerance = models.CharField(
        max_length=10,
        choices=RiskTolerance.choices,
        default=RiskTolerance.MEDIUM
    )
    preferred_currency = models.CharField(max_length=3, default='USD')
    trading_style = models.CharField(max_length=50, blank=True)
    bio = models.TextField(blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'user_profiles'
        verbose_name = 'User Profile'
        verbose_name_plural = 'User Profiles'

    def __str__(self):
        return f"{self.user.username}'s Profile"

