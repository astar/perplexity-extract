"""Test configuration and fixtures."""

from pathlib import Path
from unittest.mock import Mock

import pytest

from perplexity_extract.models.settings import Settings


@pytest.fixture
def temp_dir(tmp_path: Path) -> Path:
    """Provide a temporary directory for tests."""
    return tmp_path


@pytest.fixture
def test_settings(temp_dir: Path) -> Settings:
    """Provide test settings."""
    return Settings(
        debug=True,
        output_dir=temp_dir / "output",
        cache_dir=temp_dir / "cache",
        browser_headless=True,
        max_threads_per_run=5,
    )


@pytest.fixture
def mock_driver():
    """Mock Selenium WebDriver for testing."""
    driver = Mock()
    driver.get.return_value = None
    driver.page_source = "<html><body>Test content</body></html>"
    driver.current_url = "https://www.perplexity.ai/test"
    return driver


@pytest.fixture
def sample_html() -> str:
    """Sample HTML content for testing parser."""
    return """
    <html>
        <head>
            <title>Test Thread - Perplexity</title>
        </head>
        <body>
            <div class="user-message">What is Python?</div>
            <div class="assistant-message">
                Python is a high-level programming language.
                <a href="https://python.org">Official Python Site</a>
            </div>
        </body>
    </html>
    """
