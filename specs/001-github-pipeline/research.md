# Research: GitHub Pipeline Implementation

## Decisions

### 1. Extracting Version from `pyproject.toml`
- **Decision**: Use `grep` and `sed` to extract the version string from the `[project]` section of `pyproject.toml`.
- **Rationale**: Avoids adding dependencies like `yq` or `toml` parsers to the base runner. It's lightweight and reliable for the specific `pyproject.toml` format.
- **Alternatives considered**: 
    - `yq`: Requires installation.
    - Python script: Overkill for a single value.

### 2. Verifying Git Tag Existence
- **Decision**: Use `git rev-parse --verify v<version>` after fetching tags.
- **Rationale**: Direct and standard way to check for references in Git.
- **Alternatives considered**:
    - GitHub API: Requires complex authentication and `curl`.

### 3. Dependency and Environment Management
- **Decision**: Use `astral-sh/setup-uv` action.
- **Rationale**: Official action for `uv`, supports caching out of the box, and is significantly faster than `pip` based setups.
- **Alternatives considered**: 
    - `actions/setup-python` + `pip`: Slower, less efficient caching.

### 4. Enforcing Quality Gates (Linting & Coverage)
- **Decision**: 
    - Linting: `make lint` (fails if exit code != 0).
    - Coverage: `uv run pytest --cov=pdf2text --cov-fail-under=95`.
- **Rationale**: Reuses existing project tooling (`Makefile`) and uses `pytest-cov`'s built-in enforcement flag.
- **Alternatives considered**:
    - Custom bash script to parse coverage: Complex and error-prone.

## Best Practices
- Use `workflow_dispatch` for manual release to allow human oversight.
- Use `permissions: contents: write` for the release job to allow tagging.
- Implement concurrency groups to prevent multiple runs from interfering with each other.
