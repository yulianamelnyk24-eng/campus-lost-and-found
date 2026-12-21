
import unittest

from src.claims import next_state, NotAllowed, TRANSITIONS


class TestClaimStateMachine(unittest.TestCase):

    def test_allowed_transitions(self):
        self.assertEqual(
            next_state("Submitted", "approve"), "Approved"
        )
        self.assertEqual(
            next_state("Submitted", "reject"), "Rejected"
        )
        self.assertEqual(
            next_state("Submitted", "withdraw"), "Withdrawn"
        )

    def test_withdraw_after_approval_is_rejected(self):
        # Finding F1 from Lab 3
        with self.assertRaises(NotAllowed):
            next_state("Approved", "withdraw")

    def test_other_invalid_transitions_are_rejected(self):
        states = ["Submitted", "Approved", "Rejected", "Withdrawn"]
        events = ["approve", "reject", "withdraw"]

        for state in states:
            for event in events:
                if (state, event) not in TRANSITIONS:
                    with self.subTest(state=state, event=event):
                        with self.assertRaises(NotAllowed):
                            next_state(state, event)


if __name__ == "__main__":
    unittest.main()
