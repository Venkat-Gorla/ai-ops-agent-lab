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

    if all(
        key in payload
        for key in ("traceId", "spanId", "name", "durationNano")
    ):
        return "otel_span"

    return "unknown_json"


def summarize_event_types(events):
    counts = Counter(
        classify_event(event.get("message", ""))
        for event in events
    )

    print("\nEvent types:")
    for event_type, count in counts.most_common():
        percentage = count / len(events) * 100 if events else 0
        print(f"{event_type:<22} {count:>5} ({percentage:5.1f}%)")


def summarize_span_names(events):
    span_names = Counter(
        json.loads(event["message"]).get("name", "unknown")
        for event in events
        if classify_event(event.get("message", "")) == "otel_span"
    )

    print("\nSpan names:")
    for name, count in span_names.most_common():
        print(f"{name:<40} {count:>5}")


def summarize_events(events: list[dict]) -> None:
    print(f"\nEvents fetched: {len(events)}")

    summarize_event_types(events)
    summarize_span_names(events)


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
        limit=100,
    )

    summarize_events(events)


if __name__ == "__main__":
    main()
