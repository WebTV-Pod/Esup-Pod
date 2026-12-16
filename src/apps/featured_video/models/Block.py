"""
Esup-Pod - Block models.
"""

from django.db import models
from django.utils.translation import gettext_lazy as _


class Block(models.Model):
    """Model to store configuration for frontend visual blocks."""

    title = models.CharField(max_length=255)
    block_type = models.ForeignKey("BlockType", on_delete=models.CASCADE)

    def __str__(self):
        return self.title

    class Meta:
        """Meta for Block model"""

        verbose_name = _("Block")
        verbose_name_plural = _("Blocks")
