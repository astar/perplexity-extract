"""Main extractor for Perplexity.ai conversations."""

import logging
import time
from datetime import datetime
from typing import TYPE_CHECKING

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from perplexity_extract.auth.google_auth import GoogleAuthenticator
from perplexity_extract.models.conversation import ConversationThread
from perplexity_extract.parser.thread_parser import ThreadParser
from perplexity_extract.scraper.browser import BrowserManager

if TYPE_CHECKING:
    from perplexity_extract.models.settings import Settings

logger = logging.getLogger(__name__)


class PerplexityExtractor:
    """Main extractor class for Perplexity.ai conversations."""

    def __init__(self, settings: "Settings", manual_login: bool = False) -> None:
        """Initialize extractor with settings."""
        self.settings = settings
        self.browser_manager = BrowserManager(settings)
        self.parser = ThreadParser()
        self.extracted_count = 0
        self.manual_login = manual_login

    def extract_conversations(
        self,
        date_from: datetime | None = None,
        date_to: datetime | None = None,
    ) -> list[ConversationThread]:
        """Extract conversations from Perplexity Library."""
        logger.info("🚀 Starting Perplexity conversation extraction...")

        with self.browser_manager as driver:
            # Authenticate
            auth = GoogleAuthenticator(driver, self.settings.login_timeout, self.manual_login)
            if not auth.login():
                msg = "Failed to authenticate with Perplexity"
                raise RuntimeError(msg)

            # Get thread URLs from library
            thread_urls = self._get_library_thread_urls(driver, date_from, date_to)
            logger.info(f"📚 Found {len(thread_urls)} threads to extract")

            if not thread_urls:
                logger.info("ℹ️ No threads found matching criteria")
                return []

            # Extract threads
            threads = []
            for i, url in enumerate(thread_urls[: self.settings.max_threads_per_run], 1):
                try:
                    logger.info(f"📖 Extracting thread {i}/{len(thread_urls)}: {url}")
                    thread = self._extract_thread_content(driver, url)

                    if thread:
                        threads.append(thread)
                        self._save_thread(thread)
                        self.extracted_count += 1
                        logger.info(f"✅ Saved: {thread.export_filename}")

                    # Delay between requests
                    if i < len(thread_urls):
                        time.sleep(self.settings.delay_between_threads)

                except Exception as e:
                    logger.error(f"❌ Failed to extract {url}: {e}")
                    continue

            logger.info(f"🎉 Extraction complete! {self.extracted_count} threads saved")
            return threads

    def extract_single_thread(self, url: str) -> ConversationThread:
        """Extract a single thread by URL."""
        logger.info(f"📖 Extracting single thread: {url}")

        with self.browser_manager as driver:
            # Authenticate
            auth = GoogleAuthenticator(driver, self.settings.login_timeout, self.manual_login)
            if not auth.login():
                msg = "Failed to authenticate with Perplexity"
                raise RuntimeError(msg)

            thread = self._extract_thread_content(driver, url)
            if not thread:
                msg = f"Failed to extract thread content from {url}"
                raise RuntimeError(msg)

            return thread

    def _get_library_thread_urls(
        self,
        driver,  # type: ignore[no-untyped-def]
        date_from: datetime | None = None,
        date_to: datetime | None = None,
    ) -> list[str]:
        """Get all thread URLs from library page."""
        try:
            driver.get(self.settings.perplexity_library_url)
            time.sleep(3)

            # Wait for library content to load
            wait = WebDriverWait(driver, self.settings.page_load_timeout)

            thread_urls = []
            scroll_attempts = 0
            max_scroll_attempts = 20

            while scroll_attempts < max_scroll_attempts:
                # Look for thread links
                try:
                    # Try different selectors for thread links
                    thread_selectors = [
                        "a[href*='/search/']",
                        "a[href*='/t/']", 
                        "[data-testid='thread-item'] a",
                        ".thread-item a",
                        "div[role='button'][onclick*='thread']",
                        "a[class*='thread']",
                        "div[class*='thread'] a",
                        "article a",
                        "[role='listitem'] a",
                    ]

                    current_urls = []
                    for selector in thread_selectors:
                        try:
                            elements = driver.find_elements(By.CSS_SELECTOR, selector)
                            for element in elements:
                                href = element.get_attribute("href")
                                if href and (
                                    "/search/" in href or "/t/" in href
                                ) and href not in thread_urls:
                                    current_urls.append(href)
                        except Exception:
                            continue

                    # If we found new URLs, add them
                    if current_urls:
                        thread_urls.extend(current_urls)
                        logger.info(f"📚 Found {len(current_urls)} new threads (total: {len(thread_urls)})")

                    # Scroll down to load more
                    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
                    time.sleep(2)

                    # Check if we've loaded more content
                    new_height = driver.execute_script("return document.body.scrollHeight")
                    if scroll_attempts > 0 and len(current_urls) == 0:
                        # No new threads found, probably reached end
                        break

                    scroll_attempts += 1

                except TimeoutException:
                    logger.warning("⏱️ Timeout waiting for library content")
                    break

            # Filter by date if specified
            if date_from or date_to:
                thread_urls = self._filter_urls_by_date(driver, thread_urls, date_from, date_to)

            return list(set(thread_urls))  # Remove duplicates

        except Exception as e:
            logger.error(f"❌ Error getting library URLs: {e}")
            return []

    def _filter_urls_by_date(
        self,
        driver,  # type: ignore[no-untyped-def]
        urls: list[str],
        date_from: datetime | None,
        date_to: datetime | None,
    ) -> list[str]:
        """Filter thread URLs by date range (basic implementation)."""
        # This is a simplified implementation
        # In practice, you'd need to visit each thread or parse metadata
        logger.info(f"📅 Filtering {len(urls)} URLs by date range...")

        # For now, return all URLs
        # TODO: Implement proper date filtering by parsing thread metadata
        return urls

    def _extract_thread_content(self, driver, url: str) -> ConversationThread | None:  # type: ignore[no-untyped-def]
        """Extract content from a single thread."""
        try:
            driver.get(url)
            time.sleep(3)

            # Wait for thread content to load
            wait = WebDriverWait(driver, self.settings.page_load_timeout)

            # Get page content
            page_source = driver.page_source

            # Parse with ThreadParser
            thread = self.parser.parse_thread_page(page_source, url)

            return thread

        except Exception as e:
            logger.error(f"❌ Error extracting thread {url}: {e}")
            return None

    def _save_thread(self, thread: ConversationThread) -> None:
        """Save thread to file."""
        try:
            # Create output directory structure
            output_path = self.settings.output_dir

            if self.settings.group_by_date and thread.created_at:
                date_dir = output_path / thread.created_at.strftime("%Y-%m-%d")
                date_dir.mkdir(parents=True, exist_ok=True)
                output_path = date_dir

            # Save markdown file
            file_path = output_path / thread.export_filename

            # Skip if file exists and setting is enabled
            if self.settings.skip_existing_files and file_path.exists():
                logger.info(f"⏭️ Skipping existing file: {file_path.name}")
                return

            file_path.write_text(thread.to_markdown(), encoding="utf-8")

            # Save JSON if requested
            if self.settings.export_format in ("json", "both"):
                json_path = file_path.with_suffix(".json")
                json_path.write_text(thread.model_dump_json(indent=2), encoding="utf-8")

        except Exception as e:
            logger.error(f"❌ Error saving thread {thread.id}: {e}")
            raise
