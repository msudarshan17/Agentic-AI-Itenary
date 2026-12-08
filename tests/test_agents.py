import unittest

from src.agents import IntakeAgent, TripRequest


class IntakeAgentTest(unittest.TestCase):
    def test_rejects_empty_interests(self):
        request = TripRequest(destination="Hyderabad", days=2, budget_inr=8000, interests=[])
        with self.assertRaises(ValueError):
            IntakeAgent().run(request)


if __name__ == "__main__":
    unittest.main()
