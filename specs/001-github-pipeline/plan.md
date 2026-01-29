# Implementation Plan: GitHub Pipeline (Build, Test, Release)

**Branch**: `001-github-pipeline` | **Date**: 2026-01-29 | **Spec**: [specs/001-github-pipeline/spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-github-pipeline/spec.md`

## Summary

The goal is to implement a robust CI/CD pipeline using GitHub Actions. The pipeline will consist of two primary workflows: 
1. **CI Workflow**: Automatically runs build, lint, and test suites on every push and pull request.
2. **Release Workflow**: A manually triggered workflow (`workflow_dispatch`) that extracts the version from `pyproject.toml`, verifies the tag doesn't exist, and creates a GitHub Release and Git tag. This ensures synchronization between code versioning and distribution tags.

## Technical Context

**Language/Version**: Python 3.8+  
**Primary Dependencies**: GitHub Actions, `uv`, `pytest`, `pylint`, `black`, `flake8`  
**Storage**: GitHub Actions Cache (for `uv` environment)  
**Testing**: `pytest` (with `pytest-cov` for coverage enforcement)  
**Target Platform**: GitHub Actions (Runner: `ubuntu-latest`)
**Project Type**: Python CLI Package  
**Performance Goals**: CI feedback < 5 minutes; Release creation < 10 minutes.  
**Constraints**: 
- Must enforce 10/10 `pylint` score.
- Must enforce 95% test coverage.
- Release must be manual and from `main` branch only.
- Version in `pyproject.toml` is the source of truth.

## Constitution Check

*GATE: Must pass before Phase 0 research. Passed post-design re-check.*

- [x] **Coding Standards**: YAML workflows will be linted and follow best practices.
- [x] **Architectural Integrity**: Separation of concerns between CI (automated) and CD (manual release).
- [x] **Test-Driven Development**: The pipeline enforces 95% coverage and 10/10 pylint score.
- [x] **Workflow & Commits**: Conventional commits enforced.
- [x] **Agent Safety**: manual triggers for critical release steps.

## Project Structure

### Documentation (this feature)

```text
specs/001-github-pipeline/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
└── quickstart.md        # Phase 1 output
```

### Source Code (repository root)

```text
.github/
└── workflows/
    ├── ci.yml           # Build, Lint, Test
    └── release.yml      # Manual Release & Tagging
```

**Structure Decision**: Standard GitHub Actions workflow layout.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

*No violations identified.*