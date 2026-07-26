"""Models for Perplexity conversation data."""

from datetime import datetime
from enum import Enum
from typing import Any

from pydantic import BaseModel
from pydantic import Field


class MessageRole(str, Enum):
    """Message role enumeration."""

    USER = "user"
    ASSISTANT = "assistant"


class Source(BaseModel):
    """Source reference in a Perplexity response."""

    title: str
    url: str
    snippet: str | None = None
    index: int | None = None


class Message(BaseModel):
    """Individual message in a conversation thread."""

    role: MessageRole
    content: str
    timestamp: datetime | None = None
    sources: list[Source] = Field(default_factory=list)


class ConversationThread(BaseModel):
    """Complete conversation thread from Perplexity."""

    id: str
    title: str
    messages: list[Message] = Field(default_factory=list)
    created_at: datetime | None = None
    updated_at: datetime | None = None
    url: str | None = None
    metadata: dict[str, Any] = Field(default_factory=dict)

    @property
    def filename_safe_title(self) -> str:
        """Generate a filename-safe version of the title."""
        import re

        # Remove invalid filename characters
        safe_title = re.sub(r'[<>:"/\\|?*]', "", self.title)
        # Replace spaces with underscores and limit length
        safe_title = safe_title.replace(" ", "_")
        return safe_title[:50] if len(safe_title) > 50 else safe_title

    @property
    def export_filename(self) -> str:
        """Generate export filename with date prefix."""
        date_prefix = ""
        if self.created_at:
            date_prefix = f"{self.created_at.strftime('%Y-%m-%d')}_"
        return f"{date_prefix}{self.filename_safe_title}_{self.id[:8]}.md"

    def to_markdown(self) -> str:
        """Convert thread to markdown format."""
        lines = []

        # Header with metadata
        lines.append(f"# {self.title}")
        lines.append("")
        if self.created_at:
            lines.append(f"**Created:** {self.created_at.strftime('%Y-%m-%d %H:%M:%S')}")
        if self.url:
            lines.append(f"**URL:** {self.url}")
        lines.append(f"**Thread ID:** {self.id}")
        lines.append("")
        lines.append("---")
        lines.append("")

        # Messages
        for i, message in enumerate(self.messages, 1):
            if message.role == MessageRole.USER:
                lines.append(f"## Question {i//2 + 1}")
                lines.append("")
                lines.append(message.content)
            else:
                lines.append(f"## Answer {i//2 + 1}")
                lines.append("")
                lines.append(message.content)

                # Add sources if present
                if message.sources:
                    lines.append("")
                    lines.append("### Sources")
                    lines.append("")
                    for source in message.sources:
                        source_line = f"- [{source.title}]({source.url})"
                        if source.snippet:
                            source_line += f" - {source.snippet}"
                        lines.append(source_line)

            lines.append("")

        return "\n".join(lines)
