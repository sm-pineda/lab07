from django.contrib import admin

from applications.models import ProgramApplication
from .models import ServiceLog

@admin.register(ServiceLog)
class ServiceLogAdmin(admin.ModelAdmin):
    # 1. Removed 'is_approved' from the display columns
    list_display = ('application', 'hours', 'date_of_service', 'status')
    
    # 2. Removed 'is_approved' from the sidebar filters
    list_filter = ('status', 'date_of_service')
    
    # Search box for descriptions and application/user names
    search_fields = ('description', 'application__student__username') # Changed 'user' to 'student' to match your ProgramApplication model
    
    # Custom actions to approve hours in bulk
    actions = ['approve_logs', 'reject_logs']

    @admin.action(description='Mark selected logs as Approved')
    def approve_logs(self, request, queryset):
        # 3. Updated to only update the status
        queryset.update(status='Approved')
        # Note: The signals in your models.py will automatically 
        # handle the 'Completed' logic for each student!

    @admin.action(description='Mark selected logs as Rejected')
    def reject_logs(self, request, queryset):
        # 4. Updated to only update the status
        queryset.update(status='Rejected')

    def render_change_form(self, request, context, *args, **kwargs):
        # This filters the 'application' dropdown to ONLY show Approved ones
        context['adminform'].form.fields['application'].queryset = ProgramApplication.objects.filter(status='Approved')
        return super().render_change_form(request, context, *args, **kwargs)