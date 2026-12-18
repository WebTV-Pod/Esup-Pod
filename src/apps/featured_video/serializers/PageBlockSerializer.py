"""
Esup-Pod - Serializer for the PageBlock model.
"""

from rest_framework import serializers

from src.apps.featured_video.models import PageBlock


class PageBlockSerializer(serializers.ModelSerializer):
    """Serializer for the PageBlock model."""

    class Meta:
        """Meta for PageBlock Serializer."""

        model = PageBlock
        fields = ["id", "page", "block", "position"]
        read_only_fields = ["id"]
