# PDF Text Extractor

[![GitHub](https://img.shields.io/github/license/jalvarezsamayoa/tool-pdf-text-extractor)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.8%2B-blue)](https://www.python.org/downloads/)
[![uv](https://img.shields.io/badge/dependency_manager-uv-blue)](https://github.com/astral-sh/uv)
[![Build and Test](https://github.com/jalvarezsamayoa/tool-pdf-text-extractor/actions/workflows/ci.yml/badge.svg)](https://github.com/jalvarezsamayoa/tool-pdf-text-extractor/actions/workflows/ci.yml)
[![Manual Release](https://github.com/jalvarezsamayoa/tool-pdf-text-extractor/actions/workflows/release.yml/badge.svg)](https://github.com/jalvarezsamayoa/tool-pdf-text-extractor/actions/workflows/release.yml)

A production-quality command-line tool for extracting text and metadata from PDF files using pdfplumber.

## Table of Contents

- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)
- [Examples](#examples)
- [Requirements](#requirements)
- [Contributing](#contributing)
- [License](#license)

## Features

- **Text Extraction**: Extracts all text content from PDF files
- **Metadata Extraction**: Comprehensive PDF metadata including:
  - Document title, author, subject, creator, producer
  - Creation and modification dates
  - Page count and dimensions
- **Flexible Page Selection**: Extract specific pages or ranges (e.g., "1-5", "1,3,5")
- **Output Options**: Save to file or print to stdout
- **Robust Error Handling**: Graceful handling of malformed PDFs and missing files
- **Type Safety**: Built with type hints for better IDE support
- **Rich Logging**: Detailed progress and error information
- **Production Ready**: Follows Python best practices and standards

## Installation

### Using uv (Recommended)

```bash
# Install the tool using uv
uv tool install https://github.com/jalvarezsamayoa/tool-pdf-text-extractor.git

# Or install directly from the repository
uv tool install git+https://github.com/jalvarezsamayoa/tool-pdf-text-extractor.git
```

### Manual Installation

```bash
# Clone the repository
git clone https://github.com/jalvarezsamayoa/tool-pdf-text-extractor.git
cd tool-pdf-text-extractor

# Install dependencies using uv
make setup
```

## Usage

```bash
# Basic usage - extract all text and metadata
pdf2text extract document.pdf

# Extract specific pages with metadata
pdf2text extract document.pdf --pages "1-5" --output result.txt

# Extract specific pages with verbose output
pdf2text extract document.pdf --pages "1,3,5" --verbose

# Show version information
pdf2text --version
```

### Command Line Arguments

| Option             | Short | Description                                                    |
| ------------------ | ----- | -------------------------------------------------------------- |
| `--output` / `-o`  | `-o`  | Output file path (prints to stdout if not specified)           |
| `--pages` / `-p`   | `-p`  | Comma-separated page numbers or range (e.g., "1-5" or "1,3,5") |
| `--verbose` / `-v` | `-v`  | Enable verbose logging                                         |
| `--version`        |       | Show version information                                       |

## Examples

### Extract All Content

```bash
# Extract all text and metadata to stdout
pdf2text extract document.pdf

# Save output to file
pdf2text extract document.pdf --output extracted_content.txt
```

### Extract Specific Pages

```bash
# Extract pages 1-3
pdf2text extract document.pdf --pages "1-3" --output pages_1_to_3.txt

# Extract specific pages (1, 3, and 5)
pdf2text extract document.pdf --pages "1,3,5" --output specific_pages.txt
```

### Verbose Mode

```bash
# Show detailed progress information
pdf2text extract document.pdf --verbose --pages "1-2"
```

## Requirements

- Python 3.8+
- [uv](https://github.com/astral-sh/uv) - For dependency management (recommended)
- pdfplumber - PDF text extraction library
- typer - CLI framework
- rich - Rich console formatting

### Dependency Management with uv

This project uses [uv](https://github.com/astral-sh/uv) for fast dependency management:

```bash
# Install all dependencies (including dev)
uv sync --extra dev

# Install in development mode
uv pip install -e .
```

## Project Structure

```text
tool-pdf-text-extractor/
├── pdf2text/                      # Package source
│   ├── __init__.py
│   ├── __main__.py
│   ├── cli.py                     # CLI implementation
│   ├── core.py                    # Core extraction logic
│   └── utils.py                   # Utility functions
├── tests/                         # Test suite
├── pyproject.toml                 # Project configuration for uv
├── uv.lock                        # Lockfile for dependencies
├── Makefile                       # Automation tasks
├── README.md                      # This documentation file
└── LICENSE                        # License information
```

## Development

### Setting up Development Environment

1. Clone the repository:

```bash
git clone https://github.com/jalvarezsamayoa/tool-pdf-text-extractor.git
cd tool-pdf-text-extractor
```

1. Install using uv:

```bash
uv pip install -e .
```

1. Run tests (if available):

```bash
# Run unit tests if they exist
uv run pytest tests/
```

### Building Distribution

To build the project as a distributable package:

```bash
# Build distribution using uv
uv build
```

## Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Make your changes
4. Run tests: `uv run pytest tests/`
5. Commit your changes: `git commit -am 'Add new feature'`
6. Push to the branch: `git push origin feature/your-feature`
7. Create a new Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Author

[Javier Alvarez Samayoa](https://github.com/jalvarezsamayoa)

## Acknowledgements

- [pdfplumber](https://github.com/jsvine/pdfplumber) - For PDF text extraction capabilities
- [Typer](https://github.com/tiangolo/typer) - For creating beautiful command-line interfaces
- [uv](https://github.com/astral-sh/uv) - For fast Python dependency management

---

_This tool is designed for production use and follows modern Python development practices._
