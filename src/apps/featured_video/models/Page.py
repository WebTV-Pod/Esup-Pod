"""
Esup-Pod - Page models.
"""

from django.db import models
from django.utils.translation import gettext_lazy as _


class Page(models.Model):
    """Model representing a page in the application."""

    title = models.CharField(max_length=255)
    url = models.CharField(max_length=255)

    def __str__(self):
        return self.title

    class Meta:
        """Meta for Page model"""

        verbose_name = _("Page")
        verbose_name_plural = _("Pages")
