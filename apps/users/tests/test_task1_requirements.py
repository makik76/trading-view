import pytest
from apps.users.models import User

@pytest.mark.django_db
class TestStory1_1_Requirements:
    def test_user_tier_choices(self):
        """Verify User model has correct Tier choices: FREE, PRO, ELITE"""
        choices = dict(User.Tier.choices)
        assert 'FREE' in choices
        assert 'PRO' in choices
        assert 'ELITE' in choices
        # Ensure we don't have unwanted legacy choices unless backward compat is required
        # For this story, we want to ensure these 3 exist.
        
    def test_email_verified_field(self):
        """Verify User model has email_verified field (boolean)"""
        user = User.objects.create_user(
            username='verifier',
            email='verify@test.com',
            password='Password123!'
        )
        assert hasattr(user, 'email_verified')
        assert isinstance(user.email_verified, bool)
        assert user.email_verified is False  # Default should be False
