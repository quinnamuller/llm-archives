import unittest
from unittest.mock import Mock, patch

import requests

import get_stories


class FetchFullContentTests(unittest.TestCase):
    def test_extracts_current_body_and_excludes_related_links(self):
        response = Mock()
        response.content = b"""
            <div class="articleContainer"><p><a href="/other">Related</a></p></div>
            <div id="dataContent">
                <p>First <a href="/source">linked</a> paragraph.</p>
                <h4>Section heading</h4>
                <p><a href="/related">Related story</a></p>
                <p>Last paragraph.</p>
            </div>
        """
        with patch.object(get_stories.SESSION, "get", return_value=response):
            self.assertEqual(
                get_stories.fetch_full_content("https://example.com/story"),
                "First linked paragraph.\n\nSection heading\n\nLast paragraph.",
            )

    def test_extracts_older_layout(self):
        response = Mock()
        response.content = b'<div class="articleContainer"><p>Older story.</p></div>'
        with patch.object(get_stories.SESSION, "get", return_value=response):
            self.assertEqual(
                get_stories.fetch_full_content("https://example.com/story"), "Older story."
            )

    def test_reports_missing_content_and_request_failure(self):
        response = Mock()
        response.content = b"<html><body>No article</body></html>"
        with patch.object(get_stories.SESSION, "get", return_value=response), patch("builtins.print") as output:
            self.assertEqual(get_stories.fetch_full_content("https://example.com/story"), "")
            output.assert_called()
        with patch.object(get_stories.SESSION, "get", side_effect=requests.RequestException("offline")), patch("builtins.print") as output:
            self.assertEqual(get_stories.fetch_full_content("https://example.com/story"), "")
            output.assert_called()


class ScrapeCategoryTests(unittest.TestCase):
    def setUp(self):
        self.article = {"id": "story", "link": "https://example.com/story", "title": "Title"}
        self.story = {"summary": "Summary", "content": "Summary", "feed_categories": ["politics"]}

    def test_retries_saved_summary_and_preserves_categories(self):
        with patch.object(get_stories, "fetch_latest_article", return_value=self.article), patch.object(
            get_stories, "fetch_full_content", return_value="Full article"
        ) as fetch:
            self.assertTrue(get_stories.scrape_category("health", "feed", {"story": self.story}))
        fetch.assert_called_once_with(self.article["link"])
        self.assertEqual(self.story["content"], "Full article")
        self.assertEqual(self.story["feed_categories"], ["politics", "health"])

    def test_failed_retry_keeps_saved_content(self):
        with patch.object(get_stories, "fetch_latest_article", return_value=self.article), patch.object(
            get_stories, "fetch_full_content", return_value=""
        ):
            self.assertTrue(get_stories.scrape_category("politics", "feed", {"story": self.story}))
        self.assertEqual(self.story["content"], "Summary")

    def test_saved_full_text_is_not_downloaded_again(self):
        self.story["content"] = "Full article"
        with patch.object(get_stories, "fetch_latest_article", return_value=self.article), patch.object(
            get_stories, "fetch_full_content"
        ) as fetch:
            self.assertTrue(get_stories.scrape_category("politics", "feed", {"story": self.story}))
        fetch.assert_not_called()


if __name__ == "__main__":
    unittest.main()
