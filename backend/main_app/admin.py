"""Admin configuration for SymptoScan main app."""
from django.contrib import admin
from .models import patient, disease_info

# Register your models here.

@admin.register(patient)
class PatientAdmin(admin.ModelAdmin):
    """Admin interface for Patient model."""
    list_display = ['get_username', 'name', 'get_email', 'address', 'mobile_no', 'gender', 'age']
    list_filter = ['gender', 'dob']
    search_fields = ['name', 'user__username', 'user__email', 'mobile_no']
    ordering = ['name']
    
    def get_username(self, obj):
        """Get username from related User model."""
        return obj.user.username
    get_username.short_description = 'Username'
    
    def get_email(self, obj):
        """Get email from related User model."""
        return obj.user.email
    get_email.short_description = 'Email'
    
    fieldsets = (
        ('User Account', {
            'fields': ('user',)
        }),
        ('Personal Information', {
            'fields': ('name', 'dob', 'gender')
        }),
        ('Contact Details', {
            'fields': ('address', 'mobile_no')
        }),
    )

@admin.register(disease_info)
class DiseaseInfoAdmin(admin.ModelAdmin):
    """Admin interface for Disease Info model."""
    list_display = ['diseasename', 'description']
    search_fields = ['diseasename', 'description']
    ordering = ['diseasename']
    
    fieldsets = (
        ('Disease Information', {
            'fields': ('diseasename', 'description')
        }),
        ('Treatment Details', {
            'fields': ('precaution', 'medications', 'workout', 'diets'),
            'classes': ('collapse',)
        }),
    )
