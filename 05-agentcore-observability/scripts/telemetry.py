import json


def classify_event(message: str) -> str:
    try:
        payload = json.loads(message)
    except (TypeError, json.JSONDecodeError):
        return "non_json"

    if "resourceSpans" in payload:
        return "otlp_spans"

    if "resourceMetrics" in payload:
        return "otlp_metrics"

    if "resourceLogs" in payload:
        return "otlp_logs"

    if "_aws" in payload or "CloudWatchMetrics" in payload:
        return "cloudwatch_metrics"

    if all(
        key in payload
        for key in ("traceId", "spanId", "name", "durationNano")
    ):
        return "otel_span"

    return "unknown_json"


def extract_spans(events: list[dict]) -> list[dict]:
    return [
        json.loads(event["message"])
        for event in events
        if classify_event(event.get("message", "")) == "otel_span"
    ]


def inspect_raw_event_structure(events: list[dict]) -> None:
    for index, event in enumerate(events, start=1):
        try:
            payload = json.loads(event["message"])
            keys = list(payload.keys())
        except (TypeError, json.JSONDecodeError):
            keys = ["non-json message"]

        print(f"Event {index}: {keys}")


def extract_metric_events(events: list[dict]) -> list[dict]:
    return [
        json.loads(event["message"])
        for event in events
        if classify_event(event.get("message", "")) == "cloudwatch_metrics"
    ]
