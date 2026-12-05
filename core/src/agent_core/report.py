NANOSECONDS_PER_MILLISECOND = 1_000_000


def display_span(span: dict, depth: int = 0) -> None:
    start = int(span["startTimeUnixNano"])
    end = int(span["endTimeUnixNano"])
    duration_ms = (end - start) / NANOSECONDS_PER_MILLISECOND

    span_id = span.get("spanId", "")
    parent_id = span.get("parentSpanId", "")

    name = f"{'    ' * depth}{span.get('name', 'unknown')}"[:52]

    print(
        f"{name:<53} "
        f"{duration_ms:>8.2f} ms "
        f"{span_id[:10]:<12} "
        f"{parent_id[:10] or '-'}"
    )

    for child in span["children"]:
        display_span(child, depth + 1)
