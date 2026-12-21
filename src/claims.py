
class NotAllowed(Exception):
    """Raised when a claim state transition is not allowed."""
    pass


# The only place that defines allowed Claim state transitions.
TRANSITIONS = {
    ("Submitted", "approve"): "Approved",
    ("Submitted", "reject"): "Rejected",
    ("Submitted", "withdraw"): "Withdrawn",
}


def next_state(state, event):
    """Return the next state or reject an invalid transition."""
    if (state, event) not in TRANSITIONS:
        raise NotAllowed(
            f"'{event}' is not allowed when the claim is {state}"
        )

    return TRANSITIONS[(state, event)]
