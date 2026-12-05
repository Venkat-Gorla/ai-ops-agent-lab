"""
uv run scripts/inspect_telemetry.py
"""

import json
from collections import Counter
import boto3
from analyze_agentcore import (
    discover_telemetry,
    fetch_log_events,
)


def classify_event(message: str) -> str:
    try:
        payload = json.loads(message)
    except (TypeError, json.JSONDecodeError):
        return "non_json"

    if "resourceSpans" in payload:
        return "otlp_spans"

    if "resourceMetrics" in payload:
        return "otlp_metrics"

    if "resourceLogs" in payload:
        return "otlp_logs"

    if "_aws" in payload or "CloudWatchMetrics" in payload:
        return "cloudwatch_metrics"

    return "unknown_json"


def summarize_events(events: list[dict]) -> None:
    counts = Counter(
        classify_event(event.get("message", ""))
        for event in events
    )

    print(f"Events fetched: {len(events)}")
    print("\nEvent types:")

    for event_type, count in counts.most_common():
        percentage = count / len(events) * 100 if events else 0
        print(f"{event_type:<22} {count:>5} ({percentage:5.1f}%)")


def main() -> None:
    logs_client = boto3.client("logs")

    inventory = discover_telemetry(logs_client)

    if not inventory:
        print("No log groups found.")
        return

    group = inventory[0]
    spans_stream = next(
        (
            stream
            for stream in group["streams"]
            if stream["logStreamName"] == "spans"
        ),
        None,
    )

    if spans_stream is None:
        print("Spans stream not found.")
        return

    events = fetch_log_events(
        logs_client,
        group["log_group"],
        spans_stream["logStreamName"],
    )

    summarize_events(events)


if __name__ == "__main__":
    main()
