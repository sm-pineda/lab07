from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    ROLE_CHOICES = (
        ('admin', 'Administrator'),
        ('facilitator', 'Facilitator'),
        ('student', 'Student'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)

class StudentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    course = models.CharField(max_length=100)
    year_level = models.IntegerField()
    section = models.CharField(max_length=10)
    total_required_hours = models.DecimalField(max_digits=6, decimal_places=2, default=100.00)
    hours_completed = models.DecimalField(max_digits=6, decimal_places=2, default=0.00)
    
    @property
    def hours_remaining(self):
        return max(0, self.total_required_hours - self.hours_completed)

    def __str__(self):
        return f"{self.user.last_name} - {self.hours_remaining} hours left"