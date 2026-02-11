import pytest
from apps.users.models import User, UserProfile

@pytest.mark.django_db
class TestUserModel:
    def test_create_user_creates_profile(self):
        user = User.objects.create_user(
            username='testtrader',
            email='trader@konduit.pro',
            password='Password123!',
            tier=User.Tier.PRO
        )
        
        # Verify User fields
        assert user.tier == User.Tier.PRO
        assert user.check_password('Password123!')
        
        # Verify Profile auto-creation
        assert hasattr(user, 'profile')
        assert user.profile.risk_tolerance == UserProfile.RiskTolerance.MEDIUM
        assert user.profile.preferred_currency == 'USD'
        
    def test_create_superuser(self):
        admin = User.objects.create_superuser(
            username='admin',
            email='admin@konduit.pro',
            password='AdminPassword123!'
        )
        assert admin.is_superuser
        assert admin.is_staff
