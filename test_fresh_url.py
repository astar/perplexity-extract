#!/usr/bin/env python3
"""Test fresh thread extraction with longer waits."""

import time
from perplexity_extract.models.settings import settings
from perplexity_extract.scraper.browser import BrowserManager
from perplexity_extract.auth.google_auth import GoogleAuthenticator

def test_fresh_url():
    """Test with a fresh URL and longer waits."""
    # Use saved profile for persistent cookies
    settings.browser_headless = False
    
    url = "https://www.perplexity.ai/search/co-to-je-najdi-jak-moc-dobre-a-kmlawb48SN6mR2Hr86bFQw"
    
    with BrowserManager(settings) as driver:
        # Manual login first
        auth = GoogleAuthenticator(driver, settings.login_timeout, manual_mode=True)
        if not auth.login():
            print("❌ Login failed")
            return
            
        print("✅ Login successful, now navigating to thread...")
        
        # Navigate to the specific thread
        driver.get(url)
        print("⏳ Waiting for Cloudflare to pass...")
        time.sleep(20)  # Wait longer for Cloudflare
        
        print(f"📍 Current URL: {driver.current_url}")
        print(f"📄 Page title: {driver.title}")
        
        # Try to scroll and interact to bypass Cloudflare
        for i in range(5):
            try:
                driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
                time.sleep(3)
                print(f"🔄 Scroll attempt {i+1}")
                
                # Check if page loaded
                if "Just a moment" not in driver.title:
                    print("✅ Page loaded successfully!")
                    break
                    
            except Exception as e:
                print(f"⚠️ Scroll error: {e}")
        
        # Get final page content
        page_source = driver.page_source
        print(f"📝 Final page source length: {len(page_source)} characters")
        
        # Check for actual content keywords
        keywords = ["Cissus Power", "Planet Ayurveda", "ayurvédský", "Hadjod"]
        found_keywords = [kw for kw in keywords if kw in page_source]
        print(f"🔍 Found keywords: {found_keywords}")
        
        print("⏸️ Browser staying open for 30 seconds for inspection...")
        time.sleep(30)

if __name__ == "__main__":
    test_fresh_url()