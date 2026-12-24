"""Safe action boundary. This starter only supports dry-run proposals."""
from __future__ import annotations

from ariusgpt.planner import ActionProposal


class ActionController:
    def __init__(self, enabled: bool = False) -> None:
        self.enabled = enabled

    def submit(self, proposal: ActionProposal) -> str:
        """Return a readable dry-run result; no taps or keystrokes are sent."""
        if not self.enabled:
            return (
                f"DRY RUN: {proposal.action} — {proposal.reason} "
                "(no game input was sent)"
            )
        raise NotImplementedError(
            "Live game controls are not implemented. Add only a documented, "
            "platform-permitted integration and keep user confirmation."
        )
