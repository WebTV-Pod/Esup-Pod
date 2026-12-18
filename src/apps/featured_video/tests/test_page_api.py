"""Esup-Pod - Tests for the public page API."""

from django.contrib.sites.models import Site
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from src.apps.featured_video.models import Block, BlockType, Page, PageBlock


class PageApiTests(APITestCase):
    """Verify page lookup, nested blocks, and API schema documentation."""

    def setUp(self):
        """Create a page with one featured-video block."""
        self.page = Page.objects.create(title="Accueil", url="/")
        block_type = BlockType.objects.create(code=1, label="featured_videos")
        self.block = Block.objects.create(
            title="Nos vidéos coups de cœur",
            block_type=block_type,
            max_items=6,
        )
        PageBlock.objects.create(page=self.page, block=self.block, position=1)
        self.site = Site.objects.get_current()

    def test_anonymous_request_returns_page_with_blocks(self):
        """Return the page and its block to an unauthenticated caller."""
        response = self.client.get(
            reverse("pages"),
            {"url": "/"},
            HTTP_HOST=self.site.domain,
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["id"], self.page.id)
        self.assertEqual(
            response.data["blocks"],
            [
                {
                    "id": self.block.id,
                    "title": "Nos vidéos coups de cœur",
                    "type": "featured_videos",
                    "position": 1,
                    "max_items": 6,
                    "configuration": {},
                    "videos": [],
                }
            ],
        )

    def test_missing_url_returns_bad_request(self):
        """Reject a request that does not provide the URL parameter."""
        response = self.client.get(reverse("pages"))

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_swagger_schema_documents_url_query_parameter(self):
        """Expose the required URL query parameter in the OpenAPI schema."""
        response = self.client.get(reverse("schema"))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        operation = response.data["paths"]["/api/pages/"]["get"]
        self.assertTrue(
            any(
                parameter["name"] == "url"
                and parameter["in"] == "query"
                and parameter["required"]
                for parameter in operation["parameters"]
            )
        )
