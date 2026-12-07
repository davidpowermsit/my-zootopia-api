import httpx

from my_zootopia_api.settings import API_KEY, BASE_URL
from my_zootopia_api.web import AnimalsApi


def fetch_data(animal_name: str) -> list[dict]:
    """Fetch the animals matching 'animal_name'; return [] on any failure."""
    try:
        with AnimalsApi(BASE_URL, API_KEY) as api:
            return api.search(animal_name)
    except (httpx.HTTPError, ValueError, TypeError) as err:
        print(f"Could not fetch animals: {err}")
        return []
