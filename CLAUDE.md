# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

prestapyt is a Python library for interacting with PrestaShop's Web Service API. It's a direct port of the PrestaShop PHP API Client (PSWebServiceLibrary.php) and provides a thin wrapper around the PrestaShop REST API, handling HTTP-based CRUD operations and returning XML or dict responses.

## Key Architecture

### Core Classes

The library provides two main interfaces for interacting with PrestaShop's API:

1. **PrestaShopWebService** (prestapyt/prestapyt.py:89-532)
   - Base class that works with XML messages
   - Uses ElementTree for XML parsing
   - All responses are returned as ElementTree objects
   - Direct mapping to PrestaShop's XML-based API

2. **PrestaShopWebServiceDict** (prestapyt/prestapyt.py:534-668)
   - Extends PrestaShopWebService
   - Converts XML to/from Python dictionaries for easier manipulation
   - Uses xml2dict and dict2xml modules for conversion
   - Provides convenience methods like `partial_add()` and `partial_edit()`
   - The `search()` method returns a list of resource IDs instead of XML

### Data Conversion Modules

- **xml2dict.py**: Converts PrestaShop XML responses to Python dictionaries
  - Handles XML namespaces and attributes
  - Converts repeated elements to lists
  - Structure: `{'attrs': {}, 'value': ''}` for elements with both attributes and content

- **dict2xml.py**: Converts Python dictionaries back to PrestaShop-compatible XML
  - Handles the special `{'attrs': {}, 'value': ''}` dictionary structure
  - Creates proper XML with namespaces and attributes

### Version Compatibility

- Minimum compatible PrestaShop version: 1.4.0.17 (prestapyt/prestapyt.py:92)
- Maximum compatible PrestaShop version: 1.7.8.999 (prestapyt/prestapyt.py:94)
- Version checking occurs on every API request via response headers

## Development Commands

### Installation for development

This project uses [uv](https://docs.astral.sh/uv/) for package management:

```bash
# Install uv if you haven't already
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install dependencies including dev dependencies
uv sync --extra dev

# Install in editable mode
uv pip install -e .
```

### Running Tests

```bash
# Run all tests
uv run pytest

# Run tests with coverage
uv run pytest --cov=prestapyt

# Run specific test file
uv run pytest tests/test_basic.py
```

### Code Quality

```bash
# Run linter
uv run ruff check .

# Format code
uv run ruff format .

# Check formatting without applying
uv run ruff format --check .
```

### Building and Publishing

The project uses setuptools_scm for version management based on git tags.

```bash
# Build distribution
uv build

# Publish to PyPI (requires UV_PUBLISH_TOKEN environment variable)
uv publish
```

### Running Examples

```bash
# Dictionary-based interface (requires running PrestaShop instance)
uv run python examples/prestapyt_dict.py

# XML-based interface
uv run python examples/prestapyt_xml.py
```

Note: Examples require a PrestaShop instance running at http://localhost:8080/api with a valid API key.

## Implementation Patterns

### API Client Usage

When working with PrestaShopWebService:
- Authentication is handled via HTTP basic auth with the API key as username
- The API URL is automatically normalized to end with '/api/'
- All CRUD operations support both resource-specific methods and URL-based methods

### Error Handling

- All errors raise `PrestaShopWebServiceError` or `PrestaShopAuthenticationError`
- Error responses from PrestaShop are parsed to extract error code and message
- Status codes are checked on every response (prestapyt/prestapyt.py:176-214)

### Request Options

Supported query parameters (prestapyt/prestapyt.py:305-308):
- `filter`: Filter resources (e.g., `filter[id]=[1|5]`)
- `display`: Limit displayed fields (e.g., `display=[firstname,lastname]`)
- `sort`: Sort results
- `limit`: Limit number of results
- `schema`: Get blank schema with `schema=blank`
- `date`, `id_shop`, `id_group_shop`: Additional PrestaShop-specific filters

### File Uploads

For uploading files (e.g., product images), use the `files` parameter:
```python
prestashop.add('/images/products/123', files=[('image', filename, file_content)])
```

The library handles multipart/form-data encoding internally (prestapyt/prestapyt.py:498-523).

## Dependencies

### Runtime Dependencies
- requests: HTTP client

### Development Dependencies
- pytest: Testing framework
- pytest-cov: Test coverage
- pytest-mock: Mocking support
- ruff: Linting and formatting
- setuptools_scm: Version management from git tags

### Python Version
- Requires Python 3.10 or higher
- Tested on Python 3.10, 3.11, 3.12, and 3.13

## Code Organization

```
prestapyt/
├── __init__.py          # Exports main classes and exceptions
├── prestapyt.py         # Core API client classes
├── xml2dict.py          # XML to dict conversion
├── dict2xml.py          # Dict to XML conversion
└── version.py           # Version information
examples/                # Usage examples
```

## Notes

- The library maintains a requests Session for connection pooling
- Custom sessions can be passed to the constructor for advanced use cases
- Debug mode adds 'debug': True to query parameters
- Verbose mode enables HTTP connection-level logging
- The library skips xlink:href attributes when converting XML to dict (xml2dict.py:26)
