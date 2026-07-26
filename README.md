# Perplexity Extract

Extract and export your Perplexity.ai conversation history to organized markdown files.

## Features

🚀 **Automated Extraction** - Use Selenium to automatically navigate and extract threads  
🔐 **Google OAuth** - Seamless authentication with your existing Google account  
📅 **Date Filtering** - Export conversations from specific date ranges  
📁 **Organized Output** - Files organized by date with clean naming  
📄 **Markdown Export** - Clean, readable markdown format with metadata  
🔄 **Incremental Sync** - Skip already downloaded threads  
⚡ **Parallel Processing** - Multiple tabs for faster extraction  

## Installation

### Prerequisites

- Python 3.12+
- Chrome or Firefox browser
- UV package manager (recommended) or pip

### Using UV (Recommended)

```bash
git clone https://github.com/jarda/perplexity-extract.git
cd perplexity-extract
uv sync --group dev
```

### Using pip

```bash
git clone https://github.com/jarda/perplexity-extract.git
cd perplexity-extract
pip install -e .
```

## Quick Start

### 1. Extract All Conversations

```bash
perplexity-extract extract
```

This will:
- Open a browser window for Google authentication
- Navigate to your Perplexity Library
- Extract all conversation threads
- Save them as organized markdown files

### 2. Extract with Date Range

```bash
perplexity-extract extract --date-from 2024-01-01 --date-to 2024-12-31
```

### 3. Extract Single Thread

```bash
perplexity-extract single "https://www.perplexity.ai/search/thread-id"
```

### 4. Test Authentication

```bash
perplexity-extract login
```

## Configuration

### Environment Variables

Create a `.env` file in your project directory:

```bash
# Browser settings
PERPLEXITY_BROWSER_HEADLESS=true
PERPLEXITY_BROWSER_TYPE=chrome

# Output settings  
PERPLEXITY_OUTPUT_DIR=./perplexity_export
PERPLEXITY_GROUP_BY_DATE=true

# Performance
PERPLEXITY_MAX_THREADS_PER_RUN=100
PERPLEXITY_DELAY_BETWEEN_THREADS=2.0
```

### Command Line Options

```bash
perplexity-extract extract --help
```

Options:
- `--headless/--no-headless` - Browser visibility
- `--browser chrome|firefox` - Browser choice  
- `--date-from YYYY-MM-DD` - Start date filter
- `--date-to YYYY-MM-DD` - End date filter
- `--max-threads INT` - Limit number of threads
- `--dry-run` - Preview without downloading

## Output Format

Conversations are saved as markdown files with this structure:

```
perplexity_export/
├── 2024-01-15/
│   ├── 2024-01-15_Python_basics_a1b2c3d4.md
│   └── 2024-01-15_Machine_learning_e5f6g7h8.md
└── 2024-01-16/
    └── 2024-01-16_Data_science_i9j0k1l2.md
```

### Markdown Structure

```markdown
# Thread Title

**Created:** 2024-01-15 14:30:22
**URL:** https://www.perplexity.ai/search/thread-id
**Thread ID:** a1b2c3d4

---

## Question 1

What is Python used for?

## Answer 1

Python is a versatile programming language used for...

### Sources

- [Python Official Documentation](https://docs.python.org) - Official Python documentation
- [Real Python](https://realpython.com) - Python tutorials and guides
```

## Development

### Setup Development Environment

```bash
make setup
```

### Run Quality Checks

```bash
make check          # Run all checks
make ruff-check     # Linting only
make mypy          # Type checking
make test          # Run tests
```

### Code Formatting

```bash
make format        # Format and fix code
```

## Troubleshooting

### Authentication Issues

1. **Browser doesn't open**: Try `--no-headless` flag
2. **Login fails**: Clear browser cache or try different browser
3. **Timeout errors**: Increase `PERPLEXITY_LOGIN_TIMEOUT`

### Extraction Issues

1. **No threads found**: Check if you're logged into the correct account
2. **Parsing errors**: Some threads may have unusual formatting
3. **Rate limiting**: Increase `PERPLEXITY_DELAY_BETWEEN_THREADS`

### Common Error Messages

- `Failed to authenticate`: Authentication timeout or wrong credentials
- `No threads found`: Empty library or date filter too restrictive  
- `Thread extraction failed`: Network issues or changed page structure

## Technical Details

### Architecture

- **Browser Automation**: Selenium WebDriver
- **Authentication**: Google OAuth flow simulation
- **Parsing**: BeautifulSoup HTML parsing
- **Data Models**: Pydantic for validation
- **CLI**: Click framework
- **Configuration**: Environment variables + YAML

### Browser Support

- ✅ Chrome (recommended)
- ✅ Firefox  
- ❌ Safari (Selenium limitations)
- ❌ Edge (not tested)

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make changes following code style
4. Add tests for new functionality
5. Submit a pull request

## License

MIT License - see LICENSE file for details.

## Disclaimer

This tool is for personal use only. Respect Perplexity.ai's terms of service and rate limits. The authors are not responsible for any misuse or violations.
