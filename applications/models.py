from django.db import models
from django.db.models.signals import post_save, pre_save 
from django.dispatch import receiver 
from django.db.models import F 
from authentication.models import User
from programs.models import Program

class ProgramApplication(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
        ('Completed', 'Completed'),
    ]

    student = models.ForeignKey(User, on_delete=models.CASCADE)
    program = models.ForeignKey(Program, on_delete=models.CASCADE)
    submitted_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(
        max_length=10, 
        choices=STATUS_CHOICES, 
        default='Pending'
    )

    def __str__(self):
        return f"{self.student.username} - {self.program.name} ({self.status})"

# --- SIGNALS FOR SLOT LOGIC ---

@receiver(pre_save, sender=ProgramApplication)
def capture_old_status(sender, instance, **kwargs):
    if instance.pk:
        instance._old_status = ProgramApplication.objects.get(pk=instance.pk).status
    else:
        instance._old_status = None

@receiver(post_save, sender=ProgramApplication)
def update_slots_on_approval(sender, instance, created, **kwargs):
    old_status = getattr(instance, '_old_status', None)

    if instance.status == 'Approved' and old_status != 'Approved':
        Program.objects.filter(id=instance.program.id).update(slots_taken=F('slots_taken') + 1)
    
    elif old_status == 'Approved' and instance.status in ['Rejected', 'Pending']:
        Program.objects.filter(id=instance.program.id).update(slots_taken=F('slots_taken') - 1)