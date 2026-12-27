"""Command-line entry point."""
from __future__ import annotations

import argparse
import json

from .io import data_root, load_core, load_auxiliary
from .validation import validate_core, validate_no_id_overlap
from .domain_shift import domain_profile


def audit() -> int:
    root = data_root()
    train, test, sample = load_core(root)
    errors = validate_core(train, event_column="PROGRESS", duration_column="PROGRESSDAY")
    errors += validate_core(test)
    errors += validate_core(sample)
    errors += validate_no_id_overlap(train, test)
    report = {
        "root": str(root),
        "train_shape": list(train.shape),
        "test_shape": list(test.shape),
        "sample_shape": list(sample.shape),
        "auxiliary_tables_found": sorted(load_auxiliary(root)),
        "domain_profile": domain_profile(train, test),
        "errors": errors,
    }
    print(json.dumps(report, indent=2))
    return 1 if errors else 0


def main() -> None:
    parser = argparse.ArgumentParser(prog="survival-ranking")
    parser.add_argument("command", choices=["audit"])
    args = parser.parse_args()
    if args.command == "audit":
        raise SystemExit(audit())


if __name__ == "__main__":
    main()
