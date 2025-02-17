"""
ASGI config for magazine_news_app project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.1/howto/deployment/asgi/
"""

import os
import django  # ✅ Import Django before calling django.setup()
from django.core.asgi import get_asgi_application

# Ensure Django settings are properly loaded
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'magazine_news_app.settings')
django.setup()  # ✅ Initialize Django before importing anything else

# Now import Channels components
from channels.routing import ProtocolTypeRouter, URLRouter
from channels.auth import AuthMiddlewareStack
from news.routing import websocket_urlpatterns  # ✅ Import after Django is setup

application = ProtocolTypeRouter({
    "http": get_asgi_application(),
    "websocket": AuthMiddlewareStack(
        URLRouter(websocket_urlpatterns)
    ),
})

