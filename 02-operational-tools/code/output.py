def print_service(service: dict | None) -> None:
    if service is None:
        print("Service not found.")
        return

    print(f"Service: {service['service_name']}")
    print(f"Service ID: {service['service_id']}")
    print(f"Owner Team: {service['owner_team']}")
    print(f"Description: {service['description']}")


def print_incident(incident: dict | None) -> None:
    if incident is None:
        print("Incident not found.")
        return

    print(f"Incident ID: {incident['incident_id']}")
    print(f"Title: {incident['title']}")
    print(f"Severity: {incident['severity']}")
    print(f"Status: {incident['status']}")
    print(f"Occurred At: {incident['occurred_at']}")
    print(f"Description: {incident['description']}")
