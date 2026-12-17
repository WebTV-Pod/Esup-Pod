"""
Esup-Pod - Video application serializers.
"""

from .BlockSerializer import BlockSerializer
from .BlockTypeSerializer import BlockTypeSerializer
from .BlockVideoSerializer import BlockVideoSerializer
from .PageSerializer import PageSerializer
from .PageBlockSerializer import PageBlockSerializer
from .VideoSuggestionSerializer import VideoSuggestionSerializer

__all__ = [
    "BlockSerializer",
    "BlockTypeSerializer",
    "BlockVideoSerializer",
    "PageSerializer",
    "PageBlockSerializer",
    "VideoSuggestionSerializer",
]
