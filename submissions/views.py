from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import ServiceLog
from .serializers import ServiceLogSerializer

class ServiceLogViewSet(viewsets.ModelViewSet):
    serializer_class = ServiceLogSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.is_staff or user.role in ['admin', 'facilitator']:
            return ServiceLog.objects.all()
        return ServiceLog.objects.filter(application__student=user)

    def perform_create(self, serializer):
        serializer.save(status='Pending')

    @action(detail=True, methods=['patch'], permission_classes=[permissions.IsAdminUser])
    def validate(self, request, pk=None):
        service_log = self.get_object()
        new_status = request.data.get('status') 
        
        if new_status not in ['Approved', 'Rejected']:
            return Response({"error": "Invalid status."}, status=status.HTTP_400_BAD_REQUEST)

        service_log.status = new_status
        service_log.save()

        return Response({
            "id": service_log.id,
            "status": service_log.status,
            "message": "Hours have been successfully credited to the student profile."
        }, status=status.HTTP_200_OK)