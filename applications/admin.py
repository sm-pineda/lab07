from django.contrib import admin
from .models import ProgramApplication

@admin.register(ProgramApplication)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ('student', 'program', 'status', 'submitted_at')
    list_filter = ('status',)