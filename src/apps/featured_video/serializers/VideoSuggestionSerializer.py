"""
Esup-Pod - Serializer for the VideoSuggestion model.
"""

from rest_framework import serializers

from src.apps.featured_video.models import VideoSuggestion


class VideoSuggestionSerializer(serializers.ModelSerializer):
    """Serializer for the VideoSuggestion model."""

    class Meta:
        """Meta for VideoSuggestion Serializer."""

        model = VideoSuggestion
        fields = ["id", "video", "date_suggestion"]
        read_only_fields = ["id"]
