from abc import ABC, abstractmethod
from typing import Any


class BaseConnector(ABC):
    """Every channel (Gmail, Slack, Teams...) implements this."""

    name: str  # e.g. "gmail", "slack"

    @abstractmethod
    def fetch(self, sync_state: dict[str, Any]) -> list[dict[str, Any]]:
        """Return raw items newer than sync_state."""

    @abstractmethod
    def normalize(self, raw: dict[str, Any]) -> dict[str, Any]:
        """Map a raw item to the Item shape."""

    @abstractmethod
    def sync_state(self) -> dict[str, Any]:
        """Return the cursor to store for the next sync."""
