"""
uv run scripts/analyze_agentcore.py
"""

from datetime import datetime, timezone
import boto3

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


def format_timestamp(timestamp: int | None) -> str:
    if timestamp is None:
        return "No events"

    return datetime.fromtimestamp(
        timestamp / 1000,
        tz=timezone.utc,
    ).strftime("%Y-%m-%d %H:%M:%S UTC")


def display_inventory(inventory: list[dict]) -> None:
    if not inventory:
        print("No matching AgentCore log groups found.")
        return

    for group in inventory:
        retention = group["retention_days"]

        print(f"\nLog Group: {group['log_group']}")
        print("-" * 80)
        print(f"Retention: {retention if retention else 'No expiry policy'}")

        streams = group["streams"]

        print(f"\nLog Streams ({len(streams)})")
        print(f"{'NAME':55} LAST EVENT")
        print("-" * 80)

        for stream in streams:
            stream_name = stream["logStreamName"]
            last_event = format_timestamp(
                stream.get("lastEventTimestamp")
            )

            print(f"{stream_name:55} {last_event}")


def main() -> None:
    logs_client = boto3.client("logs")

    inventory = discover_telemetry(logs_client)
    display_inventory(inventory)


if __name__ == "__main__":
    main()
