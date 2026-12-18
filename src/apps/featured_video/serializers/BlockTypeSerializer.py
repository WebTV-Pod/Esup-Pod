"""
Esup-Pod - Serializer for the BlockType model.
"""

from rest_framework import serializers

from src.apps.featured_video.models import BlockType


class BlockTypeSerializer(serializers.ModelSerializer):
    """Serializer for the BlockType model."""

    class Meta:
        """Meta for BlockType Serializer."""

        model = BlockType
        fields = ["id", "code", "label"]
        read_only_fields = ["id"]
