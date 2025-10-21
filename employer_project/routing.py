from django.urls import re_path, path
from employer_app.consumers import InterviewConsumer

# Single, robust WebSocket route that matches with or without trailing slash
# Example: /ws/interview/<session_id>/<user_type>/
websocket_urlpatterns = [
    re_path(r'^ws/interview/(?P<session_id>[^/]+)/(?P<user_type>\w+)/?$', InterviewConsumer.as_asgi()),
]
