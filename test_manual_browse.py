#!/usr/bin/env python3
"""Test manual browsing and then automatic extraction."""

import time
from perplexity_extract.models.settings import settings
from perplexity_extract.scraper.browser import BrowserManager

def test_manual_browse():
    """Manual browsing first, then extract."""
    settings.browser_headless = False
    
    with BrowserManager(settings) as driver:
        print("🌐 Browser opened. Please:")
        print("1. Navigate to perplexity.ai manually")
        print("2. Log in manually")
        print("3. Navigate to a thread you want to extract")
        print("⏰ Waiting 60 seconds for you to do this...")
        
        time.sleep(60)
        
        current_url = driver.current_url
        print(f"📍 Current URL: {current_url}")
        print(f"📄 Page title: {driver.title}")
        
        if "/search/" in current_url or "/t/" in current_url:
            print("✅ Looks like a valid thread URL!")
            
            # Now try extraction
            from perplexity_extract.parser.thread_parser import ThreadParser
            parser = ThreadParser()
            
            page_source = driver.page_source
            thread = parser.parse_thread_page(page_source, current_url)
            
            if thread:
                print(f"🎉 Successfully parsed thread: {thread.title}")
                print(f"📊 Found {len(thread.messages)} messages")
                
                # Save it
                markdown = thread.to_markdown()
                output_file = f"manual_extract_{thread.id[:8]}.md"
                
                with open(output_file, 'w', encoding='utf-8') as f:
                    f.write(markdown)
                
                print(f"💾 Saved to: {output_file}")
                
                # Show preview
                print("\n📝 Preview:")
                print(markdown[:500] + "...")
            else:
                print("❌ Failed to parse thread")
        else:
            print("❌ Not a valid thread URL")

if __name__ == "__main__":
    test_manual_browse()