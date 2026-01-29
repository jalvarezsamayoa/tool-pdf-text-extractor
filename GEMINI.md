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

- `main.py`: The primary entry point and implementation of the CLI tool. (Note: `README.md` may refer to this as `pdf_text_extractor.py`, but `main.py` is the active file).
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

You can run the tool using `uv` or directly with Python if the environment is active:

```bash
# Using uv
uv run python main.py document.pdf

# Direct execution
python main.py document.pdf
```

### Common Commands

- **Extract all:** `python main.py doc.pdf`
- **Extract specific pages:** `python main.py doc.pdf --pages "1-3"`
- **Save to file:** `python main.py doc.pdf --output result.txt`
- **Verbose mode:** `python main.py doc.pdf --verbose`

## Agent Guidelines

- **Permissions:**
  - The agent must **always** explicitly ask the user if they want to proceed before executing any `git commit` or merge operations.
  - The agent must **never** push to a remote repository without specific authorization from the user.
- **Temporary Files:**
  - The agent must store all temporary files, scripts, or reports under the `tmp/` directory.

## Coding Conventions

- **Type Hinting:** Use standard Python type hints (`typing` module) for all function signatures.
- **CLI Framework:** Use `typer` decorators and types for arguments/options.
- **Logging:** Use `rich.logging.RichHandler` configured in `main.py` for all output. Avoid raw `print` statements for status updates; use `logger`.
- **Error Handling:** Use `typer.Exit` for CLI exit codes and user-facing errors.
- **Architectural Principles:** Strictly follow SOLID principles when modifying or extending the source code to ensure maintainability and scalability.
- **Test Driven Development:** Follow a strict TDD process (RED, GREEN, REFACTOR) for all code changes. Write failing tests first, implement the code to pass the tests, and then refactor.
  - **Refactor Definition:** In this project, "Refactor" explicitly means improving the code structure to strictly adhere to SOLID principles and ensuring zero `pylint` issues.
