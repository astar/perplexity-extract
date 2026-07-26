"""Web scraping module for Perplexity.ai."""

from .browser import BrowserManager
from .extractor import PerplexityExtractor

__all__ = ["BrowserManager", "PerplexityExtractor"]
