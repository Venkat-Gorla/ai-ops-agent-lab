"""
uv run code/main.py
"""

import boto3
from strands import Agent
from tools import create_lookup_service_tool

TABLE_NAME = "ai-ops-agent-lab-operational-dataset"
MODEL_ID = "apac.amazon.nova-lite-v1:0"

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table(TABLE_NAME)

lookup_service = create_lookup_service_tool(table)

agent = Agent(
    model=MODEL_ID,
    tools=[lookup_service],
    callback_handler=None
)


def main() -> None:
    response = agent(
        "Look up the service with ID payment-api and tell me its owner team."
    )
    print(response)


if __name__ == "__main__":
    main()
