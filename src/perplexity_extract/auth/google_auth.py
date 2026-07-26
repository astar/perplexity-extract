"""Google OAuth authentication for Perplexity.ai."""

import logging
import time
from typing import TYPE_CHECKING

from selenium.common.exceptions import NoSuchElementException
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

if TYPE_CHECKING:
    from selenium.webdriver.chrome.webdriver import WebDriver

logger = logging.getLogger(__name__)


class GoogleAuthenticator:
    """Handle Google OAuth authentication for Perplexity.ai."""

    def __init__(self, driver: "WebDriver", timeout: int = 30, manual_mode: bool = False) -> None:
        """Initialize authenticator with WebDriver instance."""
        self.driver = driver
        self.timeout = timeout
        self.manual_mode = manual_mode

    def login(self) -> bool:
        """Perform Google OAuth login flow."""
        try:
            if self.manual_mode:
                return self._manual_login()
            
            logger.info("🔐 Starting Google authentication...")

            # Navigate to Perplexity main page
            self.driver.get("https://www.perplexity.ai")
            time.sleep(2)

            # Look for sign in button
            try:
                # Try different selectors for sign in
                sign_in_selectors = [
                    "button[aria-label*='Sign in']",
                    "button[data-testid*='login']",
                    "a[href*='login']",
                    "button:contains('Sign in')",
                    "[data-cy='sign-in']",
                ]

                sign_in_button = None
                for selector in sign_in_selectors:
                    try:
                        if "contains" in selector:
                            # XPath for text content
                            sign_in_button = self.driver.find_element(
                                By.XPATH, "//button[contains(text(), 'Sign in')]",
                            )
                        else:
                            sign_in_button = self.driver.find_element(By.CSS_SELECTOR, selector)
                        if sign_in_button and sign_in_button.is_displayed():
                            break
                    except NoSuchElementException:
                        continue

                if not sign_in_button:
                    logger.warning("⚠️ Could not find sign in button, trying direct library access")
                    # Log page source for debugging
                    logger.debug(f"Page title: {self.driver.title}")
                    logger.debug(f"Current URL: {self.driver.current_url}")
                    return self._try_direct_library_access()

                sign_in_button.click()
                logger.info("🎯 Clicked sign in button")
                time.sleep(2)

            except Exception as e:
                logger.warning(f"⚠️ Error finding sign in button: {e}")
                return self._try_direct_library_access()

            # Look for Google sign in option
            try:
                google_selectors = [
                    "button[aria-label*='Google']",
                    "button:contains('Continue with Google')",
                    "button:contains('Google')",
                    "[data-provider='google']",
                ]

                google_button = None
                for selector in google_selectors:
                    try:
                        if "contains" in selector:
                            text = selector.split("'")[1]
                            google_button = self.driver.find_element(
                                By.XPATH, f"//button[contains(text(), '{text}')]",
                            )
                        else:
                            google_button = self.driver.find_element(By.CSS_SELECTOR, selector)
                        if google_button and google_button.is_displayed():
                            break
                    except NoSuchElementException:
                        continue

                if google_button:
                    google_button.click()
                    logger.info("🎯 Clicked Google sign in button")
                    time.sleep(3)
                else:
                    logger.error("❌ Could not find Google sign in button")
                    return False

            except Exception as e:
                logger.error(f"❌ Error with Google sign in: {e}")
                return False

            # Wait for Google OAuth flow
            return self._handle_google_oauth()

        except Exception as e:
            logger.error(f"❌ Login failed: {e}")
            return False

    def _handle_google_oauth(self) -> bool:
        """Handle the Google OAuth flow in popup or redirect."""
        try:
            logger.info("⏳ Waiting for Google authentication...")

            # Wait for either successful login or Google auth page
            wait = WebDriverWait(self.driver, self.timeout)

            # Check if we're redirected to Google
            if "accounts.google.com" in self.driver.current_url:
                logger.info("🔄 Redirected to Google OAuth page")

                # Wait for user to complete OAuth (they need to login manually)
                logger.info("👤 Please complete Google authentication in the browser...")

                # Wait for redirect back to Perplexity
                start_time = time.time()
                while time.time() - start_time < self.timeout:
                    if "perplexity.ai" in self.driver.current_url:
                        logger.info("🔄 Redirected back to Perplexity")
                        break
                    time.sleep(1)
                else:
                    logger.error("⏱️ Timeout waiting for OAuth completion")
                    return False

            # Verify successful login by checking for user-specific elements
            time.sleep(3)
            return self._verify_login()

        except TimeoutException:
            logger.error("⏱️ Timeout during Google OAuth")
            return False
        except Exception as e:
            logger.error(f"❌ Error during OAuth: {e}")
            return False

    def _verify_login(self) -> bool:
        """Verify that login was successful."""
        try:
            # Try to access library page
            self.driver.get("https://www.perplexity.ai/library")
            time.sleep(3)

            # Check for indicators of successful login
            login_indicators = [
                "//div[contains(@class, 'thread')]",  # Thread elements
                "//button[contains(text(), 'New Thread')]",  # New thread button
                "//*[contains(@class, 'library')]",  # Library container
                "//div[@data-testid='thread-item']",  # Thread items
            ]

            for indicator in login_indicators:
                try:
                    element = self.driver.find_element(By.XPATH, indicator)
                    if element:
                        logger.info("✅ Login verified - found user content")
                        return True
                except NoSuchElementException:
                    continue

            # If no indicators found, check URL
            if "library" in self.driver.current_url:
                logger.info("✅ Login likely successful - at library page")
                return True

            logger.warning("⚠️ Login status unclear")
            return False

        except Exception as e:
            logger.error(f"❌ Error verifying login: {e}")
            return False

    def _try_direct_library_access(self) -> bool:
        """Try to access library directly (user might already be logged in)."""
        try:
            logger.info("🔗 Trying direct library access...")
            self.driver.get("https://www.perplexity.ai/library")
            time.sleep(3)

            # If we can access library content, user is likely logged in
            return self._verify_login()

        except Exception as e:
            logger.error(f"❌ Direct library access failed: {e}")
            return False

    def _manual_login(self) -> bool:
        """Manual login mode where user completes authentication manually."""
        try:
            logger.info("🔐 Starting manual authentication mode...")
            
            # Navigate to Perplexity main page
            self.driver.get("https://www.perplexity.ai")
            time.sleep(3)
            
            # Try to handle cookies dialog automatically
            self._handle_cookies_dialog()
            
            # Give user instructions
            logger.info("👤 Please log in to Perplexity.ai manually in the browser window:")
            logger.info("   1. Accept cookies if prompted")
            logger.info("   2. Click 'Sign In' if needed")
            logger.info("   3. Select 'Continue with Google' (ignore 'browser not secure' warning)")
            logger.info("   4. Complete the Google OAuth flow")
            logger.info("   5. Wait for redirect back to Perplexity")
            logger.info("⏰ Waiting 90 seconds for you to complete login...")
            
            # Wait for login completion
            time.sleep(90)
            
            # Verify login worked
            return self._verify_login()
            
        except KeyboardInterrupt:
            logger.info("🛑 Manual login cancelled by user")
            return False
        except Exception as e:
            logger.error(f"❌ Error during manual login: {e}")
            return False

    def _handle_cookies_dialog(self) -> bool:
        """Try to automatically handle cookies consent dialog."""
        try:
            # Common cookie button selectors
            cookie_selectors = [
                "button:contains('Accept')",
                "button:contains('Allow')",
                "button:contains('OK')",
                "[data-testid*='cookie'] button",
                "[id*='cookie'] button",
                "[class*='cookie'] button",
                "button[aria-label*='Accept']",
                ".cookie-banner button",
            ]
            
            for selector in cookie_selectors:
                try:
                    if "contains" in selector:
                        # XPath for text content
                        text = selector.split("'")[1]
                        element = self.driver.find_element(
                            By.XPATH, f"//button[contains(text(), '{text}')]"
                        )
                    else:
                        element = self.driver.find_element(By.CSS_SELECTOR, selector)
                    
                    if element and element.is_displayed():
                        element.click()
                        logger.info("🍪 Automatically accepted cookies")
                        time.sleep(1)
                        return True
                        
                except NoSuchElementException:
                    continue
            
            logger.debug("No cookies dialog found")
            return False
            
        except Exception as e:
            logger.debug(f"Error handling cookies: {e}")
            return False
