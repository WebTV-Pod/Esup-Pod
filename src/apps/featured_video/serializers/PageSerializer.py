"""
Esup-Pod - Serializer for the Page model.
"""

from rest_framework import serializers
from drf_spectacular.utils import extend_schema_field

from src.apps.featured_video.models import Page
from src.apps.featured_video.serializers.BlockSerializer import (
    BlockSerializer,
    VideoSummarySerializer,
)


class PageBlockResponseSerializer(serializers.Serializer):
    """Schema for a block embedded in a page response."""

    id = serializers.IntegerField()
    title = serializers.CharField()
    type = serializers.CharField()
    position = serializers.IntegerField()
    max_items = serializers.IntegerField()
    configuration = serializers.JSONField()
    videos = VideoSummarySerializer(many=True)


class PageSerializer(serializers.ModelSerializer):
    """Serializer for the Page model."""

    blocks = serializers.SerializerMethodField()

    class Meta:
        """Define the fields exposed for a page."""

        model = Page
        fields = ["id", "title", "url", "blocks"]

    @extend_schema_field(PageBlockResponseSerializer(many=True))
    def get_blocks(self, page):
        """Return the page's active blocks ordered by their configured position."""
        page_blocks = (
            page.pageblock_set.filter(block__is_active=True)
            .select_related("block", "block__block_type")
            .order_by("position")
        )

        result = []
        for page_block in page_blocks:
            block_data = BlockSerializer(
                page_block.block,
                context=self.context,
            ).data
            result.append({**block_data, "position": page_block.position})

        return result
