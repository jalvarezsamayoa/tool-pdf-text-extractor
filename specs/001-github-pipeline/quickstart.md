# Quickstart: Triggering a Release

To trigger a new release of `pdf2text`, follow these steps:

1.  **Update Version**: Change the `version` field in `pyproject.toml` on your feature branch.
2.  **Merge to Main**: Merge your changes into the `main` branch after passing all CI checks.
3.  **Trigger Workflow**:
    - Navigate to the **Actions** tab in the GitHub repository.
    - Select the **Manual Release** workflow from the left sidebar.
    - Click **Run workflow**.
    - Ensure the `main` branch is selected.
    - Click the green **Run workflow** button.
4.  **Verify**:
    - The workflow will extract the version, verify the tag doesn't exist, and create a new Git tag and GitHub Release.
    - Check the **Releases** section of the repository to confirm.
