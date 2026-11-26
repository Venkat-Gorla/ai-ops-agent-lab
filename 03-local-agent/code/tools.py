from strands import tool
from agent_core.ddb_utils import (
    get_service,
    get_latest_open_incident,
    get_deployments,
)


def create_lookup_service_tool(table):

    @tool
    def lookup_service(service_id: str) -> dict:
        """
        Retrieve service metadata using its service ID.

        Args:
            service_id: The identifier of the service to retrieve.
        """
        service = get_service(table, service_id)
        return service or {"error": f"Service not found: {service_id}"}

    return lookup_service


def create_lookup_latest_open_incident_tool(table):

    @tool
    def lookup_latest_open_incident(service_id: str) -> dict:
        """
        Retrieve the latest open incident for a service.

        Args:
            service_id: The identifier of the service.
        """
        incident = get_latest_open_incident(table, service_id)
        return incident or {"error": f"No open incident found for: {service_id}"}

    return lookup_latest_open_incident


def create_lookup_deployments_tool(table):

    @tool
    def lookup_deployments(service_id: str) -> list:
        """
        Retrieve deployment history for a service, ordered by occurrence time (newest first).

        Args:
            service_id: The identifier of the service.
        """
        deployments = get_deployments(table, service_id)
        return deployments or []

    return lookup_deployments
