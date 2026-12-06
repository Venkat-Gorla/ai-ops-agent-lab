from datetime import datetime, timezone
from agent_core.trace_analysis import (
    build_span_tree,
)
from agent_core.report import (
    display_span,
)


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


def display_traces(traces: dict[str, list[dict]]) -> None:
    print(f"\nTraces found: {len(traces)}")

    for trace_id, trace_spans in traces.items():
        roots = build_span_tree(trace_spans)
        assert len(roots) == 1

        print("\n" + "=" * 50)
        print(f"Trace: {trace_id}")
        print(f"Total spans: {len(trace_spans)}\n")

        print(f"{'SPAN':<53} {'DURATION':>10} {'SPAN ID':<12} {'PARENT ID'}")
        print("-" * 95)

        for root in roots:
            display_span(root)


def display_metrics(
    events: list[dict],
    metric_names: list[str],
) -> None:
    for name in metric_names:
        measurements = [
            event[name]
            for event in events
            if isinstance(event.get(name), dict)
            and "Sum" in event[name]
            and "Count" in event[name]
        ]

        if not measurements:
            continue

        total = sum(item["Sum"] for item in measurements)
        count = sum(item["Count"] for item in measurements)

        print(f"{name:<20} Sum: {total:<10,.2f}  Count: {count:g}")
