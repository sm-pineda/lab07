from rest_framework import serializers
from django.contrib.auth import authenticate
from .models import User, StudentProfile

# 1. User Serializer: For displaying user info & profile data
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'role']

class StudentProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    hours_remaining = serializers.ReadOnlyField() # Maps to your @property

    class Meta:
        model = StudentProfile
        fields = [
            'id', 'user', 'course', 'year_level', 'section', 
            'total_required_hours', 'hours_completed', 'hours_remaining'
        ]

# 2. Login Serializer: For validating credentials
class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        username = data.get('username')
        password = data.get('password')

        if username and password:
            user = authenticate(username=username, password=password)
            if not user:
                raise serializers.ValidationError("Invalid username or password.")
        else:
            raise serializers.ValidationError("Must include both username and password.")

        data['user'] = user
        return data