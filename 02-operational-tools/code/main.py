"""
uv run code/main.py
"""

import boto3
from ddb_utils import (
    get_service,
    get_latest_incident,
)
from output import (
    print_service,
    print_incident,
)

TABLE_NAME = "ai-ops-agent-lab-operational-dataset"

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table(TABLE_NAME)


def main() -> None:
    service = get_service(table, "payment-api")
    print_service(service)

    print("\n" + "-" * 40)
    incident = get_latest_incident(table, "payment-api")
    print_incident(incident)


if __name__ == "__main__":
    main()
