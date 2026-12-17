"""
Esup-Pod - Serializer for the Page model.
"""

from rest_framework import serializers

from apps.featured_video.models import Page


class PageSerializer(serializers.ModelSerializer):
    """Serializer for the Page model."""

    class Meta:
        """Meta for Page Serializer."""

        model = Page
        fields = ["id", "title", "url"]
        read_only_fields = ["id"]
