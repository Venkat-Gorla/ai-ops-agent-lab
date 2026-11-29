"""
python scripts/summarize_traces.py
"""

import json
import sys
from pathlib import Path

TRACE_DIR = Path("agentcore/.cli/traces/otlp")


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


def display_trace_summary(path: Path, spans: list[dict]) -> None:
    print(f"\nTrace file: {path.name}")

    if not spans:
        print("No spans found in trace file.")
        return

    print(f"Total spans: {len(spans)}\n")

    print(f"{'SPAN':<48} {'DURATION':>10} {'SPAN ID':<12} {'PARENT ID'}")
    print("-" * 95)

    for span in spans:
        start = int(span["startTimeUnixNano"])
        end = int(span["endTimeUnixNano"])
        duration_ms = (end - start) / 1_000_000

        span_id = span.get("spanId", "")
        parent_id = span.get("parentSpanId", "")

        print(
            f"{span.get('name', 'unknown')[:47]:<48} "
            f"{duration_ms:>8.2f} ms "
            f"{span_id[:10]:<12} "
            f"{parent_id[:10] or '-'}"
        )


def main() -> None:
    path = get_trace_file()

    if path is None:
        print("No trace files found.")
        return

    if not path.is_file():
        print(f"Trace file not found: {path}")
        return

    spans = load_spans(path)
    spans.sort(key=lambda span: int(span["startTimeUnixNano"]))

    display_trace_summary(path, spans)


if __name__ == "__main__":
    main()
