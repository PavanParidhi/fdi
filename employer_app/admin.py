from django.contrib import admin
from .models import DetectionLog

# Register your models here.

@admin.register(DetectionLog)
class DetectionLogAdmin(admin.ModelAdmin):
    list_display = ('timestamp', 'person_count', 'detected_objects_display', 'session_id', 'ip_address')
    list_filter = ('timestamp', 'person_count', 'session_id')
    search_fields = ('session_id', 'ip_address', 'user_agent')
    readonly_fields = ('timestamp',)
    ordering = ('-timestamp',)
    
    def detected_objects_display(self, obj):
        if obj.detected_objects:
            return ', '.join(obj.detected_objects)
        return 'None'
    detected_objects_display.short_description = 'Detected Objects'
    
    def has_add_permission(self, request):
        return False  # Prevent manual creation of log entries
    
    def has_change_permission(self, request, obj=None):
        return False  # Prevent editing of log entries
