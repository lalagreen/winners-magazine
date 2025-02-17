import json
from channels.generic.websocket import AsyncWebsocketConsumer
from django.contrib.auth.models import User
from .models import Article, Comment

class CommentConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.article_id = self.scope['url_route']['kwargs']['article_id']
        self.room_group_name = f"article_{self.article_id}"

        await self.channel_layer.group_add(self.room_group_name, self.channel_name)
        await self.accept()

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(self.room_group_name, self.channel_name)

    async def receive(self, text_data):
        data = json.loads(text_data)
        user = self.scope["user"]
        
        if user.is_authenticated:
            article = await self.get_article(self.article_id)
            comment = await self.create_comment(user, article, data['content'])

            response = {
                "user": user.username,
                "content": comment.content,
                "created_at": comment.created_at.strftime("%Y-%m-%d %H:%M:%S"),
            }

            await self.channel_layer.group_send(
                self.room_group_name,
                {
                    "type": "new_comment",
                    "message": json.dumps(response),
                },
            )

    async def new_comment(self, event):
        message = event["message"]
        await self.send(text_data=message)

    @staticmethod
    async def get_article(article_id):
        return await Article.objects.aget(id=article_id)

    @staticmethod
    async def create_comment(user, article, content):
        return await Comment.objects.acreate(user=user, article=article, content=content)

class NotificationConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.room_group_name = "news_updates"

        await self.channel_layer.group_add(self.room_group_name, self.channel_name)
        await self.accept()

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(self.room_group_name, self.channel_name)

    async def send_notification(self, event):
        message = event["message"]
        await self.send(text_data=json.dumps({"notification": message}))
