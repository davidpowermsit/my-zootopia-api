import json
from typing import Any

import httpx


class ZooApi:
    """Makes requests to an animals JSON API (e.g. api-ninjas).

    Use it as a context manager so the HTTP client is always closed:
    """

    def __init__(self, base_url: str) -> None:
        # One shared client reuses connections across requests (connection pool).
        self.client = httpx.Client(base_url=base_url, follow_redirects=True)

    def close(self) -> None:
        """Close the HTTP client and release its connections."""
        self.client.close()

    def __enter__(self) -> "ZooApi":
        """Start a `with` block; the returned object is bound to the `as` name."""
        return self

    def __exit__(self, *exc_info: object) -> None:
        """End a `with` block by closing the client, even if an error occurred.

        Returning None lets any exception propagate.
        """
        self.close()

    def get_animals(self, name: str) -> Any:
        """Return the decoded JSON body for the animal called `name`.

        Raises httpx.HTTPStatusError on a 4xx/5xx response, and ValueError if
        the body is not valid JSON.
        """
        response = self.client.get(f"/animals/{name}")
        response.raise_for_status()
        try:
            return response.json()
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON from {response.request.url}") from e
