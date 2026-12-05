"""
uv run scripts/analyze_agentcore.py
"""

import boto3
from agent_core.trace_analysis import (
    group_spans_by_trace,
    build_span_tree,
)
from telemetry import (
    extract_spans,
)

LOG_GROUP_PREFIX = (
    "/aws/bedrock-agentcore/runtimes/"
    "AIOpsAgent_default_ops_agent-"
)


def discover_log_groups(logs_client) -> list[dict]:
    paginator = logs_client.get_paginator("describe_log_groups")
    groups = []

    for page in paginator.paginate(
        logGroupNamePrefix=LOG_GROUP_PREFIX
    ):
        groups.extend(page.get("logGroups", []))

    return groups


def discover_log_streams(logs_client, log_group: str) -> list[dict]:
    paginator = logs_client.get_paginator("describe_log_streams")
    streams = []

    for page in paginator.paginate(
        logGroupName=log_group,
        orderBy="LastEventTime",
        descending=True,
    ):
        streams.extend(page.get("logStreams", []))

    return streams


def discover_telemetry(logs_client) -> list[dict]:
    groups = discover_log_groups(logs_client)
    inventory = []

    for group in groups:
        log_group = group["logGroupName"]

        inventory.append({
            "log_group": log_group,
            "retention_days": group.get("retentionInDays"),
            "streams": discover_log_streams(logs_client, log_group),
        })

    return inventory


def fetch_log_events(
    logs_client: object,
    log_group: str,
    stream_name: str,
    limit: int = 5,
) -> list[dict]:
    response = logs_client.get_log_events(
        logGroupName=log_group,
        logStreamName=stream_name,
        limit=limit,
        startFromHead=False,
    )

    return response.get("events", [])


def inspect_traces(events) -> None:
    spans = extract_spans(events)
    traces = group_spans_by_trace(spans)

    print(f"\nTraces found: {len(traces)}")

    for trace_id, trace_spans in traces.items():
        roots = build_span_tree(trace_spans)
        assert len(roots) == 1

        print(
            f"\n{trace_id}: "
            f"{len(trace_spans)} spans, "
            f"{len(roots)} root(s)"
        )

        print(roots[0]["name"])


def main() -> None:
    logs_client = boto3.client("logs")

    inventory = discover_telemetry(logs_client)
    if not inventory:
        print("No log groups found.")
        return

    group = inventory[0]
    events = fetch_log_events(
        logs_client,
        group["log_group"],
        "spans",
        limit=100,
    )

    inspect_traces(events)


if __name__ == "__main__":
    main()
