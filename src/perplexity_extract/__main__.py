"""CLI entry point for perplexity-extract."""

import logging
import sys
from datetime import datetime
from pathlib import Path

import click
from rich.logging import RichHandler

from perplexity_extract import __version__
from perplexity_extract.models.settings import settings


def setup_logging(verbose: bool = False) -> None:
    """Configure logging with Rich handler."""
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format="%(message)s",
        datefmt="[%X]",
        handlers=[RichHandler(rich_tracebacks=True)],
    )


@click.group()
@click.version_option(__version__)
@click.option(
    "-v",
    "--verbose",
    is_flag=True,
    help="Enable verbose logging",
)
@click.option(
    "--config",
    type=click.Path(exists=True, path_type=Path),
    help="Configuration file path",
)
@click.option(
    "--output-dir",
    type=click.Path(path_type=Path),
    help="Output directory for exported files",
)
@click.pass_context
def cli(
    ctx: click.Context,
    verbose: bool,
    config: Path | None,
    output_dir: Path | None,
) -> None:
    """Extract Perplexity.ai conversation history to markdown files."""
    ctx.ensure_object(dict)
    setup_logging(verbose)

    # Update settings if provided
    if config:
        settings.config_file = config
    if output_dir:
        settings.output_dir = output_dir

    # Ensure directories exist
    settings.ensure_directories()


@cli.command()
@click.option(
    "--headless/--no-headless",
    default=True,
    help="Run browser in headless mode",
)
@click.option(
    "--browser",
    type=click.Choice(["chrome", "firefox"]),
    default="chrome",
    help="Browser to use for scraping",
)
@click.option(
    "--date-from",
    type=click.DateTime(formats=["%Y-%m-%d"]),
    help="Extract threads from this date onwards (YYYY-MM-DD)",
)
@click.option(
    "--date-to",
    type=click.DateTime(formats=["%Y-%m-%d"]),
    help="Extract threads up to this date (YYYY-MM-DD)",
)
@click.option(
    "--max-threads",
    type=int,
    default=100,
    help="Maximum number of threads to extract",
)
@click.option(
    "--manual-login",
    is_flag=True,
    help="Enable manual login with browser pause",
)
@click.option(
    "--dry-run",
    is_flag=True,
    help="Show what would be done without making changes",
)
def extract(
    headless: bool,
    browser: str,
    date_from: datetime | None,
    date_to: datetime | None,
    max_threads: int,
    manual_login: bool,
    dry_run: bool,
) -> None:
    """Extract conversation threads from Perplexity.ai Library."""
    from perplexity_extract.scraper.extractor import PerplexityExtractor

    # Update settings
    settings.browser_headless = headless if not manual_login else False
    settings.browser_type = browser  # type: ignore[assignment]
    settings.max_threads_per_run = max_threads

    if dry_run:
        click.echo("🔍 Dry run mode - no files will be created")
        click.echo(f"📂 Output directory: {settings.output_dir}")
        click.echo(f"🌐 Browser: {browser} ({'headless' if headless and not manual_login else 'visible'})")
        if date_from:
            click.echo(f"📅 Date from: {date_from.strftime('%Y-%m-%d')}")
        if date_to:
            click.echo(f"📅 Date to: {date_to.strftime('%Y-%m-%d')}")
        click.echo(f"🔢 Max threads: {max_threads}")
        if manual_login:
            click.echo("🔐 Manual login: enabled")
        return

    try:
        extractor = PerplexityExtractor(settings, manual_login=manual_login)
        extractor.extract_conversations(
            date_from=date_from,
            date_to=date_to,
        )
    except KeyboardInterrupt:
        click.echo("\n⚠️ Operation cancelled by user", err=True)
        sys.exit(1)
    except Exception as e:
        click.echo(f"❌ Error: {e}", err=True)
        sys.exit(1)


@cli.command()
@click.argument("thread_url", type=str)
@click.option(
    "--output-file",
    "-o",
    type=click.Path(path_type=Path),
    help="Output file path",
)
@click.option(
    "--manual-login",
    is_flag=True,
    help="Enable manual login with browser pause",
)
def single(thread_url: str, output_file: Path | None, manual_login: bool) -> None:
    """Extract a single thread by URL."""
    from perplexity_extract.scraper.extractor import PerplexityExtractor

    try:
        settings.browser_headless = not manual_login
        extractor = PerplexityExtractor(settings, manual_login=manual_login)
        thread = extractor.extract_single_thread(thread_url)

        output_path = output_file or settings.output_dir / thread.export_filename

        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(thread.to_markdown(), encoding="utf-8")

        click.echo(f"✅ Thread exported to: {output_path}")
    except Exception as e:
        click.echo(f"❌ Error: {e}", err=True)
        sys.exit(1)


@cli.command()
@click.option(
    "--headless/--no-headless",
    default=True,
    help="Run browser in headless mode",
)
@click.option(
    "--manual",
    is_flag=True,
    help="Manual login with browser pause",
)
def login(headless: bool, manual: bool) -> None:
    """Test Google authentication flow."""
    from perplexity_extract.auth.google_auth import GoogleAuthenticator
    from perplexity_extract.scraper.browser import BrowserManager

    try:
        settings.browser_headless = headless if not manual else False
        
        with BrowserManager(settings) as driver:
            auth = GoogleAuthenticator(driver, settings.login_timeout, manual_mode=manual)
            if auth.login():
                click.echo("✅ Login successful!")
            else:
                click.echo("❌ Login failed", err=True)
                sys.exit(1)
    except Exception as e:
        click.echo(f"❌ Error: {e}", err=True)
        sys.exit(1)


def main() -> None:
    """Main entry point."""
    try:
        cli()
    except KeyboardInterrupt:
        click.echo("\n⚠️ Operation cancelled.", err=True)
        sys.exit(1)
    except Exception as e:
        click.echo(f"❌ Unexpected error: {e}", err=True)
        sys.exit(1)


if __name__ == "__main__":
    main()