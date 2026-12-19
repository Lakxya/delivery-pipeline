import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
VALIDATOR = PROJECT_ROOT / "scripts" / "validate.py"


def test_normal_dataset(tmp_path):
    output_dir = tmp_path / "normal"

    result = subprocess.run(
        [
            sys.executable,
            str(VALIDATOR),
            "--input",
            str(PROJECT_ROOT / "data" / "original" / "practice-data.csv"),
            "--output-dir",
            str(output_dir),
        ],
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 0
    assert "Valid records: 24" in result.stdout
    assert "Rejected records: 0" in result.stdout

    validated_file = output_dir / "validated-data.csv"
    assert validated_file.exists()


def test_empty_input(tmp_path):
    input_file = tmp_path / "empty.csv"
    output_dir = tmp_path / "empty"

    input_file.write_text("", encoding="utf-8")

    result = subprocess.run(
        [
            sys.executable,
            str(VALIDATOR),
            "--input",
            str(input_file),
            "--output-dir",
            str(output_dir),
        ],
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 1
    assert "Input file is empty." in result.stdout


def test_negative_duration(tmp_path):
    input_file = tmp_path / "negative-duration.csv"
    output_dir = tmp_path / "negative"

    input_file.write_text(
        "run_id,stage,status,duration_seconds,version\n"
        "TEST-001,processing,pending,-10,Version 1\n",
        encoding="utf-8",
    )

    result = subprocess.run(
        [
            sys.executable,
            str(VALIDATOR),
            "--input",
            str(input_file),
            "--output-dir",
            str(output_dir),
        ],
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 1
    assert "Rejected records: 1" in result.stdout
    assert "duration_seconds cannot be negative" in (
        output_dir / "rejected-records.csv"
    ).read_text(encoding="utf-8")


def test_missing_input(tmp_path):
    input_file = tmp_path / "missing.csv"
    output_dir = tmp_path / "missing"

    result = subprocess.run(
        [
            sys.executable,
            str(VALIDATOR),
            "--input",
            str(input_file),
            "--output-dir",
            str(output_dir),
        ],
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 1
    assert "Input file not found:" in result.stdout
