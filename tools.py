from datetime import datetime
import requests


def get_time() -> str:
    """Get the current local date and time."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def get_weather(city: str) -> str:
    """Get the current live weather for a given city.

    Args:
        city: The name of the city, e.g. Delhi or London.
    """
    response = requests.get(
        f"https://wttr.in/{city.strip()}",
        params={"format": "3"},
        timeout=8,
    )
    response.raise_for_status()
    return response.text.strip()


TOOLS = [get_time, get_weather]