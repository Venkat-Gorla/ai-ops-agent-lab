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
from presentation import (
    display_metrics,
)


def query_metrics(
    events: list[dict],
    filters: dict,
) -> list[dict]:
    return [
        event
        for event in events
        if all(
            event.get(key) == value
            for key, value in filters.items()
        )
    ]


def inspect_cw_metrics(events: list[dict]) -> None:
    metrics = extract_metric_events(events)

    bedrock_events = query_metrics(
        metrics,
        {"RemoteService": "AWS::BedrockRuntime"},
    )

    dynamodb_events = query_metrics(
        metrics,
        {"RemoteService": "AWS::DynamoDB"},
    )

    print(f"Metric events found: {len(metrics)}")

    print(f"\nBedrock events matched: {len(bedrock_events)}")
    display_metrics(
        bedrock_events,
        ["Latency", "InputTokens", "OutputTokens"],
    )

    print(f"\nDynamoDB events matched: {len(dynamodb_events)}")
    display_metrics(
        dynamodb_events,
        ["Latency", "Error", "Fault", "Throttle"],
    )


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
