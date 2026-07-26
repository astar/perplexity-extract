# Python Best Practices - Modern CLI Project Template

> Extracted from `ga-dns-simulator` project - A comprehensive guide for building modern, production-ready Python CLI applications.

## 🚀 Project Structure

### Recommended Layout
```
your-project/
├── src/
│   └── your_package/
│       ├── __init__.py          # Version from importlib.metadata
│       ├── __main__.py          # CLI entry point with Click
│       ├── models.py            # Pydantic models
│       ├── settings.py          # Pydantic settings
│       └── ...
├── tests/
│   ├── __init__.py
│   ├── conftest.py             # Pytest configuration
│   └── test_*.py
├── docs/                       # Sphinx documentation
├── data/                       # Static data files
├── pyproject.toml             # Modern Python packaging
├── ruff.toml                  # Code quality configuration
├── Makefile                   # Development commands
├── Dockerfile                 # Containerization
├── .gitlab-ci.yml            # CI/CD pipeline
└── README.rst                # Documentation
```

## 📦 Modern Python Packaging (`pyproject.toml`)

### Complete Template
```toml
[project]
name = "your-cli-tool"
version = "0.1.0"
description = "Your CLI tool description"
authors = [{ name = "Your Name", email = "your.email@company.com" }]
requires-python = ">=3.12,<4.0"
license = "MIT"
readme = "README.md"
keywords = ["cli", "tool", "automation"]
classifiers = [
    "Development Status :: 4 - Beta",
    "Intended Audience :: Developers",
    "License :: OSI Approved :: MIT License",
    "Programming Language :: Python :: 3",
    "Programming Language :: Python :: 3.12",
]
dependencies = [
    "click>=8.2.0",               # CLI framework
    "pydantic[email]>=2.11.4",   # Data validation
    "pydantic-settings>=2.9.1",  # Settings management
    "httpx>=0.28.1",              # HTTP client
    "tenacity>=9.1.2",            # Retry logic
    "rich>=13.0.0",               # Terminal formatting
    "typer>=0.12.0",              # Alternative to Click
]

[project.scripts]
your-cli = "your_package.__main__:main"

[project.urls]
Homepage = "https://github.com/your-org/your-cli-tool"
Documentation = "https://your-cli-tool.readthedocs.io"
Repository = "https://github.com/your-org/your-cli-tool"
Issues = "https://github.com/your-org/your-cli-tool/issues"

[dependency-groups]
dev = [
    "ruff>=0.11.12",              # Linting & formatting
    "mypy>=1.15.0",               # Type checking
    "pytest>=8.3.5",             # Testing framework
    "pytest-asyncio>=0.26.0",    # Async testing
    "pytest-cov>=6.1.1",         # Coverage reporting
    "pytest-mock>=3.14.0",       # Mocking
    "pre-commit>=3.8.0",         # Git hooks
    "sphinx>=8.2.3",             # Documentation
    "sphinx-rtd-theme>=2.0.0",   # Documentation theme
    "types-requests>=2.31.0",    # Type stubs
    "ipython>=8.0.0",            # Development REPL
    "ipdb>=0.13.13",             # Debugger
]
test = [
    "pytest>=8.3.5",
    "pytest-cov>=6.1.1",
    "pytest-mock>=3.14.0",
    "httpx>=0.28.1",
]
docs = [
    "sphinx>=8.2.3",
    "sphinx-rtd-theme>=2.0.0",
    "myst-parser>=3.0.0",        # Markdown support
]

[build-system]
requires = ["hatchling>=1.25.0"]
build-backend = "hatchling.build"

[tool.hatch.build.targets.wheel]
packages = ["src/your_package"]

# Testing Configuration
[tool.pytest.ini_options]
addopts = "--doctest-modules --cov=your_package --cov-report=html --cov-report=term --cov-report=xml"
asyncio_mode = "auto"
asyncio_default_fixture_loop_scope = "function"
testpaths = ["tests", "src"]
python_files = ["test_*.py", "*_test.py"]
python_classes = ["Test*"]
python_functions = ["test_*"]
filterwarnings = [
    "error",
    "ignore::UserWarning",
    "ignore::DeprecationWarning",
]
markers = [
    "slow: marks tests as slow (deselect with '-m \"not slow\"')",
    "integration: marks tests as integration tests",
    "unit: marks tests as unit tests",
]

# Type Checking Configuration
[tool.mypy]
python_version = "3.12"
plugins = ["pydantic.mypy"]
strict = true
warn_return_any = true
warn_unused_configs = true
disallow_untyped_defs = true
disallow_incomplete_defs = true
check_untyped_defs = true
disallow_untyped_decorators = true
no_implicit_optional = true
warn_redundant_casts = true
warn_unused_ignores = true
warn_no_return = true
warn_unreachable = true
strict_equality = true
extra_checks = true
enable_error_code = ["truthy-bool", "redundant-expr", "unused-awaitable"]

[[tool.mypy.overrides]]
module = "tests.*"
disallow_untyped_defs = false
```

## 🧹 Code Quality with Ruff (`ruff.toml`)

### Comprehensive Configuration
```toml
target-version = "py312"
line-length = 88
indent-width = 4

[lint]
select = [
    "E",      # pycodestyle errors
    "W",      # pycodestyle warnings
    "F",      # pyflakes
    "I",      # isort
    "N",      # pep8-naming
    "D",      # pydocstyle
    "UP",     # pyupgrade
    "YTT",    # flake8-2020
    "ANN",    # flake8-annotations
    "ASYNC",  # flake8-async
    "S",      # flake8-bandit
    "BLE",    # flake8-blind-except
    "FBT",    # flake8-boolean-trap
    "B",      # flake8-bugbear
    "A",      # flake8-builtins
    "COM",    # flake8-commas
    "C4",     # flake8-comprehensions
    "DTZ",    # flake8-datetimez
    "T10",    # flake8-debugger
    "EM",     # flake8-errmsg
    "EXE",    # flake8-executable
    "FA",     # flake8-future-annotations
    "ISC",    # flake8-implicit-str-concat
    "ICN",    # flake8-import-conventions
    "G",      # flake8-logging-format
    "INP",    # flake8-no-pep420
    "PIE",    # flake8-pie
    "T20",    # flake8-print
    "PYI",    # flake8-pyi
    "PT",     # flake8-pytest-style
    "Q",      # flake8-quotes
    "RSE",    # flake8-raise
    "RET",    # flake8-return
    "SLF",    # flake8-self
    "SLOT",   # flake8-slots
    "SIM",    # flake8-simplify
    "TID",    # flake8-tidy-imports
    "TCH",    # flake8-type-checking
    "INT",    # flake8-gettext
    "ARG",    # flake8-unused-arguments
    "PTH",    # flake8-use-pathlib
    "TD",     # flake8-todos
    "FIX",    # flake8-fixme
    "ERA",    # eradicate
    "PD",     # pandas-vet
    "PGH",    # pygrep-hooks
    "PL",     # pylint
    "TRY",    # tryceratops
    "FLY",    # flynt
    "NPY",    # NumPy-specific rules
    "PERF",   # Perflint
    "FURB",   # refurb
    "LOG",    # flake8-logging
    "RUF",    # Ruff-specific rules
]

ignore = [
    # Allow non-abstract empty methods in abstract base classes
    "B027",
    # Allow boolean positional values in function calls
    "FBT003",
    # Ignore checks for possible passwords
    "S105", "S106", "S107",
    # Ignore complexity
    "C901", "PLR0911", "PLR0912", "PLR0913", "PLR0915",
    # Allow print statements in CLI tools
    "T201",
    # Allow assert statements in tests
    "S101",
]

[lint.per-file-ignores]
# Tests can use magic values, assertions, and relative imports
"tests/**/*" = ["PLR2004", "S101", "TID252"]
# CLI entry points can have many arguments
"**/__main__.py" = ["PLR0913"]
# Allow print in CLI scripts
"**/cli.py" = ["T201"]

[lint.isort]
known-first-party = ["your_package"]
force-single-line = true

[lint.pydocstyle]
convention = "google"

[format]
quote-style = "double"
indent-style = "space"
skip-string-normalization = false
line-ending = "auto"
docstring-code-format = true
docstring-code-line-length = "dynamic"
```

## 🔧 Development Automation (`Makefile`)

### Complete Development Workflow
```makefile
PYTHON_SOURCES = src tests
PACKAGE_NAME = your_package

.DEFAULT_GOAL := help

help: ## Show this help message
	@echo "Available commands:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-20s\033[0m %s\n", $$1, $$2}'

# Development Setup
setup: ## Install development environment
	uv sync --group dev
	uv run pre-commit install

update: ## Update dependencies
	uv lock --upgrade
	uv sync --group dev

# Code Quality
check: ruff-format-check ruff-check mypy test ## Run all checks

format: ruff-format ruff-fix ## Format and fix code

ruff: ruff-format-check ruff-check ## Run ruff checks

ruff-check: ## Run ruff linting
	uv run ruff check $(PYTHON_SOURCES)

ruff-fix: ## Fix ruff issues
	uv run ruff check --fix $(PYTHON_SOURCES)

ruff-format: ## Format code with ruff
	uv run ruff format $(PYTHON_SOURCES)

ruff-format-check: ## Check code formatting
	uv run ruff format --diff $(PYTHON_SOURCES)

mypy: ## Run type checking
	uv run mypy $(PYTHON_SOURCES)

# Testing
test: ## Run tests
	uv run pytest -v --color=yes

test-cov: ## Run tests with coverage
	uv run pytest --cov=$(PACKAGE_NAME) --cov-report=html --cov-report=term --cov-report=xml

test-fast: ## Run tests without slow tests
	uv run pytest -m "not slow"

test-integration: ## Run integration tests only
	uv run pytest -m integration

# Security
security: ## Run security checks
	uv run bandit -r $(PYTHON_SOURCES)
	uv run safety check

# Documentation
docs: ## Build documentation
	uv run make -C docs html

docs-serve: docs ## Serve documentation locally
	uv run python -m http.server -d docs/_build/html 8000

docs-clean: ## Clean documentation build
	uv run make -C docs clean

# Build and Distribution
build: ## Build wheel and source distribution
	uv build

publish-test: build ## Publish to test PyPI
	uv publish --repository testpypi

publish: build ## Publish to PyPI
	uv publish

# Docker
docker-build: ## Build Docker image
	docker build -t $(PACKAGE_NAME):latest .

docker-run: ## Run Docker container
	docker run --rm -it $(PACKAGE_NAME):latest

# Cleanup
clean: ## Clean cache and build artifacts
	rm -rf .pytest_cache .mypy_cache .ruff_cache .coverage htmlcov/ dist/ build/
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

clean-all: clean ## Clean everything including venv
	rm -rf .venv

# Git hooks
pre-commit: ## Run pre-commit on all files
	uv run pre-commit run --all-files

# Development
run: ## Run the CLI tool
	uv run $(PACKAGE_NAME) --help

install-dev: ## Install in development mode
	uv pip install -e .

.PHONY: help setup update check format ruff ruff-check ruff-fix ruff-format ruff-format-check mypy test test-cov test-fast test-integration security docs docs-serve docs-clean build publish-test publish docker-build docker-run clean clean-all pre-commit run install-dev
```

## ⚙️ Settings Management

### Modern Configuration with Pydantic
```python
# settings.py
from pathlib import Path
from typing import Literal

from pydantic import Field, validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings with environment variable support."""
    
    # Application Info
    app_name: str = "your-cli-tool"
    debug: bool = False
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = "INFO"
    
    # API Configuration
    api_base_url: str = "https://api.example.com"
    api_timeout: int = 30
    api_retries: int = 3
    
    # File Paths
    data_dir: Path = Field(default_factory=lambda: Path.cwd() / "data")
    config_file: Path = Field(default_factory=lambda: Path.home() / ".config" / "your-cli-tool" / "config.yaml")
    
    # Security
    api_key: str | None = None
    secret_key: str | None = None
    
    # Performance
    max_workers: int = Field(default=4, ge=1, le=32)
    batch_size: int = Field(default=100, ge=1, le=1000)
    
    # Feature Flags
    enable_telemetry: bool = True
    enable_cache: bool = True
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_prefix="YOUR_CLI_",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )
    
    @validator("data_dir", "config_file", pre=True)
    def expand_path(cls, v):
        """Expand user and relative paths."""
        if isinstance(v, str):
            return Path(v).expanduser().resolve()
        return v

# Global settings instance
settings = Settings()
```

## 🎯 Modern CLI with Click/Typer

### Click Example
```python
# __main__.py
import logging
import sys
from pathlib import Path

import click
from rich.logging import RichHandler

from your_package import __version__
from your_package.settings import settings


def setup_logging(verbose: bool = False) -> None:
    """Configure logging with Rich handler."""
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format="%(message)s",
        datefmt="[%X]",
        handlers=[RichHandler(rich_tracebacks=True)]
    )


@click.group()
@click.version_option(__version__)
@click.option(
    "-v", "--verbose",
    is_flag=True,
    help="Enable verbose logging"
)
@click.option(
    "--config",
    type=click.Path(exists=True, path_type=Path),
    help="Configuration file path"
)
@click.pass_context
def cli(ctx: click.Context, verbose: bool, config: Path | None) -> None:
    """Your CLI tool description."""
    ctx.ensure_object(dict)
    setup_logging(verbose)
    
    if config:
        # Load custom config
        pass


@cli.command()
@click.argument("input_file", type=click.Path(exists=True, path_type=Path))
@click.option(
    "--output", "-o",
    type=click.Path(path_type=Path),
    help="Output file path"
)
@click.option(
    "--format", "-f",
    type=click.Choice(["json", "yaml", "csv"]),
    default="json",
    help="Output format"
)
@click.option(
    "--dry-run",
    is_flag=True,
    help="Show what would be done without making changes"
)
def process(
    input_file: Path,
    output: Path | None,
    format: str,
    dry_run: bool
) -> None:
    """Process input file and generate output."""
    if dry_run:
        click.echo(f"Would process {input_file} -> {output} ({format})")
        return
    
    # Implementation here
    click.echo(f"Processing {input_file}...")


def main() -> None:
    """Main entry point."""
    try:
        cli()
    except KeyboardInterrupt:
        click.echo("\nOperation cancelled.", err=True)
        sys.exit(1)
    except Exception as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

## 📊 Data Models with Pydantic

### Robust Model Definitions
```python
# models.py
from datetime import datetime
from enum import Enum
from pathlib import Path
from typing import Annotated, Any

from pydantic import (
    BaseModel,
    Field,
    HttpUrl,
    StringConstraints,
    field_validator,
    model_validator,
)


class StatusEnum(str, Enum):
    """Processing status enumeration."""
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


class ProcessingRequest(BaseModel):
    """Request model for processing operations."""
    
    id: str = Field(..., description="Unique request identifier")
    input_file: Path = Field(..., description="Input file path")
    output_dir: Path = Field(default=Path.cwd(), description="Output directory")
    
    # Constrained strings
    name: Annotated[str, StringConstraints(min_length=1, max_length=100)]
    email: Annotated[str, StringConstraints(pattern=r'^[^@]+@[^@]+\.[^@]+$')]
    
    # Optional fields with defaults
    priority: int = Field(default=1, ge=1, le=5, description="Priority level")
    webhook_url: HttpUrl | None = Field(default=None, description="Webhook URL for notifications")
    
    # Metadata
    created_at: datetime = Field(default_factory=datetime.now)
    metadata: dict[str, Any] = Field(default_factory=dict)
    
    @field_validator("input_file", "output_dir")
    @classmethod
    def validate_paths(cls, v: Path) -> Path:
        """Validate and resolve paths."""
        resolved = v.expanduser().resolve()
        if not resolved.exists():
            raise ValueError(f"Path does not exist: {resolved}")
        return resolved
    
    @model_validator(mode="after")
    def validate_output_writable(self) -> "ProcessingRequest":
        """Ensure output directory is writable."""
        if not self.output_dir.is_dir():
            raise ValueError(f"Output directory is not a directory: {self.output_dir}")
        
        # Test write permissions
        test_file = self.output_dir / ".write_test"
        try:
            test_file.touch()
            test_file.unlink()
        except OSError as e:
            raise ValueError(f"Output directory is not writable: {e}")
        
        return self


class ProcessingResult(BaseModel):
    """Result model for processing operations."""
    
    request_id: str
    status: StatusEnum
    output_files: list[Path] = Field(default_factory=list)
    error_message: str | None = None
    processing_time: float | None = None
    
    # Computed fields
    @property
    def is_successful(self) -> bool:
        """Check if processing was successful."""
        return self.status == StatusEnum.COMPLETED
    
    model_config = {
        "json_encoders": {
            Path: str,  # Convert Path objects to strings in JSON
        }
    }


# API Response models
class APIResponse(BaseModel):
    """Base API response model."""
    success: bool
    message: str
    timestamp: datetime = Field(default_factory=datetime.now)


class DataResponse(APIResponse):
    """API response with data payload."""
    data: Any = None


class ErrorResponse(APIResponse):
    """API error response."""
    error_code: str
    details: dict[str, Any] = Field(default_factory=dict)
```

## 🧪 Comprehensive Testing

### Test Structure and Fixtures
```python
# conftest.py
import pytest
from pathlib import Path
from unittest.mock import Mock
from your_package.settings import Settings


@pytest.fixture
def temp_dir(tmp_path: Path) -> Path:
    """Provide a temporary directory for tests."""
    return tmp_path


@pytest.fixture
def sample_data_file(temp_dir: Path) -> Path:
    """Create a sample data file for testing."""
    data_file = temp_dir / "sample.json"
    data_file.write_text('{"test": "data"}')
    return data_file


@pytest.fixture
def test_settings() -> Settings:
    """Provide test settings."""
    return Settings(
        debug=True,
        api_base_url="http://localhost:8000",
        data_dir=Path("/tmp/test"),
    )


@pytest.fixture
def mock_api_client():
    """Mock API client for testing."""
    client = Mock()
    client.get.return_value.status_code = 200
    client.get.return_value.json.return_value = {"status": "ok"}
    return client

# test_models.py
import pytest
from pathlib import Path
from your_package.models import ProcessingRequest, StatusEnum


class TestProcessingRequest:
    """Test ProcessingRequest model."""
    
    def test_valid_request(self, sample_data_file: Path, temp_dir: Path):
        """Test creating a valid processing request."""
        request = ProcessingRequest(
            id="test-123",
            input_file=sample_data_file,
            output_dir=temp_dir,
            name="Test Request",
            email="test@example.com",
        )
        
        assert request.id == "test-123"
        assert request.input_file == sample_data_file
        assert request.priority == 1  # default value
    
    def test_invalid_email(self, sample_data_file: Path, temp_dir: Path):
        """Test validation of email field."""
        with pytest.raises(ValueError, match="email"):
            ProcessingRequest(
                id="test-123",
                input_file=sample_data_file,
                output_dir=temp_dir,
                name="Test Request",
                email="invalid-email",
            )
    
    def test_nonexistent_input_file(self, temp_dir: Path):
        """Test validation of input file existence."""
        with pytest.raises(ValueError, match="Path does not exist"):
            ProcessingRequest(
                id="test-123",
                input_file=Path("/nonexistent/file.txt"),
                output_dir=temp_dir,
                name="Test Request",
                email="test@example.com",
            )
    
    @pytest.mark.parametrize("priority", [0, 6])
    def test_invalid_priority(self, sample_data_file: Path, temp_dir: Path, priority: int):
        """Test priority validation."""
        with pytest.raises(ValueError):
            ProcessingRequest(
                id="test-123",
                input_file=sample_data_file,
                output_dir=temp_dir,
                name="Test Request",
                email="test@example.com",
                priority=priority,
            )

# test_cli.py
from click.testing import CliRunner
from your_package.__main__ import cli


class TestCLI:
    """Test CLI commands."""
    
    def test_help_command(self):
        """Test help command output."""
        runner = CliRunner()
        result = runner.invoke(cli, ["--help"])
        
        assert result.exit_code == 0
        assert "Your CLI tool description" in result.output
    
    def test_version_command(self):
        """Test version command."""
        runner = CliRunner()
        result = runner.invoke(cli, ["--version"])
        
        assert result.exit_code == 0
        assert "version" in result.output.lower()
    
    def test_process_command_dry_run(self, sample_data_file: Path):
        """Test process command with dry run."""
        runner = CliRunner()
        result = runner.invoke(cli, [
            "process",
            str(sample_data_file),
            "--dry-run"
        ])
        
        assert result.exit_code == 0
        assert "Would process" in result.output
```

## 🐳 Modern Dockerfile

### Multi-stage Production Build
```dockerfile
# Use Python 3.12 slim image
FROM python:3.12-slim-bookworm as base

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    curl \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Install uv for fast Python package management
RUN curl -LsSf https://astral.sh/uv/install.sh | sh
ENV PATH="/root/.local/bin:$PATH"

# Add Tini for proper signal handling
ENV TINI_VERSION=v0.19.0
ADD https://github.com/krallin/tini/releases/download/${TINI_VERSION}/tini /tini
RUN chmod +x /tini
ENTRYPOINT ["/tini", "--"]

# Build stage
FROM base as builder

WORKDIR /app

# Copy dependency files
COPY pyproject.toml uv.lock ./

# Install dependencies
RUN uv sync --frozen --no-dev

# Production stage
FROM base as production

WORKDIR /app

# Copy virtual environment from builder
COPY --from=builder /app/.venv /app/.venv

# Copy source code
COPY src/ ./src/
COPY data/ ./data/

# Set Python path and PATH
ENV PYTHONPATH="/app/src"
ENV PATH="/app/.venv/bin:$PATH"

# Install package
RUN uv pip install -e .

# Create non-root user
RUN groupadd -r appuser && useradd -r -g appuser appuser
RUN chown -R appuser:appuser /app
USER appuser

# Health check
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \
    CMD your-cli --help || exit 1

# Expose port if needed
EXPOSE 8000

# Default command
CMD ["your-cli", "--help"]
```

## 🔄 CI/CD Pipeline (GitLab CI)

### Complete Pipeline Configuration
```yaml
# .gitlab-ci.yml
variables:
  UV_CACHE_DIR: "${CI_PROJECT_DIR}/.uv-cache"
  DOCKER_IMAGE_TAG: "${CI_REGISTRY_IMAGE}:${CI_COMMIT_SHA}"

# Cache uv dependencies
.uv_cache: &uv_cache
  cache:
    key: uv-${CI_JOB_IMAGE}
    paths:
      - .uv-cache

stages:
  - lint
  - test
  - security
  - build
  - deploy

# Lint and Format
ruff-check:
  stage: lint
  image: ghcr.io/astral-sh/uv:latest-python3.12
  <<: *uv_cache
  script:
    - uv sync --group dev
    - uv run ruff check src tests
    - uv run ruff format --diff src tests

# Type Checking
mypy:
  stage: lint
  image: ghcr.io/astral-sh/uv:latest-python3.12
  <<: *uv_cache
  script:
    - uv sync --group dev
    - uv run mypy src tests

# Unit Tests
pytest:
  stage: test
  image: ghcr.io/astral-sh/uv:latest-python3.12
  <<: *uv_cache
  script:
    - uv sync --group dev
    - uv run pytest --cov=your_package --cov-report=xml --cov-report=term
  coverage: '/^TOTAL\s+.*\s+(\d+\%)\s*$/'
  artifacts:
    reports:
      coverage_report:
        coverage_format: cobertura
        path: coverage.xml
    paths:
      - htmlcov/

# Security Scanning
security-scan:
  stage: security
  image: ghcr.io/astral-sh/uv:latest-python3.12
  <<: *uv_cache
  script:
    - uv sync --group dev
    - uv run bandit -r src/
    - uv run safety check

# Build Package
build-package:
  stage: build
  image: ghcr.io/astral-sh/uv:latest-python3.12
  script:
    - uv build
  artifacts:
    paths:
      - dist/

# Build Docker Image
build-docker:
  stage: build
  image: docker:latest
  services:
    - docker:dind
  before_script:
    - docker login -u $CI_REGISTRY_USER -p $CI_REGISTRY_PASSWORD $CI_REGISTRY
  script:
    - docker build -t $DOCKER_IMAGE_TAG .
    - docker push $DOCKER_IMAGE_TAG
  only:
    - main
    - tags

# Deploy to PyPI
deploy-pypi:
  stage: deploy
  image: ghcr.io/astral-sh/uv:latest-python3.12
  script:
    - uv publish --token $PYPI_TOKEN
  only:
    - tags
  dependencies:
    - build-package
```

## 🪝 Pre-commit Configuration

### `.pre-commit-config.yaml`
```yaml
repos:
  # Ruff for linting and formatting
  - repo: https://github.com/astral-sh/ruff-pre-commit
    rev: v0.11.12
    hooks:
      - id: ruff
        args: [--fix]
      - id: ruff-format

  # mypy for type checking
  - repo: https://github.com/pre-commit/mirrors-mypy
    rev: v1.15.0
    hooks:
      - id: mypy
        additional_dependencies: [pydantic]

  # Standard pre-commit hooks
  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v4.6.0
    hooks:
      - id: trailing-whitespace
      - id: end-of-file-fixer
      - id: check-yaml
      - id: check-toml
      - id: check-json
      - id: check-merge-conflict
      - id: check-added-large-files
      - id: debug-statements
      - id: check-docstring-first

  # Security scanning
  - repo: https://github.com/PyCQA/bandit
    rev: 1.7.8
    hooks:
      - id: bandit
        args: [-c, pyproject.toml]

  # Dependency scanning
  - repo: https://github.com/pyupio/safety
    rev: 3.2.9
    hooks:
      - id: safety

  # Commit message validation
  - repo: https://github.com/commitizen-tools/commitizen
    rev: v3.29.1
    hooks:
      - id: commitizen

ci:
  autofix_commit_msg: |
    [pre-commit.ci] auto fixes from pre-commit hooks

    for more information, see https://pre-commit.ci
  autofix_prs: true
  autoupdate_branch: ''
  autoupdate_commit_msg: '[pre-commit.ci] pre-commit autoupdate'
  autoupdate_schedule: weekly
  skip: []
  submodules: false
```

## 📋 Additional Best Practices

### Version Management
```python
# __init__.py - Dynamic version from package metadata
from importlib.metadata import distribution

_distribution = distribution(__package__ or __name__.split('.')[0])
__version__ = _distribution.version
```

### Error Handling
```python
# exceptions.py
class YourCLIError(Exception):
    """Base exception for your CLI tool."""
    pass

class ConfigurationError(YourCLIError):
    """Configuration related errors."""
    pass

class ProcessingError(YourCLIError):
    """Processing related errors."""
    pass

class ValidationError(YourCLIError):
    """Data validation errors."""
    pass
```

### Logging Configuration
```python
# logging.py
import logging
import sys
from pathlib import Path
from rich.logging import RichHandler

def setup_logging(
    level: str = "INFO",
    log_file: Path | None = None,
    rich_console: bool = True
) -> None:
    """Set up logging configuration."""
    handlers = []
    
    # Console handler
    if rich_console:
        handlers.append(RichHandler(rich_tracebacks=True))
    else:
        handlers.append(logging.StreamHandler(sys.stdout))
    
    # File handler
    if log_file:
        log_file.parent.mkdir(parents=True, exist_ok=True)
        handlers.append(logging.FileHandler(log_file))
    
    logging.basicConfig(
        level=getattr(logging, level.upper()),
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        handlers=handlers
    )
```

### Performance Monitoring
```python
# monitoring.py
import time
from functools import wraps
from typing import Callable, TypeVar

F = TypeVar('F', bound=Callable)

def monitor_performance(func: F) -> F:
    """Decorator to monitor function performance."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.perf_counter()
        try:
            result = func(*args, **kwargs)
            return result
        finally:
            end_time = time.perf_counter()
            duration = end_time - start_time
            logger.info(f"{func.__name__} took {duration:.2f} seconds")
    return wrapper
```

## 🎯 Quick Start Template

To use this template for a new project:

1. **Initialize project structure**:
   ```bash
   mkdir your-cli-tool && cd your-cli-tool
   mkdir -p src/your_package tests docs data
   ```

2. **Create pyproject.toml** with the template above

3. **Initialize with uv**:
   ```bash
   uv init --package
   uv sync --group dev
   ```

4. **Set up pre-commit**:
   ```bash
   uv run pre-commit install
   ```

5. **Create initial files** using the templates above

6. **Run quality checks**:
   ```bash
   make check
   ```

This template provides a solid foundation for modern, production-ready Python CLI applications with best practices for code quality, testing, and deployment.