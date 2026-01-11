# Development Guide

## Quick Start

```bash
# Install dependencies
uv sync --extra dev

# Run tests
uv run pytest

# Run tests with coverage
uv run pytest --cov

# Run linter
uv run ruff check .

# Auto-fix linting issues
uv run ruff check --fix .

# Format code
uv run ruff format .

# Build package
uv build
```

## Project Structure

```
prestapyt/
├── prestapyt/           # Main package
│   ├── __init__.py     # Package exports
│   ├── prestapyt.py    # Core API classes
│   ├── dict2xml.py     # Dict to XML conversion
│   ├── xml2dict.py     # XML to dict conversion
│   └── version.py      # Version info (from git tags)
├── tests/              # Test suite
│   └── test_basic.py   # Basic functionality tests
├── examples/           # Usage examples
│   ├── prestapyt_dict.py
│   └── prestapyt_xml.py
└── pyproject.toml      # Project configuration

```

## Testing

Run tests with different verbosity levels:

```bash
# Quiet mode
uv run pytest -q

# Verbose mode
uv run pytest -v

# Very verbose with output
uv run pytest -vv -s

# Run specific test file
uv run pytest tests/test_basic.py

# Run specific test
uv run pytest tests/test_basic.py::TestImports::test_import_prestashop_webservice
```

## Code Quality

This project uses [ruff](https://docs.astral.sh/ruff/) for both linting and formatting:

```bash
# Check for issues
uv run ruff check .

# Auto-fix issues
uv run ruff check --fix .

# Check formatting
uv run ruff format --check .

# Apply formatting
uv run ruff format .
```

## Building and Publishing

```bash
# Build distribution packages
uv build

# Publish to PyPI (requires UV_PUBLISH_TOKEN env var)
uv publish

# Publish to Test PyPI
uv publish --publish-url https://test.pypi.org/legacy/
```

## Version Management

This project uses [setuptools_scm](https://github.com/pypa/setuptools_scm/) for automatic version management from git tags.

To create a new release:

```bash
# Tag the release
git tag v1.0.0

# Push the tag
git push origin v1.0.0

# GitHub Actions will automatically build and publish
```

## Python Version

This project requires Python 3.10 or higher. The `.python-version` file pins the development version to 3.10.

## Dependencies

### Runtime
- requests: HTTP client for API calls

### Development
- pytest: Testing framework
- pytest-cov: Test coverage
- pytest-mock: Mocking support
- ruff: Linting and formatting
- setuptools_scm: Version management from git tags
