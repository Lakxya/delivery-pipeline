# Data Validation Assumptions

## 1. Purpose

This document records the validation rules and assumptions used in the simulated delivery pipeline project.

The rules below are project-defined validation decisions. They are not all explicitly specified in the supplied dataset documentation.

## 2. Input Dataset

Source: `data/original/practice-data.csv`

The dataset contains synthetic delivery pipeline records with five fields:

- `run_id`
- `stage`
- `status`
- `duration_seconds`
- `version`

The original input file will remain unchanged throughout the project.

## 3. Validation Rules

| ID | Field | Rule |
|---|---|---|
| VR01 | run_id | Must not be empty. |
| VR02 | run_id | Must be unique across records. |
| VR03 | stage | Must not be empty. |
| VR04 | status | Must not be empty. |
| VR05 | duration_seconds | Must contain a valid integer greater than or equal to zero. |
| VR06 | version | Must not be empty. |

## 4. Data Handling Decisions

- `run_id` will be preserved as text.
- `duration_seconds` represents whole seconds and must be a non-negative integer.
- Original field names and valid record values will be preserved.
- Empty trailing CSV rows will not be treated as data records.
- Invalid records will not be silently corrected.
- The original dataset will never be overwritten.
- Validation results will be written to separate output and evidence files.

## 5. Test Scenarios

| Test ID | Scenario | Expected result |
|---|---|---|
| T01 | Normal dataset | Valid records are accepted. |
| T02 | Empty input file | Validation fails with a clear error. |
| T03 | Negative duration | Invalid record is rejected. |

Actual observed results will be recorded only after executing the tests.

## 6. Limitations

- The supplied data dictionary does not define exhaustive allowed values for `stage` or `status`.
- It does not specify a maximum duration.
- It does not define a strict version format.
- Therefore, these constraints will not be invented or enforced in this implementation.