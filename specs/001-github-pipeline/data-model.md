# Data Model: GitHub Pipeline

## Entities

### 1. CI Workflow (Automated)
- **Trigger**: `push`, `pull_request` (on `main` and feature branches).
- **Stages**:
    - **Lint**: Runs `make lint` (Black, Flake8, Pylint).
    - **Test**: Runs `make test` with coverage enforcement.

### 2. Release Workflow (Manual)
- **Trigger**: `workflow_dispatch` (only on `main`).
- **Data Attributes**:
    - `Version`: Extracted from `pyproject.toml`.
    - `Tag Name`: Generated as `v<Version>`.
- **Validation Rules**:
    - `Version` MUST match semantic versioning format.
    - `Tag Name` MUST NOT already exist in the repository.
    - Workflow MUST be running on the `main` branch.

### 3. Artifacts
- **Type**: Source Distribution (`tar.gz`).
- **Origin**: Automatically packaged by GitHub's release action.
