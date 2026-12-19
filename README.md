# Delivery Pipeline

A simulated DevOps delivery pipeline project demonstrating Git-based collaboration, CSV data validation, automated CI checks, and a controlled release workflow.

This project was created as part of a DevOps internship task to demonstrate how changes can be developed, validated, and integrated through a structured repository workflow.

## Project Objectives

- Set up a Git repository with a structured branch workflow.
- Preserve the original practice dataset.
- Implement CSV validation using Python.
- Automate validation checks using GitHub Actions.
- Demonstrate a pull-request-based integration workflow.
- Document assumptions, test scenarios, and validation results.

## Technologies Used

| Technology | Purpose |
|---|---|
| Git | Version control and branch management |
| GitHub | Repository hosting and pull requests |
| Python 3.12 | CSV validation |
| GitHub Actions | Automated CI checks |
| CSV | Input data and test cases |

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
│   └── assumptions.md
│
├── evidence/
│
├── scripts/
│   └── validate.py
│
├── .gitignore
└── README.md
```

Generated validation outputs are written locally and are excluded from Git.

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

No third-party Python packages are required. The validation script uses Python's standard library.

### Run Validation

Run the validator against the supplied practice dataset:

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

## Automated CI Workflow

The GitHub Actions workflow is defined in:

`.github/workflows/ci.yml`

It runs on pushes to branches and pull requests targeting `main`.

The workflow performs:

1. Python environment setup.
2. Python syntax validation.
3. Normal input validation.
4. Empty input validation.
5. Negative duration validation.

The workflow checks both successful and expected failure cases. For example, an invalid input should be rejected by the validator, and the CI test should pass when that rejection happens as expected.

## Validation Results

The following scenarios were executed and verified:

| Test ID | Scenario | Observed Result |
|---|---|---|
| T01 | Normal practice dataset | 24 valid records, 0 rejected |
| T02 | Empty input file | Validation stopped with an empty-file error |
| T03 | Negative duration | 1 invalid record rejected |

The CI workflow also completed successfully for these test scenarios.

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

Additional decisions are documented in [`docs/assumptions.md`](docs/assumptions.md).

## Project Scope

This project demonstrates a basic repository-based delivery workflow with automated data validation.

It is a simulated practice environment and does not connect to production infrastructure or real delivery systems.