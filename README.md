# Agentic AI Itinerary

A public POC for designing a multi-agent itinerary workflow. It runs locally in mock mode and can use Amazon Bedrock for an optional natural-language summary.

## What it shows

- Agent decomposition: intake, research, planning and review
- Structured state passed between agents
- Budget and pace guardrails
- Optional cloud LLM call with no hard-coded credentials
- A local mock mode so the repo can be run without AWS access

## Architecture

```text
TripRequest
    |
    v
Intake Agent      validates destination, days, budget and interests
    |
    v
Research Agent    groups interests into practical visit themes
    |
    v
Planner Agent     creates a day-by-day draft
    |
    v
Review Agent      checks budget, pace and missing assumptions
    |
    v
Bedrock Summary   optional narrative summary when AWS settings exist
```

## Quick start

```bash
python3 main.py
```

Mock mode prints a structured JSON itinerary for a sample Hyderabad trip.

## Optional Amazon Bedrock summary

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Fill AWS_REGION and BEDROCK_MODEL_ID in .env
python3 main.py --bedrock
```

AWS credentials stay in the local environment. They are never stored in this repo.

## Current limits

- The research step uses simple local heuristics, not live web data.
- The Bedrock step is a summarizer, not the planner.
- Evaluation is manual for now.

## Roadmap

- Add LangGraph state orchestration
- Add evaluation cases for budget and pace guardrails
- Add a small benchmark set and scored outputs
- Add a demo screenshot after the workflow is stable
