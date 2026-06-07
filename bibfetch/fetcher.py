"""Fetches citation metadata from the CrossRef public API given a DOI."""

import requests

CROSSREF_URL = "https://api.crossref.org/works/"


def fetch_metadata(doi: str) -> dict:
    """Return raw CrossRef metadata for a DOI, or raise on failure."""
    url = CROSSREF_URL + doi.strip()
    response = requests.get(url, timeout=10, headers={"User-Agent": "bibfetch/1.0 (mailto:user@example.com)"})
    if response.status_code == 404:
        raise ValueError(f"DOI not found: {doi}")
    response.raise_for_status()
    return response.json()["message"]
