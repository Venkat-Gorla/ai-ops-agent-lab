from datetime import datetime, timedelta
from boto3.dynamodb.conditions import Attr, Key


def get_service(table, service_id: str) -> dict | None:
    """
    Retrieve service metadata by service ID.
    """
    response = table.get_item(
        Key={
            "PK": f"SERVICE#{service_id}",
            "SK": "METADATA"
        }
    )

    return response.get("Item")


def get_latest_open_incident(table, service_id: str) -> dict | None:
    """
    Retrieve the latest open incident for a service.
    """
    response = table.query(
        KeyConditionExpression=(
            Key("PK").eq(f"SERVICE#{service_id}")
            & Key("SK").begins_with("INCIDENT#")
        ),
        FilterExpression=Attr("status").eq("OPEN"),
        ScanIndexForward=False,
    )

    items = response.get("Items", [])
    return items[0] if items else None


def get_deployments(table, service_id: str) -> list[dict]:
    """
    Retrieve deployments for a service, newest first.
    """
    response = table.query(
        KeyConditionExpression=(
            Key("PK").eq(f"SERVICE#{service_id}")
            & Key("SK").begins_with("DEPLOYMENT#")
        ),
        ScanIndexForward=False,
    )

    return response.get("Items", [])


def _get_start_timestamp(occurred_at: str) -> str:
    incident_time = datetime.fromisoformat(
        occurred_at.replace("Z", "+00:00")
    )

    return (
        (incident_time - timedelta(hours=2))
        .isoformat(timespec="seconds")
        .replace("+00:00", "Z")
    )


def get_deployments_before_incident(
    table,
    service_id: str,
    incident_occurred_at: str,
) -> list[dict]:
    """
    Retrieve deployments within two hours before an incident.
    """
    start_timestamp = _get_start_timestamp(incident_occurred_at)

    response = table.query(
        KeyConditionExpression=(
            Key("PK").eq(f"SERVICE#{service_id}")
            & Key("SK").begins_with("DEPLOYMENT#")
        ),
        FilterExpression=Attr("occurred_at").between(
            start_timestamp,
            incident_occurred_at,
        ),
        ScanIndexForward=False,
    )

    return response.get("Items", [])
