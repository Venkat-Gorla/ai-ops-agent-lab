"""
uv run code/main.py
"""

import boto3
from strands import Agent
from tools import (
    create_lookup_service_tool,
    create_lookup_latest_open_incident_tool,
    create_lookup_deployments_tool,
)

TABLE_NAME = "ai-ops-agent-lab-operational-dataset"
MODEL_ID = "apac.amazon.nova-lite-v1:0"

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table(TABLE_NAME)

lookup_service = create_lookup_service_tool(table)
lookup_latest_open_incident = create_lookup_latest_open_incident_tool(table)
lookup_deployments = create_lookup_deployments_tool(table)

agent = Agent(
    model=MODEL_ID,
    tools=[
        lookup_service,
        lookup_latest_open_incident,
        lookup_deployments,
    ],
    callback_handler=None,
)


def main() -> None:
    response = agent(
        "Investigate the current operational status of the payment-api service. "
        "Provide any relevant findings."
    )
    print(response)


if __name__ == "__main__":
    main()
