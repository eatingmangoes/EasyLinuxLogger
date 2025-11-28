from django.db.models.signals import post_save
from django.dispatch import receiver
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync
from .models import LogEntry

@receiver(post_save, sender=LogEntry)
def broadcast_log(sender, instance, created, **kwargs):
    if created:
        channel_layer = get_channel_layer()
        
        # Prepare the JSON data
        data = {
            "id": instance.id,
            "timestamp": instance.timestamp.strftime('%Y-%m-%d %H:%M:%S'),
            "server": instance.server.name,
            "level": instance.level,
            "source": instance.source,
            "message": instance.message
        }

        # Send to the 'all_logs' group
        # Note: We use async_to_sync because Signals are synchronous code
        async_to_sync(channel_layer.group_send)(
            "all_logs",
            {
                "type": "log_message", # Must match the method name in consumers.py
                "message": data
            }
        )
