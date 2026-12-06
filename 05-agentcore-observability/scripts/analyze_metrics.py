"""
uv run scripts/analyze_metrics.py
"""

import boto3
from analyze_agentcore import (
    discover_telemetry,
    fetch_log_events,
)
from telemetry import (
    extract_metric_events,
)


def inspect_event_structure(events: list[dict]) -> None:
    for index, payload in enumerate(events, start=1):
        print(f"Event {index}: {list(payload.keys())}")


def inspect_cw_metrics(events) -> None:
    metrics = extract_metric_events(events)
    inspect_event_structure(metrics)


def main() -> None:
    logs_client = boto3.client("logs")

    inventory = discover_telemetry(logs_client)
    assert len(inventory) >= 1

    group = inventory[0]
    events = fetch_log_events(
        logs_client,
        group["log_group"],
        "spans",
        limit=100,
    )

    inspect_cw_metrics(events)


if __name__ == "__main__":
    main()
