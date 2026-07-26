"""Application settings with environment variable support."""

from pathlib import Path
from typing import Literal

from pydantic import Field
from pydantic import field_validator
from pydantic_settings import BaseSettings
from pydantic_settings import SettingsConfigDict


class Settings(BaseSettings):
    """Application settings with environment variable support."""

    # Application Info
    app_name: str = "perplexity-extract"
    debug: bool = False
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = "INFO"

    # Perplexity Configuration
    perplexity_base_url: str = "https://www.perplexity.ai"
    perplexity_library_url: str = "https://www.perplexity.ai/library"
    login_timeout: int = 30
    page_load_timeout: int = 15

    # File Paths
    output_dir: Path = Field(default_factory=lambda: Path.cwd() / "perplexity_export")
    cache_dir: Path = Field(
        default_factory=lambda: Path.home() / ".cache" / "perplexity-extract",
    )
    config_file: Path = Field(
        default_factory=lambda: Path.home() / ".config" / "perplexity-extract" / "config.yaml",
    )

    # Browser Configuration
    browser_headless: bool = True
    browser_type: Literal["chrome", "firefox"] = "chrome"
    chrome_binary_path: str | None = None
    chromedriver_path: str | None = None

    # Scraping Configuration
    max_threads_per_run: int = Field(default=100, ge=1, le=1000)
    delay_between_threads: float = Field(default=2.0, ge=0.5, le=10.0)
    retry_attempts: int = Field(default=3, ge=1, le=10)
    concurrent_tabs: int = Field(default=3, ge=1, le=10)

    # Export Configuration
    export_format: Literal["markdown", "json", "both"] = "markdown"
    include_metadata: bool = True
    group_by_date: bool = True

    # Feature Flags
    enable_progress_bar: bool = True
    enable_cache: bool = True
    skip_existing_files: bool = True

    model_config = SettingsConfigDict(
        env_file=".env",
        env_prefix="PERPLEXITY_",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    @field_validator("output_dir", "cache_dir", "config_file", mode="before")
    @classmethod
    def expand_path(cls, v: str | Path) -> Path:
        """Expand user and relative paths."""
        if isinstance(v, str):
            return Path(v).expanduser().resolve()
        return v.expanduser().resolve()

    def ensure_directories(self) -> None:
        """Create necessary directories."""
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        self.config_file.parent.mkdir(parents=True, exist_ok=True)


# Global settings instance
settings = Settings()
