"""
uv run code/load_data.py
"""

from pathlib import Path
import json
from datetime import datetime
import ulid
import boto3

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
TABLE_NAME = "ai-ops-agent-lab-operational-dataset"


def generate_ulid(timestamp: datetime, sequence: int) -> str:
    timestamp_ms = int(timestamp.timestamp() * 1000)

    ulid_bytes = (
        timestamp_ms.to_bytes(6, byteorder="big")
        + sequence.to_bytes(10, byteorder="big")
    )

    return str(ulid.from_bytes(ulid_bytes))


def build_record(record: dict, sequence: int) -> dict:
    """
    Build a DynamoDB-ready record with a deterministic ULID.
    """
    timestamp = datetime.fromisoformat(record["occurred_at"])
    record_id = generate_ulid(timestamp, sequence)

    record = record.copy()

    entity_type = record["entity_type"]
    record["SK"] = f"{entity_type}#{record_id}"
    record[f"{entity_type.lower()}_id"] = record_id

    return record


def load_records(
    filepath: Path,
    records: list[dict],
    sequence: int
) -> int:
    """
    Load JSON records and append DynamoDB-ready records to the shared list.
    """
    with open(filepath, encoding="utf-8") as file:
        source_records = json.load(file)

    for record in source_records:
        records.append(build_record(record, sequence))
        sequence += 1

    return sequence


def write_records(table_name: str, records: list[dict]) -> None:
    dynamodb = boto3.resource("dynamodb")
    table = dynamodb.Table(table_name)

    with table.batch_writer() as batch:
        for record in records:
            batch.put_item(Item=record)


def main():
    records = []
    sequence = 0

    with open(DATA_DIR / "services.json", encoding="utf-8") as file:
        records.extend(json.load(file))

    sequence = load_records(DATA_DIR / "incidents.json", records, sequence)
    sequence = load_records(DATA_DIR / "deployments.json", records, sequence)

    assert len(records) == 27
    assert sequence == 24

    print(f"Prepared {len(records)} records.")
    print(f"Final sequence: {sequence}")

    write_records(TABLE_NAME, records)

    print(f"Successfully submitted {len(records)} records to DynamoDB.")


if __name__ == "__main__":
    main()
