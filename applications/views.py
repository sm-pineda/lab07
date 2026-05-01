from email.mime import application
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from .models import Program, ProgramApplication

class ApplicationCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        program_id = request.data.get('program_id')
        program = get_object_or_404(Program, id=program_id)

        if ProgramApplication.objects.filter(student=request.user, program=program).exists():
            return Response({"error": "Already applied"}, status=status.HTTP_400_BAD_REQUEST)

        if program.slots_taken >= program.slots:
            return Response({"error": "No slots available"}, status=status.HTTP_400_BAD_REQUEST)

        application = ProgramApplication.objects.create(
            student=request.user, 
            program=program,
            status='Pending'
        )

        return Response({
            "message": "Application submitted for review",
            "application_status": application.status,
            "program_name": program.name
        }, status=status.HTTP_201_CREATED)