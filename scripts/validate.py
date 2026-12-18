
import argparse
import csv
import sys
from pathlib import Path

# Project directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Default input and output paths
INPUT_FILE = PROJECT_ROOT / "data" / "original" / "practice-data.csv"
OUTPUT_DIR = PROJECT_ROOT / "data" / "output"

# Required CSV columns
REQUIRED_COLUMNS = [
    "run_id",
    "stage",
    "status",
    "duration_seconds",
    "version",
]


def validate_record(record, seen_run_ids):
    """Validate one CSV record and return a list of errors."""

    errors = []

    # Check required fields
    for field in REQUIRED_COLUMNS:
        if not record[field].strip():
            errors.append(f"{field} cannot be empty")

    # Check run_id uniqueness
    run_id = record["run_id"].strip()

    if run_id:
        if run_id in seen_run_ids:
            errors.append(f"Duplicate run_id: {run_id}")
        else:
            seen_run_ids.add(run_id)

    # Check duration
    duration = record["duration_seconds"].strip()

    if duration:
        try:
            duration_value = int(duration)

            if duration_value < 0:
                errors.append("duration_seconds cannot be negative")

        except ValueError:
            errors.append("duration_seconds must be an integer")

    return errors


def main():
    """Read, validate and separate CSV records."""

    parser = argparse.ArgumentParser(
        description="Validate delivery pipeline CSV data."
    )

    parser.add_argument(
        "--input",
        type=Path,
        default=INPUT_FILE,
        help="Path to the input CSV file.",
    )

    parser.add_argument(
        "--output-dir",
        type=Path,
        default=OUTPUT_DIR,
        help="Directory for validation output files.",
    )

    args = parser.parse_args()

    input_file = args.input.resolve()
    output_dir = args.output_dir.resolve()

    validated_file = output_dir / "validated-data.csv"
    rejected_file = output_dir / "rejected-records.csv"

    # Check input file
    if not input_file.is_file():
        print(f"ERROR: Input file not found: {input_file}")
        return 1

    if input_file.stat().st_size == 0:
        print("ERROR: Input file is empty.")
        return 1

    valid_records = []
    rejected_records = []
    seen_run_ids = set()

    try:
        with input_file.open(
            "r",
            newline="",
            encoding="utf-8-sig",
        ) as csv_file:

            reader = csv.DictReader(csv_file)

            # Check CSV header
            if reader.fieldnames is None:
                print("ERROR: CSV header is missing.")
                return 1

            if (
                len(reader.fieldnames) != len(set(reader.fieldnames))
                or set(reader.fieldnames) != set(REQUIRED_COLUMNS)
            ):
                print("ERROR: CSV columns do not match the required schema.")
                return 1

            # Validate each record
            for row_number, record in enumerate(reader, start=2):

                # Ignore completely blank rows
                if all(
                    not (value or "").strip()
                    for value in record.values()
                ):
                    continue

                # Check missing or extra columns
                if None in record or any(
                    value is None for value in record.values()
                ):
                    rejected_records.append({
                        "row_number": row_number,
                        "record": record,
                        "errors": "Incorrect number of columns",
                    })
                    continue

                errors = validate_record(record, seen_run_ids)

                if errors:
                    rejected_records.append({
                        "row_number": row_number,
                        "record": record,
                        "errors": "; ".join(errors),
                    })
                else:
                    valid_records.append(record)

    except (OSError, UnicodeError, csv.Error) as error:
        print(f"ERROR: Could not read CSV: {error}")
        return 1

    # Create output directory only after successful input reading
    try:
        output_dir.mkdir(parents=True, exist_ok=True)

        # Write valid records
        with validated_file.open(
            "w",
            newline="",
            encoding="utf-8",
        ) as output_file:

            writer = csv.DictWriter(
                output_file,
                fieldnames=REQUIRED_COLUMNS,
            )
            writer.writeheader()
            writer.writerows(valid_records)

        # Write rejected records
        with rejected_file.open(
            "w",
            newline="",
            encoding="utf-8",
        ) as output_file:

            fieldnames = [
                "row_number",
                *REQUIRED_COLUMNS,
                "errors",
            ]

            writer = csv.DictWriter(
                output_file,
                fieldnames=fieldnames,
            )
            writer.writeheader()

            for rejected in rejected_records:
                output_row = {
                    "row_number": rejected["row_number"],
                    **rejected["record"],
                    "errors": rejected["errors"],
                }
                writer.writerow(output_row)

    except (OSError, csv.Error) as error:
        print(f"ERROR: Could not write output files: {error}")
        return 1

    # Display validation summary
    print("Validation completed.")
    print(f"Valid records: {len(valid_records)}")
    print(f"Rejected records: {len(rejected_records)}")
    print(f"Validated output: {validated_file}")
    print(f"Rejected output: {rejected_file}")

    if rejected_records:
        print("RESULT: FAILED - Some records were rejected.")
        return 1

    print("RESULT: PASSED - All records are valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
