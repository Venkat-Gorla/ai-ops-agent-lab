"""
uv run scripts/analyze_agentcore.py
"""

import boto3
from presentation import (
    display_inventory,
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


def main() -> None:
    logs_client = boto3.client("logs")

    inventory = discover_telemetry(logs_client)
    display_inventory(inventory)


if __name__ == "__main__":
    main()
