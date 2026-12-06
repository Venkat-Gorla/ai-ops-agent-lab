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


def display_metric_event(index: int, payload: dict) -> None:
    print(f"\nEvent {index}")
    print(f"Service:   {payload.get('Service', '-')}")
    print(f"Operation: {payload.get('Operation', '-')}")
    print(f"Source:    {payload.get('Telemetry.Source', '-')}")
    print(f"Remote Service:    {payload.get('RemoteService', '-')}")
    print(f"Remote Operation:  {payload.get('RemoteOperation', '-')}")

    for name, value in payload.items():
        if isinstance(value, dict) and "Sum" in value and "Count" in value:
            print(
                f"{name:<30} "
                f"Sum: {value['Sum']:>10.2f}  "
                f"Count: {value['Count']}"
            )


def inspect_cw_metrics(events: list[dict]) -> None:
    metrics = extract_metric_events(events)
    print(f"Metric events: {len(metrics)}")

    for index, payload in enumerate(metrics, start=1):
        display_metric_event(index, payload)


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
