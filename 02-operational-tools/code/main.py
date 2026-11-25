"""
uv run code/main.py
"""

import boto3
from ddb_utils import get_service

TABLE_NAME = "ai-ops-agent-lab-operational-dataset"

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table(TABLE_NAME)

service = get_service(table, "payment-api")

print(service)
