"""
Esup-Pod - BlockType models.
"""

from django.db import models
from django.utils.translation import gettext_lazy as _


class BlockType(models.Model):
    """Model to store configuration for block type."""

    code = models.PositiveIntegerField(unique=True)
    label = models.CharField(max_length=255)

    def __str__(self):
        return self.label

    class Meta:
        """Meta for BlockType model"""

        verbose_name = _("Block Type")
        verbose_name_plural = _("Block Types")
