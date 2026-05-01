from django.db import models

class Program(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    location = models.CharField(max_length=255)
    facilitator_name = models.CharField(max_length=255) 
    date = models.DateField()
    hours = models.IntegerField()
    slots = models.IntegerField()
    slots_taken = models.IntegerField(default=0)

    def __str__(self):
        return self.name
    