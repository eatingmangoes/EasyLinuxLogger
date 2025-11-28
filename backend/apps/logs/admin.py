from django.contrib import admin
from .models import Server, LogEntry

@admin.register(Server)
class ServerAdmin(admin.ModelAdmin):
    list_display = ('name', 'ip_address', 'api_key', 'is_active')
    readonly_fields = ('api_key',)

@admin.register(LogEntry)
class LogEntryAdmin(admin.ModelAdmin):
    list_display = ('timestamp', 'server', 'level', 'source', 'message')
    list_filter = ('server', 'level', 'source')