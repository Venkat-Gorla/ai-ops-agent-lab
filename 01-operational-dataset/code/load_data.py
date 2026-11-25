from datetime import datetime
import ulid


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
