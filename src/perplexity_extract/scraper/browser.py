"""Browser management for web scraping."""

import logging
from typing import TYPE_CHECKING

from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.firefox.service import Service as FirefoxService

if TYPE_CHECKING:
    from selenium.webdriver.chrome.webdriver import WebDriver

    from perplexity_extract.models.settings import Settings

logger = logging.getLogger(__name__)


class BrowserManager:
    """Manage browser instance for web scraping."""

    def __init__(self, settings: "Settings") -> None:
        """Initialize browser manager."""
        self.settings = settings
        self.driver: WebDriver | None = None

    def __enter__(self) -> "WebDriver":
        """Context manager entry."""
        return self.create_driver()

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:  # type: ignore[no-untyped-def]
        """Context manager exit."""
        self.quit()

    def create_driver(self) -> "WebDriver":
        """Create and configure WebDriver instance."""
        if self.settings.browser_type == "chrome":
            self.driver = self._create_chrome_driver()
        elif self.settings.browser_type == "firefox":
            self.driver = self._create_firefox_driver()
        else:
            msg = f"Unsupported browser type: {self.settings.browser_type}"
            raise ValueError(msg)

        logger.info(f"🌐 Created {self.settings.browser_type} browser instance")
        return self.driver

    def _create_chrome_driver(self) -> "WebDriver":
        """Create Chrome WebDriver with optimized settings."""
        options = ChromeOptions()

        # Basic options
        if self.settings.browser_headless:
            options.add_argument("--headless=new")  # Use new headless mode
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")
        options.add_argument("--disable-web-security")
        options.add_argument("--disable-features=VizDisplayCompositor")
        
        # Additional stability options
        options.add_argument("--disable-background-timer-throttling")
        options.add_argument("--disable-backgrounding-occluded-windows")
        options.add_argument("--disable-renderer-backgrounding")
        
        # Anti-detection settings
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False)
        options.add_argument("--disable-blink-features=AutomationControlled")

        # Performance optimizations
        options.add_argument("--disable-extensions")
        options.add_argument("--disable-plugins")
        options.add_argument("--disable-images")
        # Note: JavaScript is needed for Perplexity, so not disabled
        options.add_argument("--disable-default-apps")

        # User agent
        options.add_argument(
            "--user-agent=Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
            "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        )

        # Window size
        options.add_argument("--window-size=1920,1080")

        # Download and session settings
        if self.settings.cache_dir:
            # Use persistent user data directory to save login
            user_data_dir = self.settings.cache_dir / "chrome_profile"
            user_data_dir.mkdir(parents=True, exist_ok=True)
            options.add_argument(f"--user-data-dir={user_data_dir}")
            
            prefs = {
                "download.default_directory": str(self.settings.cache_dir),
                "download.prompt_for_download": False,
                "download.directory_upgrade": True,
                "safebrowsing.enabled": True,
            }
            options.add_experimental_option("prefs", prefs)

        # Service configuration
        service = None
        if self.settings.chromedriver_path:
            service = ChromeService(executable_path=self.settings.chromedriver_path)

        return webdriver.Chrome(service=service, options=options)

    def _create_firefox_driver(self) -> "WebDriver":
        """Create Firefox WebDriver with optimized settings."""
        options = FirefoxOptions()

        # Basic options
        if self.settings.browser_headless:
            options.add_argument("--headless")

        # Performance optimizations
        options.set_preference("dom.webdriver.enabled", False)
        options.set_preference("useAutomationExtension", False)
        options.set_preference("general.useragent.override",
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:109.0) Gecko/20100101 Firefox/120.0",
        )

        # Disable images and other content for speed
        options.set_preference("permissions.default.image", 2)
        options.set_preference("dom.ipc.plugins.enabled.libflashplayer.so", False)

        # Download settings
        if self.settings.cache_dir:
            options.set_preference("browser.download.folderList", 2)
            options.set_preference("browser.download.dir", str(self.settings.cache_dir))
            options.set_preference("browser.download.useDownloadDir", True)

        service = FirefoxService()
        return webdriver.Firefox(service=service, options=options)

    def quit(self) -> None:
        """Quit the browser driver."""
        if self.driver:
            try:
                self.driver.quit()
                logger.info("🔚 Browser closed")
            except Exception as e:
                logger.warning(f"⚠️ Error closing browser: {e}")
            finally:
                self.driver = None

    def get_driver(self) -> "WebDriver":
        """Get current driver instance."""
        if not self.driver:
            return self.create_driver()
        return self.driver
