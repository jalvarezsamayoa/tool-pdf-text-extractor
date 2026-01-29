<!--
Sync Impact Report:
- Version change: Template → 1.0.0
- Added Principles: Coding Standards, Architectural Integrity, Test-Driven Development, Workflow & Commits, Agent Safety & Operations.
- Templates: ✅ updated (Constitution is the source of truth).
- Notes: Initial ratification based on GEMINI.md context.
-->

# PDF Text Extractor Constitution

## Core Principles

### I. Coding Standards

**Strict adherence to Python type hinting, CLI conventions, and code quality tools.**

- **Type Hinting:** Use standard `typing` module for all function signatures.
- **CLI Framework:** Use `typer` decorators and types; use `typer.Exit` for error handling.
- **Logging:** Use `rich.logging.RichHandler` (via `logger`) instead of `print`.
- **Quality:** Code must pass `pylint` with zero issues; `markdownlint` for docs.

### II. Architectural Integrity

**SOLID principles are non-negotiable for maintainability and scalability.**

- **Single Responsibility:** Classes/functions must have one reason to change.
- **Open/Closed:** Open for extension, closed for modification.
- **Refactoring:** Means improving structure to strictly adhere to SOLID and ensuring zero linting issues.

### III. Test-Driven Development (NON-NEGOTIABLE)

**Red-Green-Refactor cycle is mandatory for all code changes.**

- **Red:** Write failing tests first (using `pytest`).
- **Green:** Implement minimal code to pass tests.
- **Refactor:** Improve code structure (SOLID) and ensure quality (pylint).
- **Verification:** ALL checks (test + lint) must pass before merging.

### IV. Workflow & Commits

**Feature branch workflow and Conventional Commits are enforced.**

- **Branching:** `feature/description` or `fix/description`.
- **Commits:** Follow `<type>[optional scope]: <description>` (e.g., `feat`, `fix`, `docs`, `refactor`).
- **Merging:** Squash commits on feature branch before merging via PR.

### V. Agent Safety & Operations

**Safety and user control are paramount.**

- **Permissions:** Agent MUST explicitly ask before `git commit` or merge; NEVER push without auth.
- **Files:** Store temporary files/scripts in `tmp/` directory.
- **Sandboxing:** Respect user system boundaries; explain critical commands.

## Technology Constraints

**Project-specific technology choices that must be respected.**

- **Language:** Python 3.8+
- **Dependency Management:** `uv` is preferred, fallback to `pip`.
- **Core Libraries:** `pdfplumber`, `typer`, `rich`.
- **Testing:** `pytest`.

## Governance

**The Constitution is the highest authority for project decisions.**

- **Amendments:** Must be documented via PR and increment the Constitution version.
- **Compliance:** All PRs and code reviews must verify compliance with these principles.
- **Precedence:** In case of conflict, this document supersedes other guidelines.

**Version**: 1.0.0 | **Ratified**: 2026-01-29 | **Last Amended**: 2026-01-29
