import json
from typing import Any

import httpx


class AnimalsApi:
    """Makes requests to the API Ninjas Animals API.

    Use it as a context manager so the HTTP client is always closed:
    """

    def __init__(self, base_url: str, api_key: str) -> None:
        headers = {"X-Api-Key": api_key}
        # One shared client reuses connections across requests (connection pool).
        self.client = httpx.Client(base_url=base_url, headers=headers, follow_redirects=True)

    def close(self) -> None:
        """Close the HTTP client and release its connections."""
        self.client.close()

    def __enter__(self) -> "AnimalsApi":
        """Start a 'with' block; the returned object is bound to the 'as' name."""
        return self

    def __exit__(self, *exc_info: object) -> None:
        """End a 'with' block by closing the client, even if an error occurred.

        Returning None lets any exception propagate.
        """
        self.close()

    def search(self, name: str) -> list[dict[str, Any]]:
        """Return the animals whose name matches 'name' (may be empty).

        Raises httpx.HTTPError on a network failure or a 4xx/5xx response,
        ValueError if the body is not JSON, and TypeError if it is not a list.
        """
        response = self.client.get("/v1/animals", params={"name": name})
        response.raise_for_status()
        try:
            data = response.json()
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON from {response.request.url}") from e
        if not isinstance(data, list):
            raise TypeError(f"Expected a JSON list from {response.request.url}")
        return data
