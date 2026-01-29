# Tasks: GitHub Pipeline (Build, Test, Release)

**Input**: Design documents from `/specs/001-github-pipeline/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, quickstart.md

**Tests**: Tests are implicitly verified by pushing to GitHub and observing workflow runs.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create `.github/workflows/` directory in repository root
- [x] T002 [P] Create initial `.github/workflows/ci.yml` with workflow name and trigger definitions
- [x] T003 [P] Create initial `.github/workflows/release.yml` with `workflow_dispatch` trigger

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Setup `astral-sh/setup-uv` action in `.github/workflows/ci.yml`
- [x] T005 [P] Setup `astral-sh/setup-uv` action in `.github/workflows/release.yml`
- [x] T006 [P] Configure GitHub Actions Cache for `uv` in both workflows

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: User Story 1 - Continuous Integration (Build & Test) (Priority: P1) 🎯 MVP

**Goal**: Automatically build and test on every push and pull request to ensure code quality.

**Independent Test**: Push any commit to a feature branch and verify that the "Build and Test" workflow triggers and runs the test suite via `make test`.

### Implementation for User Story 1

- [x] T007 [US1] Implement test job in `.github/workflows/ci.yml` running `make test`
- [x] T008 [US1] Configure coverage enforcement (`--cov-fail-under=95`) in `.github/workflows/ci.yml`
- [x] T009 [US1] Add job summary or detailed test output reporting to CI workflow

**Checkpoint**: User Story 1 is fully functional and testable independently.

---

## Phase 4: User Story 2 - On-Demand Automated Release (Priority: P2)

**Goal**: Manually trigger a release process that tags the repository and creates a GitHub Release.

**Independent Test**: Manually trigger the "Release" workflow from the Actions tab on `main` branch and verify a new tag and release are created.

### Implementation for User Story 2

- [x] T010 [US2] Implement version extraction from `pyproject.toml` using `grep`/`sed` in `.github/workflows/release.yml`
- [x] T011 [US2] Implement validation to ensure the Git tag doesn't already exist in `.github/workflows/release.yml`
- [x] T012 [US2] Implement automated Git tagging and GitHub Release creation in `.github/workflows/release.yml`
- [x] T013 [US2] Configure concurrency group in `.github/workflows/release.yml` to prevent race conditions

**Checkpoint**: User Story 2 is fully functional and testable independently.

---

## Phase 5: User Story 3 - Linting and Quality Checks (Priority: P3)

**Goal**: Ensure code remains compliant with project standards (10/10 pylint score).

**Independent Test**: Push code with a minor linting violation and verify that the CI pipeline fails.

### Implementation for User Story 3

- [x] T014 [US3] Implement lint job in `.github/workflows/ci.yml` running `make lint`
- [x] T015 [US3] Ensure CI workflow fails if linting or tests fail (exit code enforcement)

**Checkpoint**: All user stories are now functional.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Final refinements and documentation

- [x] T016 [P] Add GitHub Actions status badges to `README.md`
- [x] T017 [P] Verify `quickstart.md` release instructions against the final implementation
- [x] T018 Run a full end-to-end test of the release process on a dummy version

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS US1 and US2
- **User Stories (Phase 3+)**: Depend on Foundational phase completion
- **Polish (Final Phase)**: Depends on all user stories being complete

### Parallel Opportunities

- T002 and T003 (Skeletons)
- T005 and T006 (Foundation setup in different files)
- User Story 1 and User Story 2 can be developed in parallel once Foundational phase is done.
- T016 and T017 (Polish)

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1 & 2.
2. Complete Phase 3 (US1).
3. **VALIDATE**: Push to GitHub and check CI status.

### Incremental Delivery

1. Foundation ready.
2. Add CI (US1) -> MVP status.
3. Add Release (US2) -> Automated deployment.
4. Add Linting (US3) -> Quality enforcement.
