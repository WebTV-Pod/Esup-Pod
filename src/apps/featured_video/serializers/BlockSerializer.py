"""
Esup-Pod - Serializer for the Block model.
"""

from rest_framework import serializers

from apps.featured_video.models import Block


class BlockSerializer(serializers.ModelSerializer):
    """Serializer for the Block model."""

    class Meta:
        """Meta for Block Serializer."""

        model = Block
        fields = ["id", "title", "block_type", "max_items", "is_active", "configuration"]
        read_only_fields = ["id"]
