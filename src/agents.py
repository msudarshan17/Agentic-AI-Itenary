"""Small planning agents used by the itinerary pipeline."""

from dataclasses import dataclass


@dataclass(frozen=True)
class TripRequest:
    destination: str
    days: int
    budget_inr: int
    interests: list[str]


class IntakeAgent:
    def run(self, request: TripRequest) -> TripRequest:
        if not request.destination.strip():
            raise ValueError("destination is required")
        if request.days < 1:
            raise ValueError("days must be at least 1")
        if request.budget_inr < 1:
            raise ValueError("budget must be positive")
        if not request.interests:
            raise ValueError("at least one interest is required")
        return request


class ResearchAgent:
    def run(self, request: TripRequest) -> dict[str, object]:
        themes = []
        for interest in request.interests:
            cleaned = interest.strip().lower()
            if cleaned and cleaned not in themes:
                themes.append(cleaned)
        return {
            "destination": request.destination.strip(),
            "themes": themes,
            "assumption": "Local research is mocked in this POC; no live web data is used.",
        }


class PlannerAgent:
    def run(self, request: TripRequest, research: dict[str, object]) -> list[dict[str, object]]:
        themes = list(research["themes"])
        plan = []
        for day in range(1, request.days + 1):
            theme = themes[(day - 1) % len(themes)]
            plan.append(
                {
                    "day": day,
                    "theme": theme,
                    "morning": f"Explore a {theme} highlight in {request.destination}",
                    "afternoon": "Keep one flexible block for travel, rest or a local meetup",
                    "evening": "Review the day and choose one low-cost local activity",
                }
            )
        return plan


class ReviewAgent:
    def run(self, request: TripRequest, plan: list[dict[str, object]]) -> dict[str, object]:
        estimated_daily_cost = max(1_500, request.budget_inr // request.days)
        warnings = []
        if estimated_daily_cost < 2_500:
            warnings.append("Budget is tight; keep paid attractions optional.")
        if request.days > 3:
            warnings.append("Add a rest block to avoid over-planning.")
        return {
            "estimated_daily_cost_inr": estimated_daily_cost,
            "pace": "balanced" if request.days <= 3 else "needs rest blocks",
            "warnings": warnings,
        }
