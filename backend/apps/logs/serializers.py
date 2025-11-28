from rest_framework import serializers
from .models import LogEntry, Server

class LogEntrySerializer(serializers.ModelSerializer):
    class Meta:
        model = LogEntry
        fields = ['level', 'source', 'message']

class ServerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Server
        fields = ['id', 'name', 'ip_address', 'api_key', 'is_active']
        read_only_fields = ['api_key']