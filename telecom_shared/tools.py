def check_network_status(location: str) -> dict:
    """Check demo mobile network status for a specified location.

    Args:
        location: The city or area to check, such as Mumbai or Noida.
    """
    location = location.strip().title()

    demo_status = {
        "New Delhi": "Operational",
        "Gurugram": "Maintenance in progress",
        "Noida": "Operational",
        "Mumbai": "Operational",
    }

    result = demo_status.get(location)
    print(f"[TOOL EXECUTED] check_network_status({location!r})")

    if result is None:
        return {
            "location": location,
            "network_status": "Unknown",
            "message": "No demo status is available for this location.",
            "source": "Demo data",
        }

    return {
        "location": location,
        "network_status": result,
        "source": "Demo data, not a live network check",
    }
