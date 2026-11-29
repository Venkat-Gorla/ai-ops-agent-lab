"""
python scripts/summarize_traces.py
"""

import json
import sys
from pathlib import Path

TRACE_DIR = Path("agentcore/.cli/traces/otlp")


def load_spans(path: Path) -> list[dict]:
    spans = []

    with path.open(encoding="utf-8") as file:
        for line in file:
            data = json.loads(line)

            for resource in data.get("resourceSpans", []):
                for scope in resource.get("scopeSpans", []):
                    spans.extend(scope.get("spans", []))

    return spans


def main() -> None:
    if len(sys.argv) > 1:
        path = Path(sys.argv[1])
    else:
        files = sorted(
            TRACE_DIR.glob("*.otlp.jsonl"),
            key=lambda p: p.stat().st_mtime,
        )

        if not files:
            print("No trace files found.")
            return

        path = files[-1]

    if not path.is_file():
        print(f"Trace file not found: {path}")
        return

    spans = load_spans(path)
    spans.sort(key=lambda span: int(span["startTimeUnixNano"]))

    print(f"\nTrace file: {path.name}")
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


if __name__ == "__main__":
    main()
