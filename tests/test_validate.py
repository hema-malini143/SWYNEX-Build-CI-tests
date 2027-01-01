
import sys
from pathlib import Path

# Allow tests to import the validation module from src.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from validate import validate_records


def valid_record():
    return {
        "run_id": "RUN-TEST-001",
        "stage": "processing",
        "status": "pending",
        "duration_seconds": 41,
        "version": "Version 1",
    }


def test_t01_normal_input():
    records = [valid_record()]

    errors = validate_records(records)

    assert errors == []


def test_t02_empty_input():
    records = []

    errors = validate_records(records)

    assert any("no records" in error.lower() for error in errors)


def test_t03_negative_duration():
    record = valid_record()
    record["duration_seconds"] = -10

    errors = validate_records([record])

    assert any(
        "non-negative number" in error.lower()
        for error in errors
    )
