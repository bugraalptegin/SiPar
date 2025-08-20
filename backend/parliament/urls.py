from django.contrib import admin
from django.urls import include, path
from rest_framework import routers
from agents.views import AgentViewSet
from meetings.views import MeetingViewSet
router = routers.DefaultRouter()
router.register(r'agents', AgentViewSet)
router.register(r'meetings', MeetingViewSet)
urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('api/chat/', include('chat.urls')),
]
