from django.urls import path
from src.apps.featured_video.views.PageViewSet import PageViewSet

urlpatterns = [
    path("pages/", PageViewSet.as_view(), name="pages"),
]
