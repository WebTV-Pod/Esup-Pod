"""
Esup-Pod - Video share token helpers.

The frontend sends the share token in the `X-Video-Token` header. These helpers
validate it server-side so a valid token grants access to *its* video only.
"""

import uuid

from drf_spectacular.types import OpenApiTypes
from drf_spectacular.utils import OpenApiParameter

from src.apps.video.conf import video_settings
from src.apps.video.models import VideoAccessToken

SHARE_TOKEN_HEADER = "X-Video-Token"

# Documents the header in the Swagger/OpenAPI schema of the endpoints that honor it.
SHARE_TOKEN_OPENAPI_PARAMETER = OpenApiParameter(
    name=SHARE_TOKEN_HEADER,
    type=OpenApiTypes.UUID,
    location=OpenApiParameter.HEADER,
    required=False,
    description=(
        "Share token (`token` field of a VideoAccessToken, found in the `?token=` "
        "parameter of a share link or in the path of an embed link). When valid, "
        "active and not expired, it grants access to **its own video only**, even "
        "if the video is a draft, restricted, password-protected or limited to "
        "groups. An invalid token is ignored: the request is then handled as if no "
        "token was sent (typically 404 for an anonymous user)."
    ),
)


def extract_share_token(request) -> uuid.UUID | None:
    """Returns the share token sent with the request, or None if absent/malformed."""
    if not video_settings.use_video_access_token:
        return None
    raw = request.headers.get(SHARE_TOKEN_HEADER)
    if not raw:
        return None
    try:
        return uuid.UUID(raw.strip())
    except ValueError:
        return None


def share_token_video_ids(request):
    """
    Returns a queryset of video ids unlocked by the request's share token,
    or None when the request carries no usable token.
    """
    token = extract_share_token(request)
    if token is None:
        return None
    return VideoAccessToken.objects.valid().filter(token=token).values("video_id")


def has_valid_share_token(request, video) -> bool:
    """True if the request carries an active, non-expired token for this video."""
    video_ids = share_token_video_ids(request)
    return video_ids is not None and video_ids.filter(video_id=video.pk).exists()
