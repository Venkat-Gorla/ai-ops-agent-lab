"""
python scripts/analyze_local_traces.py
"""

import json
import sys
from pathlib import Path

TRACE_DIR = Path("agentcore/.cli/traces/otlp")
NANOSECONDS_PER_MILLISECOND = 1_000_000


def get_trace_file() -> Path | None:
    if len(sys.argv) > 1:
        return Path(sys.argv[1])

    files = sorted(
        TRACE_DIR.glob("*.otlp.jsonl"),
        key=lambda path: path.stat().st_mtime,
    )

    return files[-1] if files else None


def load_spans(path: Path) -> list[dict]:
    spans = []

    with path.open(encoding="utf-8") as file:
        for line in file:
            data = json.loads(line)

            for resource in data.get("resourceSpans", []):
                for scope in resource.get("scopeSpans", []):
                    spans.extend(scope.get("spans", []))

    return spans


def build_span_tree(spans: list[dict]) -> list[dict]:
    span_map = {span["spanId"]: {**span, "children": []} for span in spans}
    roots = []

    for span in span_map.values():
        parent_id = span.get("parentSpanId")

        if parent_id in span_map:
            span_map[parent_id]["children"].append(span)
        else:
            roots.append(span)

    for span in span_map.values():
        span["children"].sort(key=lambda item: int(item["startTimeUnixNano"]))

    roots.sort(key=lambda item: int(item["startTimeUnixNano"]))

    return roots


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


def display_trace_summary(path: Path, spans: list[dict]) -> None:
    print(f"\nTrace file: {path.name}")

    if not spans:
        print("No spans found in trace file.")
        return

    print(f"Total spans: {len(spans)}\n")

    print(f"{'SPAN':<53} {'DURATION':>10} {'SPAN ID':<12} {'PARENT ID'}")
    print("-" * 95)

    for root in build_span_tree(spans):
        display_span(root)


def extract_token_usage(span: dict) -> dict | None:
    usage = {}

    for attribute in span.get("attributes", []):
        key = attribute.get("key")

        if key == "gen_ai.usage.input_tokens":
            usage["input_tokens"] = int(attribute["value"]["intValue"])

        elif key == "gen_ai.usage.output_tokens":
            usage["output_tokens"] = int(attribute["value"]["intValue"])

    return usage or None


def aggregate_token_usage(spans: list[dict]) -> dict:
    total_usage = {"input_tokens": 0, "output_tokens": 0}

    for span in spans:
        if span.get("name") == "invoke_agent Strands Agents":
            usage = extract_token_usage(span)

            if usage:
                total_usage["input_tokens"] += usage.get("input_tokens", 0)
                total_usage["output_tokens"] += usage.get("output_tokens", 0)

    return total_usage


def display_token_usage(spans: list[dict]) -> None:
    total_usage = aggregate_token_usage(spans)

    print("\nToken Usage Summary:")
    print(f"Input Tokens: {total_usage['input_tokens']}")
    print(f"Output Tokens: {total_usage['output_tokens']}")


def main() -> None:
    path = get_trace_file()

    if path is None:
        print("No trace files found.")
        return

    if not path.is_file():
        print(f"Trace file not found: {path}")
        return

    spans = load_spans(path)
    display_trace_summary(path, spans)
    display_token_usage(spans)


if __name__ == "__main__":
    main()
