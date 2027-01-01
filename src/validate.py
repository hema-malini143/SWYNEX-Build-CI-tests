
import json
from pathlib import Path

REQUIRED_FIELDS = {
    "run_id",
    "stage",
    "status",
    "duration_seconds",
    "version",
}


def validate_records(records):
    """Validate a list of synthetic delivery records."""
    errors = []

    if not isinstance(records, list):
        return ["Input must contain a JSON list of records."]

    if not records:
        return ["Input contains no records."]

    seen_run_ids = set()

    for index, record in enumerate(records, start=1):
        if not isinstance(record, dict):
            errors.append(f"Record {index}: must be a JSON object.")
            continue

        missing_fields = REQUIRED_FIELDS - record.keys()

        if missing_fields:
            errors.append(
                f"Record {index}: missing fields: "
                f"{', '.join(sorted(missing_fields))}"
            )
            continue

        run_id = record["run_id"]

        if not isinstance(run_id, str) or not run_id.strip():
            errors.append(f"Record {index}: run_id must be non-empty text.")
        elif run_id in seen_run_ids:
            errors.append(f"Record {index}: duplicate run_id '{run_id}'.")
        else:
            seen_run_ids.add(run_id)

        duration = record["duration_seconds"]

        if (
            isinstance(duration, bool)
            or not isinstance(duration, (int, float))
            or duration < 0
        ):
            errors.append(
                f"Record {index}: duration_seconds must be a "
                "non-negative number."
            )

        for field in ("stage", "status", "version"):
            value = record[field]
            if not isinstance(value, str) or not value.strip():
                errors.append(
                    f"Record {index}: {field} must be non-empty text."
                )

    return errors


def main():
    project_root = Path(__file__).resolve().parent.parent
    input_file = project_root / "input" / "mock-input.json"

    try:
        with input_file.open("r", encoding="utf-8") as file:
            records = json.load(file)
    except FileNotFoundError:
        print(f"ERROR: Input file not found: {input_file}")
        raise SystemExit(1)
    except json.JSONDecodeError as error:
        print(f"ERROR: Invalid JSON: {error}")
        raise SystemExit(1)

    errors = validate_records(records)

    if errors:
        print("VALIDATION FAILED")
        for error in errors:
            print(f"- {error}")
        raise SystemExit(1)

    print(f"VALIDATION PASSED: {len(records)} records checked.")


if __name__ == "__main__":
    main()
