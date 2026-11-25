from boto3.dynamodb.conditions import Key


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


def get_latest_incident(table, service_id: str) -> dict | None:
    """
    Retrieve the latest incident for a service.
    """
    response = table.query(
        KeyConditionExpression=(
            Key("PK").eq(f"SERVICE#{service_id}")
            & Key("SK").begins_with("INCIDENT#")
        ),
        ScanIndexForward=False,
        Limit=1,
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
