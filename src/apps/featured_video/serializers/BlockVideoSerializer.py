"""
Esup-Pod - Serializer for the BlockVideo model.
"""

from rest_framework import serializers

from src.apps.featured_video.models import BlockVideo


class BlockVideoSerializer(serializers.ModelSerializer):
    """Serializer for the BlockVideo model."""

    class Meta:
        """Meta for BlockVideo Serializer."""

        model = BlockVideo
        fields = ["id", "block", "video", "position", "is_highlighted"]
        read_only_fields = ["id"]
