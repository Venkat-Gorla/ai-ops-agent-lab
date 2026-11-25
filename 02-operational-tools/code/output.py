def print_service(service: dict | None) -> None:
    if service is None:
        print("Service not found.")
        return

    print(f"Service: {service['service_name']}")
    print(f"Service ID: {service['service_id']}")
    print(f"Owner Team: {service['owner_team']}")
    print(f"Description: {service['description']}")
