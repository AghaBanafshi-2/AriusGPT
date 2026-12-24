"""Command-line entry point."""
from __future__ import annotations

import argparse
import json

from ariusgpt.actions import ActionController
from ariusgpt.config import load_config
from ariusgpt.planner import propose_next_step


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ariusgpt",
        description="AriusGPT — experimental Android game assistant",
    )
    parser.add_argument("--config", default="config.json")
    parser.add_argument("--demo", action="store_true", help="run a local planning demo")
    parser.add_argument("--screenshot", help="path to a screenshot image")
    parser.add_argument("--analyze", action="store_true", help="analyze screenshot with the configured VLM")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    config = load_config(args.config)

    if args.demo:
        observation = "A customer waiting with an order pending."
        proposal = propose_next_step(observation)
        print(ActionController(enabled=False).submit(proposal))
        return 0

    if args.screenshot and args.analyze:
        if not config["model"].get("enabled", False):
            print("Model is disabled. Set model.enabled=true in config.json.")
            return 2
        from ariusgpt.vision import VisionModel

        model = VisionModel(
            config["model"]["model_id"],
            int(config["model"].get("max_new_tokens", 256)),
        )
        observation = model.describe(args.screenshot)
        proposal = propose_next_step(observation)
        print("SCREEN ANALYSIS:\n" + observation)
        print("\nPROPOSED NEXT STEP:")
        print(ActionController(enabled=False).submit(proposal))
        return 0

    build_parser().print_help()
    return 0
