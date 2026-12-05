from datetime import datetime, timezone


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
