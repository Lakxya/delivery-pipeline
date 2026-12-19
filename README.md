# Delivery Pipeline

A simulated DevOps delivery pipeline project demonstrating Git-based collaboration, CSV data validation, automated quality checks, and a controlled release workflow.

This project was created as part of a DevOps internship task to demonstrate how changes can be developed, validated, and integrated through a structured repository workflow.

## Project Objectives

- Set up a Git repository with a structured branch workflow.
- Preserve the original practice dataset.
- Implement CSV validation using Python.
- Add automated linting and testing checks.
- Run quality checks through GitHub Actions.
- Demonstrate a pull-request-based integration workflow.
- Document assumptions, test scenarios, and validation results.

## Technologies Used

| Technology | Purpose |
|---|---|
| Git | Version control and branch management |
| GitHub | Repository hosting and pull requests |
| Python 3.12+ | CSV validation and automated tests |
| Ruff | Python linting |
| Pytest | Automated testing |
| GitHub Actions | CI automation |
| CSV | Input data and validation results |

## Repository Structure

```text
delivery-pipeline/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── data/
│   ├── original/
│   │   ├── data-dictionary.csv
│   │   ├── practice-data.csv
│   │   └── validation-template.csv
│   │
│   └── test-inputs/
│       ├── empty.csv
│       └── negative-duration.csv
│
├── docs/
│   ├── assumptions.md
│   └── validation-results.csv
│
├── scripts/
│   └── validate.py
│
├── tests/
│   └── test_validate.py
│
├── .gitignore
├── pyproject.toml
├── requirements-dev.txt
└── README.md
```

Generated validation outputs and temporary test files are excluded from Git.

## Getting Started

### Requirements

- Python 3.12 or later
- Git
- A GitHub account (for repository and CI workflow access)

### Clone the Repository

```bash
git clone https://github.com/Lakxya/delivery-pipeline.git
cd delivery-pipeline
```

### Run the CSV Validator

The validator uses Python's standard library, so no third-party packages are needed for basic validation.

Run it against the supplied practice dataset:

```bash
python scripts/validate.py
```

You can also provide a different input file:

```bash
python scripts/validate.py --input data/test-inputs/negative-duration.csv
```

To specify a separate output directory:

```bash
python scripts/validate.py --output-dir data/output
```

The script generates:

- `validated-data.csv` — records that passed validation.
- `rejected-records.csv` — records that failed validation, including their rejection reasons.

These files are generated when the script runs and are not committed to the repository.

## Validation Rules

The validator applies the following checks:

| Rule | Description |
|---|---|
| VR01 | `run_id` must not be empty. |
| VR02 | `run_id` must be unique. |
| VR03 | `stage` must not be empty. |
| VR04 | `status` must not be empty. |
| VR05 | `duration_seconds` must be a valid non-negative integer. |
| VR06 | `version` must not be empty. |

Invalid records are rejected rather than silently modified. The original input file is preserved.

For more details, see [`docs/assumptions.md`](docs/assumptions.md).

## Development Setup

Task 2 introduces Ruff and Pytest for automated quality checks.

Create and activate a virtual environment:

```bash
python -m venv .venv
```

On Git Bash:

```bash
source .venv/Scripts/activate
```

On Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install the development dependencies:

```bash
python -m pip install -r requirements-dev.txt
```

The development dependencies are separate from the CSV validator's runtime requirements.

## Linting

Ruff is used to check Python code for common errors, style issues, and import organization.

Run:

```bash
ruff check .
```

The Ruff configuration is maintained in `pyproject.toml`.

## Automated Tests

Pytest is used to test the CSV validator with different input scenarios.

Run all tests:

```bash
pytest -v
```

The automated tests cover:

- Normal practice dataset.
- Empty input file.
- Negative duration constraint violation.
- Missing input file.

Temporary files are used for test scenarios where required, so the original practice dataset remains unchanged.

## Automated CI Workflow

The GitHub Actions workflow is defined in:

`.github/workflows/ci.yml`

It runs on pushes to branches and pull requests targeting `main`.

The workflow performs the following steps:

1. Checks out the repository.
2. Sets up Python 3.12.
3. Installs development dependencies.
4. Runs Ruff lint checks.
5. Runs the Pytest test suite.

Both quality gates must pass for the workflow to succeed.

A test for invalid input is considered successful when the validator rejects that input as expected and the test assertions confirm the correct behaviour.

## Validation Results

The following scenarios were tested locally:

| Test ID | Scenario | Expected Behaviour |
|---|---|---|
| T01 | Normal practice dataset | 24 valid records and 0 rejected records |
| T02 | Empty input | Input rejected with an empty-file error |
| T03 | Negative duration | Invalid record rejected with the appropriate reason |
| T04 | Missing input | Input rejected with a file-not-found error |

The local automated test run completed with **4 passed**.

The detailed expected results, observed results, and test evidence are recorded in [`docs/validation-results.csv`](docs/validation-results.csv).

GitHub Actions results should be checked separately after the updated workflow is pushed.

## Git Workflow

The repository uses the following development approach:

- `main` contains the integrated project.
- `feature/*` branches are used for development changes.
- Changes are pushed to GitHub through feature branches.
- Pull requests are used to review and merge changes into `main`.
- GitHub Actions runs automated checks during the integration process.

## Assumptions and Limitations

- The supplied practice dataset is synthetic.
- `run_id` is preserved as text.
- `duration_seconds` represents whole seconds.
- Completely blank CSV lines are ignored.
- Invalid records are not automatically corrected.
- The supplied data dictionary does not define exhaustive allowed values for `stage` or `status`.
- No maximum duration or strict version format has been introduced because these constraints were not specified.
- The tests use sample data and do not connect to production infrastructure.

Additional decisions are documented in [`docs/assumptions.md`](docs/assumptions.md).

## Project Scope

This project demonstrates a basic repository-based delivery workflow with CSV validation, automated testing, linting, and CI integration.

It is a simulated practice environment and does not connect to production infrastructure or real delivery systems.