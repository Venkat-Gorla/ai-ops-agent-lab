from collections import defaultdict


def group_spans_by_trace(spans: list[dict]) -> dict[str, list[dict]]:
    traces = defaultdict(list)

    for span in spans:
        traces[span["traceId"]].append(span)

    return dict(traces)
