"""
uv run scripts/analyze_agentcore.py
"""

from datetime import datetime, timezone
import boto3

LOG_GROUP_PREFIX = (
    "/aws/bedrock-agentcore/runtimes/"
    "AIOpsAgent_default_ops_agent-"
)


def discover_log_groups(logs_client: object) -> list[dict]:
    paginator = logs_client.get_paginator("describe_log_groups")
    groups = []

    for page in paginator.paginate(
        logGroupNamePrefix=LOG_GROUP_PREFIX
    ):
        groups.extend(page.get("logGroups", []))

    return groups


def discover_log_streams(logs_client: object, log_group: str) -> list[dict]:
    paginator = logs_client.get_paginator("describe_log_streams")
    streams = []

    for page in paginator.paginate(
        logGroupName=log_group,
        orderBy="LastEventTime",
        descending=True,
    ):
        streams.extend(page.get("logStreams", []))

    return streams


def format_timestamp(timestamp: int | None) -> str:
    if timestamp is None:
        return "No events"

    return datetime.fromtimestamp(
        timestamp / 1000,
        tz=timezone.utc,
    ).strftime("%Y-%m-%d %H:%M:%S UTC")


def main() -> None:
    logs_client = boto3.client("logs")
    groups = discover_log_groups(logs_client)

    if not groups:
        print("No matching AgentCore log groups found.")
        return

    for group in groups:
        name = group["logGroupName"]
        retention = group.get("retentionInDays")
        stored_bytes = group.get("storedBytes", 0)

        print(f"\nLog Group: {name}")
        print("-" * 80)
        print(f"Retention: {retention if retention else 'No expiry policy'}")
        print(f"Stored:    {stored_bytes:,} bytes")

        streams = discover_log_streams(logs_client, name)

        print(f"\nLog Streams ({len(streams)})")
        print(f"{'NAME':55} {'STORED BYTES':>14}  LAST EVENT")
        print("-" * 100)

        for stream in streams:
            stream_name = stream["logStreamName"]
            size = stream.get("storedBytes", 0)
            last_event = format_timestamp(
                stream.get("lastEventTimestamp")
            )

            print(f"{stream_name:55} {size:14,}  {last_event}")


if __name__ == "__main__":
    main()
