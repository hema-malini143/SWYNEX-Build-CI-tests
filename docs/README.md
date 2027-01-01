 SWYNEX Task 02 – Build CI Tests

 Project Overview

This project focuses on automating Python code validation,
linting, and testing using GitHub Actions.

 Technologies Used

- Python
- Ruff
- Pytest
- Git
- GitHub Actions

 Project Structure

- input/ – Input datasets
- src/ – Python validation program
- tests/ – Automated test cases
- docs/ – Project documentation
- .github/workflows/ – CI workflow configuration

 Validation Results

- Total records checked: 24
- Validation status: PASSED

 Automated Testing

Three test cases were executed:

- T01 – Normal input
- T02 – Empty input
- T03 – Negative duration

Result: 3 tests passed.

 Code Quality

Ruff linting result: All checks passed.

 Continuous Integration

GitHub Actions automatically executes:

1. Checkout repository
2. Set up Python
3. Install dependencies
4. Run Ruff linting
5. Run automated tests

 GitHub Repository

https://github.com/hema-malini143/SWYNEX-Build-CI-tests