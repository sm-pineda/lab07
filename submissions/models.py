from django.db import models
from django.conf import settings
from applications.models import ProgramApplication
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.db.models import Sum

class ServiceLog(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
    ]

    application = models.ForeignKey(ProgramApplication, on_delete=models.CASCADE, related_name='service_logs')
    hours = models.DecimalField(max_digits=5, decimal_places=2)
    date_of_service = models.DateField()
    description = models.TextField(help_text="What did you do during these hours?")
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.hours} hrs for {self.application.program.name}"

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)

@receiver(post_save, sender=ServiceLog)
def update_application_on_approval(sender, instance, **kwargs):
    if instance.status == 'Approved':
        application = instance.application
        
        if application.status == 'Approved':
            total_hours_for_app = ServiceLog.objects.filter(
                application=application,
                status='Approved'
            ).aggregate(Sum('hours'))['hours__sum'] or 0
            
            if total_hours_for_app >= application.program.hours:
                application.status = 'Completed'
                application.save()

        if hasattr(application.student, 'profile'):
            profile = application.student.profile
            all_approved = ServiceLog.objects.filter(
                application__student=application.student,
                status='Approved'
            ).aggregate(Sum('hours'))['hours__sum'] or 0
            profile.hours_completed = all_approved
            profile.save()