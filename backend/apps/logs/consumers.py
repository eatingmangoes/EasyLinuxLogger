from channels.generic.websocket import AsyncJsonWebsocketConsumer

class LogConsumer(AsyncJsonWebsocketConsumer):
    async def connect(self):
        # When frontend connects, add them to the 'all_logs' group
        await self.channel_layer.group_add("all_logs", self.channel_name)
        await self.accept()

    async def disconnect(self, close_code):
        # Leave the group on disconnect
        await self.channel_layer.group_discard("all_logs", self.channel_name)

    # This method is called when the Signal sends a message to the group
    async def log_message(self, event):
        # Send the actual message to the WebSocket (Frontend)
        await self.send_json(event["message"])
