"""
Esup-Pod - Serializer for the Block model.
"""

from django.contrib.auth.models import AnonymousUser
from django.contrib.sites.shortcuts import get_current_site
from drf_spectacular.utils import extend_schema_field
from rest_framework import serializers

from src.apps.featured_video.models import Block
from src.apps.video.models import Video


class VideoSummarySerializer(serializers.ModelSerializer):
    """Compact representation of a video embedded in a page block."""

    class Meta:
        """Define the compact video fields."""

        model = Video
        fields = ["id", "title", "slug"]


class BlockSerializer(serializers.ModelSerializer):
    """Serialize a block with its visible videos."""

    type = serializers.CharField(source="block_type.label", read_only=True)
    videos = serializers.SerializerMethodField()

    class Meta:
        """Define the fields exposed for a block."""

        model = Block
        fields = [
            "id",
            "title",
            "type",
            "max_items",
            "configuration",
            "videos",
        ]
        read_only_fields = ["id"]

    @extend_schema_field(VideoSummarySerializer(many=True))
    def get_videos(self, block):
        """Return the block's visible videos, respecting its type and item limit."""
        request = self.context.get("request")
        user = request.user if request is not None else AnonymousUser()
        visible_videos = Video.objects.visible_for(user)
        if request is not None:
            visible_videos = visible_videos.filter(sites=get_current_site(request))

        if block.block_type.label == "latest_videos":
            videos = visible_videos.order_by("-created_at")[: block.max_items]
        else:
            associations = (
                block.blockvideo_set.filter(video__in=visible_videos)
                .select_related("video")
                .order_by("position")[: block.max_items]
            )
            videos = [association.video for association in associations]

        return VideoSummarySerializer(videos, many=True).data
