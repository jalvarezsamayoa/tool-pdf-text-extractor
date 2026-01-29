# Gemini Context: PDF Text Extractor

## Project Overview

This is a command-line tool designed to extract text and metadata from PDF files. It is built with Python and utilizes `pdfplumber` for extraction, `typer` for the CLI interface, and `rich` for formatted output.

## Technical Architecture

- **Language:** Python 3.8+
- **Core Libraries:**
  - `pdfplumber`: For parsing PDFs and extracting text/metadata.
  - `typer`: For building the command-line interface.
  - `rich`: For enhanced console output and logging.
- **Dependency Management:** `uv` is the preferred tool, falling back to `pip`. Configuration is in `pyproject.toml`.
- **Testing & Quality Assurance:**
  - `pytest`: For running the test suite.
  - `pylint`: For static code analysis and linting.
  - `markdownlint`: For linting and fixing Markdown files.

## Key Files & Structure

- `pdf2text/`: The source code package.
  - `cli.py`: The primary entry point and CLI implementation (using `typer`).
  - `core.py`: Core logic for PDF processing and metadata extraction.
  - `utils.py`: Utility functions for file handling and formatting.
  - `__main__.py`: Entry point for module execution (`python -m pdf2text`).
- `Makefile`: Automation for setup, cleanup, and running the project.
- `pyproject.toml`: Project metadata and dependencies.
- `uv.lock`: Locked dependencies for `uv`.

## Development Workflow

### Branching Strategy

This project uses a feature branch workflow.

- **Master/Main Branch:** The main branch is protected and should always be in a deployable state.
- **Feature Branches:** Create a new branch for every feature, bug fix, or documentation update.
  - Naming convention: `feature/short-description` or `fix/issue-description`.
- **Workflow:**
  1. Create a branch: `git checkout -b feature/my-new-feature`
  2. Implement changes.
  3. Verify with tests (`pytest`) and linting (`pylint`, `markdownlint`). **ALL** checks must pass before merging.
  4. Squash all commits on the feature branch into a single commit.
  5. Merge via Pull Request (or merge locally if working solo).

### Commit Messages

This project follows the **Conventional Commits** specification.

- **Structure:** `<type>[optional scope]: <description>`
- **Common Types:**
  - `feat`: A new feature
  - `fix`: A bug fix
  - `docs`: Documentation only changes
  - `style`: Changes that do not affect the meaning of the code (white-space, formatting, etc)
  - `refactor`: A code change that neither fixes a bug nor adds a feature
  - `perf`: A code change that improves performance
  - `test`: Adding missing tests or correcting existing tests
  - `chore`: Changes to the build process or auxiliary tools and libraries
- **Example:** `feat(parser): add support for encrypted PDFs`

### Setup

Use the `Makefile` to set up the environment:

```bash
make setup
```

### Running the Tool

You can run the tool using `uv` (as a tool or module) or directly with Python if the environment is active:

```bash
# Using uv (recommended)
uv run pdf2text extract document.pdf

# Using python module
python -m pdf2text extract document.pdf
```

### Common Commands

- **Extract all:** `pdf2text extract doc.pdf`
- **Extract specific pages:** `pdf2text extract doc.pdf --pages "1-3"`
- **Save to file:** `pdf2text extract doc.pdf --output result.txt`
- **Verbose mode:** `pdf2text extract doc.pdf --verbose`

## Agent Guidelines

- **Permissions:**
  - The agent must **always** explicitly ask the user if they want to proceed before executing any `git commit` or merge operations.
  - The agent must **never** push to a remote repository without specific authorization from the user.
- **Temporary Files:**
  - The agent must store all temporary files, scripts, or reports under the `tmp/` directory.
- **Code Coverage:**
  - The agent must maintain at least **95% test coverage** for all files within the `pdf2text/` package, excluding `__init__.py` and `__main__.py`.
  - Any code modifications or new features must include corresponding tests to ensure this threshold is met or exceeded.

## Coding Conventions

- **Type Hinting:** Use standard Python type hints (`typing` module) for all function signatures.
- **CLI Framework:** Use `typer` decorators and types for arguments/options.
- **Logging:** Use `rich.logging.RichHandler` configured in `pdf2text/cli.py` for all output. Avoid raw `print` statements for status updates; use `logger`.
- **Error Handling:** Use `typer.Exit` for CLI exit codes and user-facing errors.
- **Architectural Principles:** Strictly follow SOLID principles when modifying or extending the source code to ensure maintainability and scalability.
- **Test Driven Development:** Follow a strict TDD process (RED, GREEN, REFACTOR) for all code changes. Write failing tests first, implement the code to pass the tests, and then refactor.
  - **Refactor Definition:** In this project, "Refactor" explicitly means improving the code structure to strictly adhere to SOLID principles and ensuring zero `pylint` issues.

## Active Technologies

- Python 3.8+ + GitHub Actions, `uv`, `pytest`, `pylint`, `black`, `flake8` (001-github-pipeline)
- GitHub Actions Cache (for `uv` environment) (001-github-pipeline)

## Recent Changes

- 001-github-pipeline: Added Python 3.8+ + GitHub Actions, `uv`, `pytest`, `pylint`, `black`, `flake8`
