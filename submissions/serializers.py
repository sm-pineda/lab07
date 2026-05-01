from rest_framework import serializers
from .models import ServiceLog

class ServiceLogSerializer(serializers.ModelSerializer):
    # We display the status but usually make it read_only so 
    # students can't approve their own hours via the API.
    status = serializers.CharField(read_only=True)
    is_approved = serializers.BooleanField(read_only=True)

    class Meta:
        model = ServiceLog
        fields = [
            'id', 'application', 'hours', 'date_of_service', 
            'description', 'status', 'is_approved', 'created_at'
        ]

    def validate_hours(self, value):
        if value <= 0:
            raise serializers.ValidationError("Hours must be greater than zero.")
        return value