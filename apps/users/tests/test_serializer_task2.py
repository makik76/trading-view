import pytest
from apps.users.models import User
from apps.users.serializers import UserRegistrationSerializer

@pytest.mark.django_db
class TestStory1_1_Task2_Serializer:
    def test_serializer_creates_user_with_tier(self):
        """Test serializer allows setting tier"""
        data = {
            'username': 'tieruser',
            'email': 'tier@test.com',
            'password': 'StrongPassword123!',
            'tier': 'PRO'
        }
        serializer = UserRegistrationSerializer(data=data)
        assert serializer.is_valid()
        user = serializer.save()
        assert user.tier == 'PRO'
        
    def test_serializer_default_tier_free(self):
        """Test serializer defaults to FREE tier if not provided"""
        data = {
            'username': 'freeuser',
            'email': 'free@test.com',
            'password': 'StrongPassword123!'
        }
        serializer = UserRegistrationSerializer(data=data)
        assert serializer.is_valid()
        user = serializer.save()
        assert user.tier == 'FREE'
        
    def test_email_uniqueness_validation(self):
        """Test serializer validates email uniqueness"""
        User.objects.create_user('u1', 'unique@test.com', 'pwd')
        data = {
            'username': 'u2',
            'email': 'unique@test.com',
            'password': 'StrongPassword123!'
        }
        serializer = UserRegistrationSerializer(data=data)
        assert not serializer.is_valid()
        assert 'email' in serializer.errors

    def test_password_validation_weak(self):
        """Test serializer validates string password complexity"""
        data = {
            'username': 'weak',
            'email': 'weak@test.com',
            'password': '123'
        }
        # Note: password validation might require setting AUTH_PASSWORD_VALIDATORS in tests or generic Django setup.
        # But UserRegistrationSerializer uses `validate_password`.
        serializer = UserRegistrationSerializer(data=data)
        assert not serializer.is_valid()
        assert 'password' in serializer.errors
