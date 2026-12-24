"""Turn observations into proposals; never execute them automatically."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ActionProposal:
    action: str
    reason: str
    requires_confirmation: bool = True


def propose_next_step(observation: str) -> ActionProposal:
    """Return a conservative, explainable proposal from a screen description."""
    text = observation.lower()
    if not text.strip():
        return ActionProposal("wait", "No usable screen description was provided.")
    if any(word in text for word in ("customer waiting", "waiting customer", "order pending")):
        return ActionProposal(
            "inspect_order",
            "A customer or order appears to be waiting; inspect the order first.",
        )
    if any(word in text for word in ("out of stock", "no ingredients", "ingredient empty")):
        return ActionProposal(
            "inspect_supplies",
            "An ingredient may be unavailable; inspect supplies before acting.",
        )
    return ActionProposal(
        "observe",
        "The screen does not provide enough verified information for a more specific action.",
    )
