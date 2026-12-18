"""Esup-Pod - Page API view."""

from django.shortcuts import get_object_or_404
from django.utils.translation import gettext_lazy as _
from drf_spectacular.utils import OpenApiParameter, OpenApiResponse, extend_schema
from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from src.apps.featured_video.models import Page
from src.apps.featured_video.serializers import PageSerializer


class PageViewSet(APIView):
    """Return one page and its active blocks by URL."""

    permission_classes = [permissions.AllowAny]

    @extend_schema(
        tags=["Pages"],
        summary="Retrieve a page by URL",
        description=(
            "Returns the page matching the required `url` query parameter, "
            "including its active blocks and visible videos."
        ),
        parameters=[
            OpenApiParameter(
                name="url",
                type=str,
                location=OpenApiParameter.QUERY,
                required=True,
                description="The page URL to retrieve, for example `/`.",
            )
        ],
        responses={
            200: PageSerializer,
            400: OpenApiResponse(description="The `url` query parameter is required."),
            404: OpenApiResponse(description="No page matches the given URL."),
        },
    )
    def get(self, request):
        """Return the page matching the required URL query parameter."""
        url = request.query_params.get("url")

        if not url:
            return Response(
                {"detail": _("The url query parameter is required.")},
                status=status.HTTP_400_BAD_REQUEST,
            )

        page = get_object_or_404(Page, url=url)
        serializer = PageSerializer(page, context={"request": request})
        return Response(serializer.data)
