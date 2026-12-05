from collections import defaultdict


def group_spans_by_trace(spans: list[dict]) -> dict[str, list[dict]]:
    traces = defaultdict(list)

    for span in spans:
        traces[span["traceId"]].append(span)

    return dict(traces)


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
