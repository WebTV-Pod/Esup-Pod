"""
Esup-Pod - PageBlock models.
"""

from django.db import models
from django.utils.translation import gettext_lazy as _
from .Block import Block
from .Page import Page


class PageBlock(models.Model):
    """Model to store configuration for Page Block model."""

    page = models.ForeignKey(Page, on_delete=models.CASCADE)
    block = models.ForeignKey(Block, on_delete=models.CASCADE)
    position = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.title

    class Meta:
        """Meta for PageBlock model"""

        verbose_name = _("Page Block")
        verbose_name_plural = _("Page Blocks")
