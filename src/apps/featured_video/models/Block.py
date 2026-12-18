"""
Esup-Pod - Block models.
"""

from django.db import models
from django.utils.translation import gettext_lazy as _


class Block(models.Model):
    """Model to store configuration for frontend visual blocks."""

    title = models.CharField(max_length=255)
    block_type = models.ForeignKey("BlockType", on_delete=models.CASCADE)
    max_items = models.PositiveIntegerField(default=6)
    is_active = models.BooleanField(default=True)
    configuration = models.JSONField(default=dict, blank=True)

    def __str__(self):
        return f"title={self.title}, block_type={self.block_type}, max_items={self.max_items}, is_active={self.is_active}, configuration={self.configuration}"

    class Meta:
        """Meta for Block model"""

        verbose_name = _("Block")
        verbose_name_plural = _("Blocks")
