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
