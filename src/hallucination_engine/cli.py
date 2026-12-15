"""CLI for Hallucination Detection Engine."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .detector import verify_groundedness


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify claim-level groundedness against source chunks.")
    parser.add_argument("--input", type=Path, default=Path("data/sample_cases.json"))
    args = parser.parse_args(argv)

    cases = json.loads(args.input.read_text(encoding="utf-8"))
    summary = []
    for case in cases:
        report = verify_groundedness(case["response"], case["sources"])
        summary.append({"case_id": case["case_id"], **report.to_dict()})
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
