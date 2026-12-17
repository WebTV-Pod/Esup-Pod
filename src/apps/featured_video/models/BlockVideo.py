"""
Esup-Pod - BlockVideo models.
"""

from django.db import models
from django.utils.translation import gettext_lazy as _
from .Block import Block
from src.apps.video.models import Video


class BlockVideo(models.Model):
    """Model to store configuration for Page Block Video model."""

    block = models.ForeignKey(Block, on_delete=models.CASCADE)
    video = models.ForeignKey(Video, on_delete=models.CASCADE)
    position = models.PositiveIntegerField(default=0)
    is_highlighted = models.BooleanField(default=False)

    def __str__(self):
        return self.title

    class Meta:
        """Meta for Block Video model"""

        verbose_name = _("Block Video")
        verbose_name_plural = _("Block Videos")
