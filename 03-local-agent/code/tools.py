from strands import tool
from agent_core.ddb_utils import get_service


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
