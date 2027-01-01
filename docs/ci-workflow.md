 Continuous Integration Workflow

 Overview

This project uses GitHub Actions to automate code quality
checks and testing.

 Workflow Triggers

The workflow runs automatically when:

- Code is pushed to main or develop branches.
- A pull request is created for main or develop branches.

 Execution Environment

- Operating System: Ubuntu Latest
- Python Version: 3.12

 CI Pipeline Steps

1. Checkout repository
2. Set up Python
3. Install project dependencies
4. Run Ruff linting
5. Execute automated tests

 Commands Used

Ruff:
`ruff check src tests`

Pytest:
`pytest -v`

 Verification Result

- Ruff linting: Passed
- Automated tests: 3 passed
- GitHub Actions: Successful

 Conclusion

The CI workflow successfully automates linting and
testing whenever code changes are pushed to GitHub.