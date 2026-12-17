"""
Esup-Pod - VideoSuggestion models.
"""

from django.db import models
from django.utils.translation import gettext_lazy as _
from src.apps.video.models import Video


class VideoSuggestion(models.Model):
    """Video Suggestion model"""

    video = models.ForeignKey(Video, on_delete=models.CASCADE)
    date_suggestion = models.DateField(auto_now_add=True)

    class Meta:
        """Meta for VideoSuggestion model"""

        verbose_name = _("Video Suggestion")
        verbose_name_plural = _("Video Suggestions")
