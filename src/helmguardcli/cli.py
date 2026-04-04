from __future__ import annotations

import argparse
import json
import logging
from pathlib import Path

from .analyzer import analyze_submission
from .config import INTAKE_FIELDS, TOOL_NAME
from .monetization import free_vs_pro_message, pro_enabled, upgrade_cta
from .usage import log_usage

logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)s | %(message)s")


def _load_payload(path: Path) -> dict[str, str]:
    return json.loads(path.read_text(encoding="utf-8"))


def _template_payload() -> dict[str, str]:
    return {field["name"]: field["label"] for field in INTAKE_FIELDS}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog=TOOL_NAME)
    subcommands = parser.add_subparsers(dest="command", required=True)

    analyze_command = subcommands.add_parser("analyze")
    analyze_command.add_argument("--input", required=True, type=Path)

    subcommands.add_parser("template")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    log_usage("tool_started", {"tool_name": TOOL_NAME})

    if args.command == "template":
        log_usage("command_used", {"command": "template"})
        print(json.dumps(_template_payload(), indent=2))
        return 0

    payload = _load_payload(args.input)
    report = analyze_submission(payload)
    report["pro_enabled"] = pro_enabled()
    report["free_vs_pro_message"] = free_vs_pro_message()
    report["upgrade_cta"] = upgrade_cta()
    log_usage("command_used", {"command": "analyze", "input_path": str(args.input)})
    log_usage(
        "main_workflow_used",
        {"input_path": str(args.input), "overall_score": report["overall_score"]},
    )
    if report["pro_enabled"]:
        log_usage("pro_feature_accessed", {"command": "analyze"})
    else:
        report["pro_features_locked"] = True
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
