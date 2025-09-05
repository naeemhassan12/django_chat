import json
from channels.generic.websocket import AsyncWebsocketConsumer
from .models import Room, Message
from django.utils import timezone

class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.room_name = self.scope["url_route"]["kwargs"]["room_name"]
        self.room_group_name = f"chat_{self.room_name}"

        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )
        await self.accept()

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )

    async def receive(self, text_data):
        data = json.loads(text_data)
        user = data["user"]
        message = data["message"]

        room, created = Room.objects.get_or_create(name=self.room_name)
        Message.objects.create(room=room, user=user, content=message, timestamp=timezone.now())

        await self.channel_layer.group_send(
            self.room_group_name,
            {
                "type": "chat_message",
                "user": user,
                "message": message,
            }
        )

    async def chat_message(self, event):
        await self.send(text_data=json.dumps({
            "user": event["user"],
            "message": event["message"]
        }))
