PYTHON_SOURCES = src tests
PACKAGE_NAME = perplexity_extract

.DEFAULT_GOAL := help

help: ## Show this help message
	@echo "Available commands:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-20s\033[0m %s\n", $$1, $$2}'

# Development Setup
setup: ## Install development environment
	uv sync --group dev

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

# Development
run: ## Run the CLI tool
	uv run $(PACKAGE_NAME) --help

install-dev: ## Install in development mode
	uv pip install -e .

# Cleanup
clean: ## Clean cache and build artifacts
	rm -rf .pytest_cache .mypy_cache .ruff_cache .coverage htmlcov/ dist/ build/
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

clean-all: clean ## Clean everything including venv
	rm -rf .venv

.PHONY: help setup update check format ruff ruff-check ruff-fix ruff-format ruff-format-check mypy test test-cov test-fast test-integration run install-dev clean clean-all