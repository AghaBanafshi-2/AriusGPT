"""Template for a documented Aryosense chat API.

This adapter is deliberately inert until an official endpoint is configured.
It does not inspect app databases, intercept network traffic, or scrape UI.
"""
from __future__ import annotations

import os
from urllib.parse import urljoin

import requests


class OfficialChatClient:
    def __init__(self, base_url: str, messages_path: str = "/messages") -> None:
        if not base_url.startswith("https://"):
            raise ValueError("The official API base URL must use HTTPS.")
        self.base_url = base_url.rstrip("/") + "/"
        self.messages_path = messages_path.lstrip("/")
        self.token = os.getenv("ARYOSENSE_API_TOKEN")
        if not self.token:
            raise RuntimeError(
                "ARYOSENSE_API_TOKEN is missing. Chat access remains disabled "
                "until an official API and account authorization are available."
            )

    def get_recent_messages(self, limit: int = 20) -> dict:
        if not 1 <= limit <= 100:
            raise ValueError("limit must be between 1 and 100")
        url = urljoin(self.base_url, self.messages_path)
        response = requests.get(
            url,
            headers={"Authorization": f"Bearer {self.token}"},
            params={"limit": limit},
            timeout=15,
        )
        response.raise_for_status()
        payload = response.json()
        if not isinstance(payload, dict):
            raise ValueError("Expected a JSON object from the documented API.")
        return payload
