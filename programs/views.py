from rest_framework import viewsets, permissions, filters
from django.db import models
from .models import Program
from .serializers import ProgramSerializer

class ProgramViewSet(viewsets.ModelViewSet):
    queryset = Program.objects.all().order_by('-date')
    serializer_class = ProgramSerializer
    
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'location', 'facilitator_name']
    ordering_fields = ['date', 'hours', 'slots']

    def get_queryset(self):
        queryset = Program.objects.all().order_by('-date')
        
        available_only = self.request.query_params.get('available')
        if available_only == 'true':
            queryset = queryset.filter(slots_taken__lt=models.F('slots'))
            
        return queryset