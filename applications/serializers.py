from rest_framework import serializers
from .models import ProgramApplication

class ApplicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProgramApplication
        fields = '__all__'
        read_only_fields = ['student', 'status', 'submitted_at']