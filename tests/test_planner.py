from ariusgpt.actions import ActionController
from ariusgpt.planner import propose_next_step


def test_waiting_customer_proposes_inspection():
    proposal = propose_next_step("A customer waiting with order pending")
    assert proposal.action == "inspect_order"
    assert proposal.requires_confirmation


def test_unknown_screen_stays_observational():
    proposal = propose_next_step("A colorful game screen")
    assert proposal.action == "observe"


def test_action_controller_is_dry_run_by_default():
    proposal = propose_next_step("A customer waiting")
    result = ActionController().submit(proposal)
    assert result.startswith("DRY RUN:")
    assert "no game input was sent" in result
