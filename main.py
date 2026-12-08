#!/usr/bin/env python3
"""Run the Agentic AI Itinerary POC."""

from src.pipeline import build_itinerary


if __name__ == "__main__":
    import argparse
    import json

    parser = argparse.ArgumentParser(description="Build a sample itinerary with small planning agents.")
    parser.add_argument("--bedrock", action="store_true", help="Add an optional Amazon Bedrock summary")
    args = parser.parse_args()

    itinerary = build_itinerary(use_bedrock=args.bedrock)
    print(json.dumps(itinerary, indent=2))
