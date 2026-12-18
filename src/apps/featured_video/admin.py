"""Esup-Pod - Django admin configuration for featured video pages and blocks."""

from django.contrib import admin

from src.apps.featured_video.models import (
    Block,
    BlockType,
    BlockVideo,
    Page,
    PageBlock,
    VideoSuggestion,
)


class PageBlockInline(admin.TabularInline):
    """Add and order blocks from a page's admin form."""

    model = PageBlock
    autocomplete_fields = ("block",)
    extra = 0
    ordering = ("position",)
    show_change_link = True


class BlockVideoInline(admin.TabularInline):
    """Add and order videos from a block's admin form."""

    model = BlockVideo
    autocomplete_fields = ("video",)
    extra = 0
    ordering = ("position",)
    show_change_link = True


@admin.register(Page)
class PageAdmin(admin.ModelAdmin):
    """Admin configuration for pages and their block associations."""

    list_display = ("title", "url")
    search_fields = ("title", "url")
    inlines = (PageBlockInline,)


@admin.register(Block)
class BlockAdmin(admin.ModelAdmin):
    """Admin configuration for blocks and their associated videos."""

    list_display = ("title", "block_type", "max_items", "is_active")
    list_filter = ("is_active", "block_type")
    search_fields = ("title",)
    autocomplete_fields = ("block_type",)
    inlines = (BlockVideoInline,)


@admin.register(BlockType)
class BlockTypeAdmin(admin.ModelAdmin):
    """Admin configuration for block types."""

    list_display = ("code", "label")
    search_fields = ("label",)


@admin.register(PageBlock)
class PageBlockAdmin(admin.ModelAdmin):
    """Admin configuration for page-to-block associations."""

    list_display = ("page", "block", "position")
    list_filter = ("page",)
    search_fields = ("page__title", "block__title")
    autocomplete_fields = ("page", "block")


@admin.register(BlockVideo)
class BlockVideoAdmin(admin.ModelAdmin):
    """Admin configuration for block-to-video associations."""

    list_display = ("block", "video", "position", "is_highlighted")
    list_filter = ("is_highlighted",)
    search_fields = ("block__title", "video__title")
    autocomplete_fields = ("block", "video")


@admin.register(VideoSuggestion)
class VideoSuggestionAdmin(admin.ModelAdmin):
    """Admin configuration for video suggestions."""

    list_display = ("video", "date_suggestion")
    search_fields = ("video__title",)
    autocomplete_fields = ("video",)
    readonly_fields = ("date_suggestion",)
