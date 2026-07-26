"""Parser for Perplexity thread content from HTML."""

import logging
import re
from datetime import datetime
from typing import Any
from urllib.parse import urlparse

from bs4 import BeautifulSoup

from perplexity_extract.models.conversation import ConversationThread
from perplexity_extract.models.conversation import Message
from perplexity_extract.models.conversation import MessageRole
from perplexity_extract.models.conversation import Source

logger = logging.getLogger(__name__)


class ThreadParser:
    """Parse Perplexity thread HTML content into structured data."""

    def __init__(self) -> None:
        """Initialize parser."""

    def parse_thread_page(self, html: str, url: str) -> ConversationThread | None:
        """Parse a complete thread page."""
        try:
            soup = BeautifulSoup(html, "html.parser")

            # Extract basic metadata
            thread_id = self._extract_thread_id(url, soup)
            title = self._extract_title(soup)
            created_at = self._extract_created_date(soup)

            # Extract messages
            messages = self._extract_messages(soup)

            if not messages:
                logger.warning(f"⚠️ No messages found in thread {url}")
                return None

            thread = ConversationThread(
                id=thread_id,
                title=title,
                messages=messages,
                created_at=created_at,
                url=url,
                metadata={"parser_version": "1.0"},
            )

            logger.info(f"📖 Parsed thread: {title} ({len(messages)} messages)")
            return thread

        except Exception as e:
            logger.error(f"❌ Error parsing thread {url}: {e}")
            return None

    def _extract_thread_id(self, url: str, soup: BeautifulSoup) -> str:
        """Extract thread ID from URL or page content."""
        # Try to extract from URL
        if "/search/" in url:
            # URL like: https://www.perplexity.ai/search/THREAD_ID
            path_parts = urlparse(url).path.split("/")
            if len(path_parts) >= 3:
                return path_parts[2]
        elif "/t/" in url:
            # URL like: https://www.perplexity.ai/t/THREAD_ID
            path_parts = urlparse(url).path.split("/")
            if len(path_parts) >= 3:
                return path_parts[2]

        # Try to extract from page metadata
        meta_elements = soup.find_all("meta", {"property": re.compile(r"og:|twitter:")})
        for meta in meta_elements:
            content = meta.get("content", "")
            if "perplexity.ai" in content and ("search" in content or "/t/" in content):
                # Extract ID from meta content URL
                match = re.search(r"/(search|t)/([a-zA-Z0-9\-_]+)", content)
                if match:
                    return match.group(2)

        # Fallback: generate ID from URL
        return url.split("/")[-1] or "unknown"

    def _extract_title(self, soup: BeautifulSoup) -> str:
        """Extract thread title from page."""
        # Try page title first
        title_tag = soup.find("title")
        if title_tag:
            title = title_tag.get_text(strip=True)
            # Remove Perplexity suffix
            title = re.sub(r" - Perplexity.*$", "", title)
            if title and title != "Perplexity":
                return title

        # Try h1 elements
        h1_tags = soup.find_all("h1")
        for h1 in h1_tags:
            text = h1.get_text(strip=True)
            if text and len(text) > 3:
                return text

        # Try to find first user question as title
        messages = self._extract_messages(soup)
        if messages and messages[0].role == MessageRole.USER:
            # Use first 100 chars of first question
            title = messages[0].content[:100]
            if len(messages[0].content) > 100:
                title += "..."
            return title

        return "Untitled Thread"

    def _extract_created_date(self, soup: BeautifulSoup) -> datetime | None:
        """Extract creation date from page metadata."""
        # Try meta tags
        date_selectors = [
            'meta[property="article:published_time"]',
            'meta[name="date"]',
            'meta[property="og:updated_time"]',
            "time[datetime]",
        ]

        for selector in date_selectors:
            element = soup.select_one(selector)
            if element:
                date_str = element.get("content") or element.get("datetime")
                if date_str:
                    try:
                        return datetime.fromisoformat(date_str.replace("Z", "+00:00"))
                    except ValueError:
                        continue

        # Try to parse date from visible text
        date_patterns = [
            r"\b(\d{1,2})/(\d{1,2})/(\d{4})\b",  # MM/DD/YYYY
            r"\b(\d{4})-(\d{1,2})-(\d{1,2})\b",  # YYYY-MM-DD
            r"\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\s+(\d{1,2}),?\s+(\d{4})\b",  # Month DD, YYYY
        ]

        text_content = soup.get_text()
        for pattern in date_patterns:
            match = re.search(pattern, text_content)
            if match:
                try:
                    # This is a basic implementation
                    # You'd need more sophisticated date parsing
                    return datetime.now()  # Placeholder
                except ValueError:
                    continue

        return None

    def _extract_messages(self, soup: BeautifulSoup) -> list[Message]:
        """Extract messages from thread page."""
        messages = []

        # Common selectors for message containers
        message_selectors = [
            "[data-testid*='message']",
            "[class*='message']",
            "[class*='conversation']",
            ".user-message, .assistant-message",
            "[role='message']",
        ]

        message_containers = []
        for selector in message_selectors:
            containers = soup.select(selector)
            if containers:
                message_containers.extend(containers)
                break

        # If no structured messages found, try to parse text content
        if not message_containers:
            return self._extract_messages_from_text(soup)

        for container in message_containers:
            try:
                # Determine role
                role = self._determine_message_role(container)

                # Extract content
                content = self._extract_message_content(container)
                if not content:
                    continue

                # Extract sources (for assistant messages)
                sources = []
                if role == MessageRole.ASSISTANT:
                    sources = self._extract_sources(container)

                message = Message(
                    role=role,
                    content=content,
                    sources=sources,
                )
                messages.append(message)

            except Exception as e:
                logger.warning(f"⚠️ Error parsing message container: {e}")
                continue

        return messages

    def _extract_messages_from_text(self, soup: BeautifulSoup) -> list[Message]:
        """Extract messages from unstructured text content."""
        messages = []

        # Get main content text
        # Remove script and style elements
        for script in soup(["script", "style", "nav", "header", "footer"]):
            script.decompose()

        text_content = soup.get_text()

        # Split on common conversation patterns
        patterns = [
            r"\n\n(?=\w)",  # Double newlines
            r"\n(?=[A-Z][a-z]+:)",  # Lines starting with "Name:"
            r"(?<=\?)\s*\n\n(?=[A-Z])",  # Question followed by answer
        ]

        sections = [text_content]
        for pattern in patterns:
            new_sections = []
            for section in sections:
                new_sections.extend(re.split(pattern, section))
            sections = new_sections

        # Process sections
        current_role = MessageRole.USER
        for section in sections:
            content = section.strip()
            if len(content) < 10:  # Skip very short content
                continue

            # Heuristics to determine if this is a question or answer
            if content.endswith("?") or any(
                content.lower().startswith(word)
                for word in ["what", "how", "why", "where", "when", "can", "is", "do"]
            ):
                current_role = MessageRole.USER
            else:
                current_role = MessageRole.ASSISTANT

            message = Message(role=current_role, content=content)
            messages.append(message)

            # Alternate roles
            current_role = MessageRole.ASSISTANT if current_role == MessageRole.USER else MessageRole.USER

        return messages

    def _determine_message_role(self, container: Any) -> MessageRole:  # noqa: ANN401
        """Determine if message is from user or assistant."""
        # Check class names
        classes = container.get("class", [])
        class_str = " ".join(classes) if classes else ""

        if any(term in class_str.lower() for term in ["user", "human", "question"]):
            return MessageRole.USER
        if any(term in class_str.lower() for term in ["assistant", "bot", "ai", "answer", "response"]):
            return MessageRole.ASSISTANT

        # Check data attributes
        for attr, value in container.attrs.items():
            if isinstance(value, str) and any(
                term in value.lower() for term in ["user", "human", "question"]
            ):
                return MessageRole.USER
            if isinstance(value, str) and any(
                term in value.lower() for term in ["assistant", "bot", "ai", "answer"]
            ):
                return MessageRole.ASSISTANT

        # Default heuristic: if contains sources or references, likely assistant
        if container.find_all("a", href=True) or "source" in container.get_text().lower():
            return MessageRole.ASSISTANT

        # If starts with question word, likely user
        text = container.get_text(strip=True).lower()
        if text.startswith(("what", "how", "why", "where", "when", "can", "is", "do")):
            return MessageRole.USER

        return MessageRole.USER  # Default

    def _extract_message_content(self, container: Any) -> str:  # noqa: ANN401
        """Extract clean text content from message container."""
        # Remove source/reference elements first
        container_copy = container.__copy__()

        # Remove elements that are likely sources or metadata
        for elem in container_copy.find_all(["a", "cite", "sup", "small"]):
            if elem.get("href") or "source" in elem.get_text().lower():
                elem.decompose()

        # Get clean text
        content = container_copy.get_text(separator=" ", strip=True)

        # Clean up whitespace
        content = re.sub(r"\s+", " ", content)

        return content

    def _extract_sources(self, container: Any) -> list[Source]:  # noqa: ANN401
        """Extract source references from assistant message."""
        sources = []

        # Find all links in the container
        links = container.find_all("a", href=True)

        for i, link in enumerate(links, 1):
            href = link.get("href")
            text = link.get_text(strip=True)

            # Skip internal links
            if not href or href.startswith("#") or "perplexity.ai" in href:
                continue

            # Get snippet from surrounding context
            snippet = None
            parent = link.parent
            if parent:
                snippet_text = parent.get_text(strip=True)
                # Limit snippet length
                if len(snippet_text) > 200:
                    snippet = snippet_text[:200] + "..."
                else:
                    snippet = snippet_text

            source = Source(
                title=text or f"Source {i}",
                url=href,
                snippet=snippet,
                index=i,
            )
            sources.append(source)

        return sources
