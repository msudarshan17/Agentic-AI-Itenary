"""Pipeline for the Agentic AI Itinerary POC."""

import json
import os

try:
    from dotenv import load_dotenv
except ImportError:
    def load_dotenv():
        return False

from .agents import IntakeAgent, PlannerAgent, ResearchAgent, ReviewAgent, TripRequest


def sample_request() -> TripRequest:
    return TripRequest(
        destination="Hyderabad",
        days=2,
        budget_inr=8_000,
        interests=["history", "food", "AI community"],
    )


def add_bedrock_summary(result: dict[str, object]) -> dict[str, object]:
    load_dotenv()
    region = os.getenv("AWS_REGION")
    model_id = os.getenv("BEDROCK_MODEL_ID")
    if not region or not model_id:
        result["bedrock_summary"] = "Skipped: AWS_REGION and BEDROCK_MODEL_ID are not both set."
        return result

    try:
        import boto3

        client = boto3.client("bedrock-runtime", region_name=region)
        prompt = (
            "Summarize this itinerary in three short paragraphs for a traveler. "
            "Do not add costs or places that are not in the JSON.\n\n"
            + json.dumps(result)
        )
        body = {
            "anthropic_version": "bedrock-2023-05-31",
            "max_tokens": 600,
            "messages": [{"role": "user", "content": [{"type": "text", "text": prompt}]}],
        }
        response = client.invoke_model(modelId=model_id, body=json.dumps(body))
        payload = json.loads(response["body"].read())
        result["bedrock_summary"] = payload["content"][0]["text"]
    except Exception as exc:  # keep local mock mode usable when cloud config fails
        result["bedrock_summary"] = f"Skipped: Bedrock call failed: {exc}"
    return result


def build_itinerary(use_bedrock: bool = False) -> dict[str, object]:
    request = IntakeAgent().run(sample_request())
    research = ResearchAgent().run(request)
    plan = PlannerAgent().run(request, research)
    review = ReviewAgent().run(request, plan)
    result: dict[str, object] = {
        "request": {
            "destination": request.destination,
            "days": request.days,
            "budget_inr": request.budget_inr,
            "interests": request.interests,
        },
        "research": research,
        "plan": plan,
        "review": review,
    }
    if use_bedrock:
        return add_bedrock_summary(result)
    return result
