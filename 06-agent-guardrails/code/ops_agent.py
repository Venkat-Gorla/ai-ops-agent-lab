import boto3
from strands import Agent
from strands.models import BedrockModel
from tools import (
    create_lookup_service_tool,
    create_lookup_latest_open_incident_tool,
    create_lookup_deployments_tool,
)

TABLE_NAME = "ai-ops-agent-lab-operational-dataset"
MODEL_ID = "apac.amazon.nova-lite-v1:0"


def create_agent():
    dynamodb = boto3.resource("dynamodb")
    table = dynamodb.Table(TABLE_NAME)

    lookup_service = create_lookup_service_tool(table)
    lookup_latest_open_incident = create_lookup_latest_open_incident_tool(
        table
    )
    lookup_deployments = create_lookup_deployments_tool(table)

    model = BedrockModel(
        model_id=MODEL_ID,
        guardrail_id="byv2oc88ot14",
        guardrail_version="DRAFT",
        guardrail_trace="enabled",
    )

    return Agent(
        model=model,
        tools=[
            lookup_service,
            lookup_latest_open_incident,
            lookup_deployments,
        ],
        callback_handler=None,
    )
